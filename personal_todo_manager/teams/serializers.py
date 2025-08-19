from rest_framework import serializers
from .models import Team, Membership, Todo


class MembershipSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = Membership
        fields = ['user', 'role', 'joined_at']


class TodoSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField()

    class Meta:
        model = Todo
        fields = ['id', 'title', 'description', 'is_completed', 'due_date',
                  'priority', 'created_by', 'team', 'created_at', 'updated_at']
        read_only_fields = ['created_by', 'created_at', 'updated_at']
        extra_kwargs = {
            'team': {'required': False}  # Team is optional (can be personal todos)
        }


class TeamSerializer(serializers.ModelSerializer):
    members = MembershipSerializer(source='membership_set', many=True, read_only=True)
    created_by = serializers.StringRelatedField()
    todos = serializers.SerializerMethodField()

    class Meta:
        model = Team
        fields = ['id', 'name', 'created_by', 'members', 'created_at', 'todos']
        read_only_fields = ['created_by']

    def get_todos(self, obj):
        """Custom method to fetch and serialize todos for this team"""
        todos = obj.todos.all()  # Uses the related_name='todos' from Todo model
        return TodoSerializer(todos, many=True).data

    def create(self, validated_data):
        team = Team.objects.create(**validated_data)
        # Auto-add creator as admin
        Membership.objects.create(
            user=team.created_by,
            team=team,
            role='ADMIN'
        )
        return team