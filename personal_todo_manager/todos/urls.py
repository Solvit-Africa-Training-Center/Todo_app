from django.urls import path
from . import views

urlpatterns = [
    # Todo endpoints
    path('todos/', views.todo_list, name='todo-list'),
    path('todos/<int:pk>/', views.todo_detail, name='todo-detail'),

    # Category endpoints
    path('categories/', views.category_list, name='category-list'),
    path('categories/<int:pk>/', views.category_detail, name='category-detail'),

    #retrieve completed todos and pending
    path('completed/', views.completed_tados, name='completed-list'),
    path('pending/', views.pending_todos, name='pending-list'),
]
