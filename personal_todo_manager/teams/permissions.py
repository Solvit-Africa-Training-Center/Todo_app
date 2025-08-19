from rest_framework import permissions
from .models import Membership


class IsTeamAdmin(permissions.BasePermission):
    """
    Permission class that checks if user is an admin of the specified team.
    """
    message = "You must be a team admin to perform this action."

    def has_permission(self, request, view):
        team_pk = view.kwargs.get('team_pk')
        if not team_pk:
            return False

        return Membership.objects.filter(
            team_id=team_pk,
            user=request.user,
            role='ADMIN'
        ).exists()


class IsTeamMember(permissions.BasePermission):
    """Check if user is a member of the team"""

    def has_permission(self, request, view):
        team_pk = view.kwargs.get('team_pk')
        if not team_pk:
            return False
        return Membership.objects.filter(
            team_id=team_pk,
            user=request.user
        ).exists()