from django.test import TestCase
from .models import *
from django.contrib.auth.models import User


class TestModels(TestCase):
    def test_Todo_model(self):
        owner = User.objects.create_user(username='test', password='password')
        category = Category.objects.create(name='test category')

        todo = Todo.objects.create(
            title='Todo1',
            description='for testing',
            owner=owner,
            category=category,
        )
        self.assertEquals(str(todo), 'Todo1')
        self.assertTrue(isinstance(todo, Todo))



