from rest_framework import serializers
from .models import Team, Membership


class MembershipSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = Membership
        fields = ['user', 'role', 'joined_at']


class TeamSerializer(serializers.ModelSerializer):
    members = MembershipSerializer(source='membership_set', many=True, read_only=True)
    created_by = serializers.StringRelatedField()

    class Meta:
        model = Team
        fields = ['id', 'name', 'created_by', 'members', 'created_at']
        read_only_fields = ['created_by']

    def create(self, validated_data):
        team = Team.objects.create(**validated_data)
        # Auto-add creator as admin
        Membership.objects.create(
            user=team.created_by,
            team=team,
            role='ADMIN'
        )
        return team