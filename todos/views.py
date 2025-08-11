from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import Todo, Category
from .serializers import TodoSerializer, CategorySerializer
from .permissions import IsOwner

# Helper function to get user-specific queryset
def get_user_todos(user):
    return Todo.objects.filter(owner=user)

# Helper function to get user-specific categories
def get_user_categories(user):
    return Category.objects.filter(owner=user)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def todo_list(request):
    """List all todos or create a new todo"""
    if request.method == 'GET':
        todos = Todo.objects.filter(owner=request.user)
        serializer = TodoSerializer(todos, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TodoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated, IsOwner])
def todo_detail(request, pk):
    """ Retrieve, update or delete a todo """
    try:
        todo = Todo.objects.filter(owner=request.user).get(pk=pk)
    except Todo.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TodoSerializer(todo)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = TodoSerializer(todo, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == 'DELETE':
        todo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

# Category Views
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def category_list(request):
    """ List all categories or create a new category """
    if request.method == 'GET':
        categories = get_user_categories(request.user)
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated, IsOwner])
def category_detail(request, pk):
    """ Retrieve, update or delete a category """
    try:
        category = get_user_categories(request.user).get(pk=pk)
    except Category.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CategorySerializer(category)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = CategorySerializer(category, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([IsAuthenticated, IsOwner])
def completed_tados(request):
    if request.method == 'GET':
        completed_tasks = Todo.objects.filter(owner=request.user, complete=True)
        serializer = TodoSerializer(completed_tasks, many=True)

        return Response({'count': len(completed_tasks), 'data': serializer.data}, status=status.HTTP_200_OK)
    else:
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)



@api_view(['GET'])
@permission_classes([IsAuthenticated, IsOwner])
def pending_todos(request):
    if request.method == 'GET':
        pending_tasks = Todo.objects.filter(owner=request.user, complete=False)
        serializer = TodoSerializer(pending_tasks, many=True)

        return Response({'count': len(pending_tasks), 'data': serializer.data}, status=status.HTTP_200_OK)
    else:
        return Response(status=status.HTTP_405_METHOD_NOT_ALLOWED)
