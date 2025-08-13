from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from django.db import IntegrityError
from .models import *
from .serializers import TeamSerializer, MembershipSerializer, TodoSerializer
from .permissions import IsTeamAdmin, IsTeamMember


# Team Operations
@api_view(['GET', 'POST'])
@permission_classes([permissions.IsAuthenticated])  # Consistent permissions module usage
def team_list(request):
    if request.method == 'GET':
        teams = Team.objects.filter(membership__user=request.user).distinct()
        serializer = TeamSerializer(teams, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TeamSerializer(data=request.data)
        if serializer.is_valid():
            team = serializer.save(created_by=request.user)
            # Auto-add creator as admin
            Membership.objects.get_or_create(
                user=request.user,
                team=team,
                defaults={'role': 'ADMIN'}
            )
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([permissions.IsAuthenticated, IsTeamAdmin])  # Consistent permissions module usage
def team_detail(request, pk):
    team = get_object_or_404(Team, pk=pk, membership__user=request.user)

    if request.method == 'GET':
        serializer = TeamSerializer(team)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TeamSerializer(team, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        team.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# Membership Operations
@api_view(['GET', 'POST'])
@permission_classes([permissions.IsAuthenticated, IsTeamAdmin])  # Consistent permissions module usage
def member_list(request, team_pk):
    team = get_object_or_404(Team, pk=team_pk, membership__user=request.user)

    if request.method == 'GET':
        members = Membership.objects.filter(team=team).select_related('user')
        serializer = MembershipSerializer(members, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        try:
            user_id = int(request.data.get('user'))
            role = str(request.data.get('role', 'MEMBER')).strip().upper()
        except (ValueError, TypeError, AttributeError):
            return Response(
                {'error': 'Invalid user ID or role format'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if role not in dict(Membership.ROLE_CHOICES).keys():
            return Response(
                {'error': f'Invalid role. Must be one of: {", ".join(Membership.ROLE_CHOICES.keys())}'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if Membership.objects.filter(team=team, user_id=user_id).exists():
            return Response(
                {'error': 'User is already a member of this team'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            membership = Membership.objects.create(
                user_id=user_id,
                team=team,
                role=role
            )
            serializer = MembershipSerializer(membership)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except IntegrityError as e:
            if 'user_id' in str(e):
                return Response(
                    {'error': 'User does not exist'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            return Response(
                {'error': 'Failed to create membership'},
                status=status.HTTP_400_BAD_REQUEST
            )


@api_view(['DELETE', 'PATCH'])
@permission_classes([permissions.IsAuthenticated, IsTeamAdmin])  # Consistent permissions module usage
def member_detail(request, team_pk, pk):
    membership = get_object_or_404(
        Membership,
        pk=pk,
        team_id=team_pk
    )
    team = membership.team

    if request.method == 'DELETE':
        if membership.role == 'ADMIN' and \
                Membership.objects.filter(team=team, role='ADMIN').count() <= 1:
            return Response(
                {'error': 'Cannot remove the last admin'},
                status=status.HTTP_400_BAD_REQUEST
            )

        membership.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    elif request.method == 'PATCH':
        serializer = MembershipSerializer(
            membership,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            if 'role' in serializer.validated_data:
                if membership.role == 'ADMIN' and \
                        serializer.validated_data['role'] != 'ADMIN' and \
                        Membership.objects.filter(team=team, role='ADMIN').count() <= 1:
                    return Response(
                        {'error': 'Team must have at least one admin'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# Todo Operations
@api_view(['GET', 'POST'])
@permission_classes([permissions.IsAuthenticated, IsTeamMember])
def team_todo_list(request, team_pk):
    team = get_object_or_404(Team, pk=team_pk)

    if request.method == 'GET':
        todos = Todo.objects.filter(team=team)
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user, team=team)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([permissions.IsAuthenticated, IsTeamMember])
def team_todo_detail(request, team_pk, pk):
    todo = get_object_or_404(Todo, pk=pk, team_id=team_pk)

    if request.method == 'GET':
        serializer = TodoSerializer(todo)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = TodoSerializer(todo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        # Only allow deletion by creator or team admin
        if todo.created_by == request.user or \
                Membership.objects.filter(team=todo.team, user=request.user, role='ADMIN').exists():
            todo.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(
            {'error': 'You do not have permission to delete this todo'},
            status=status.HTTP_403_FORBIDDEN
        )