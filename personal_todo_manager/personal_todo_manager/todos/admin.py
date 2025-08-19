from django.contrib import admin
from django.contrib.auth.models import User
from .models import *



class AdminTodo(admin.ModelAdmin):
    list_display = ('title', 'owner','category', 'created_at','due_date', 'complete')
    search_fields = ('title',)
    list_filter = ('complete',)


admin.site.register (Category)
admin.site.register (Todo, AdminTodo)

