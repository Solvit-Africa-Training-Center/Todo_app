from django.test import TestCase, Client
from django.urls import reverse
from todos.models import *

class ViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.todos_url = reverse('todo-list')

    def test_todo_list_GET(self):
        response = self.client.get(self.todos_url)
        print(response)
