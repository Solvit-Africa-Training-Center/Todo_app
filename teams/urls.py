from django.urls import path
from .views import *

urlpatterns = [
    # Team endpoints
    path('teams/', team_list, name='team-list'),
    path('teams/<int:pk>/', team_detail, name='team-detail'),

    # Membership endpoints
    path('teams/<int:team_pk>/members/', member_list, name='member-list'),
    path('teams/<int:team_pk>/members/<int:pk>/', member_detail, name='member-detail'),
    # Team todos
    path('teams/<int:team_pk>/todos/', team_todo_list, name='team-todo-list'),
    path('teams/<int:team_pk>/todos/<int:pk>/', team_todo_detail, name='team-todo-detail'),

]
