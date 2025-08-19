from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    color = models.CharField(max_length=100, default='#4CAF50')

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['name']  # Added default ordering

    def __str__(self):
        return self.name


class Todo(models.Model):
    PRIORITY_CHOICES = [
        (1, 'Low'),
        (2, 'Medium'),
        (3, 'High'),
        (4, 'Critical')
    ]

    # Core fields
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)  # Made optional
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    due_date = models.DateTimeField(null=True, blank=True)
    complete = models.BooleanField(default=False)
    priority = models.IntegerField(choices=PRIORITY_CHOICES, default=2)

    # Relationships
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='owned_todos'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,  # Changed from CASCADE to preserve todos
        null=True,
        blank=True
    )

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_todos'
    )

    def __str__(self):
        due_info = f" (Due: {self.due_date.strftime('%Y-%m-%d')}" if self.due_date else ""
        return f"{self.title}{due_info}"

    @property
    def is_overdue(self):
        return bool(
            self.due_date and
            self.due_date < timezone.now() and
            not self.complete  # Fixed from 'completed' to 'complete'
        )

    class Meta:
        ordering = ['-priority', 'due_date']  # Higher priority first, then by due date
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'