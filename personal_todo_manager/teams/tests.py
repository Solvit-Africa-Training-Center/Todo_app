from django.template.defaultfilters import title
from django.test import TestCase, Client
from .models import Todo, Team
from django.contrib.auth.models import User
from django.urls import reverse



class ModelsTests(TestCase):

    def test_Todo(self):
        user = User.objects.create_user(username='test_user', password='password')

        team = Team.objects.create(
            name='test_team',
            created_by=user,
        )

        todo = Todo.objects.create(
            title='test2',
            description='for testing operation',
            is_completed=False,
            priority='HIGH',
            created_by=user,
            team=team,
        )

        self.assertEqual(str(todo), 'test2 (Team: test_team)')
        self.assertTrue(isinstance(todo, Todo))

class ViewsTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.team_url = reverse('team-list')

    def test_team_list_GET(self):
        response = self.client.get(self.team_url)
        print(response)
        self.assertEqual(response.status_code, 401)
