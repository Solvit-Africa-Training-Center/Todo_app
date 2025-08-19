from celery.worker.consumer.mingle import exception
from django.core import mail
from django.test import TestCase, Client
from .models import User
from .tasks import *

class UserSignalsTest(TestCase):
    from .tasks import send_welcome_email_task

    class UserSignalsTest(TestCase):
        def test_welcome_signup(self):
            user = User.objects.create_user(
                username='user',
                email='igiraprovidence01@gmail.com',
                password='1234'
            )

            send_welcome_email_task(
                user.first_name,
                user.last_name,
                user.email
            )

            self.assertEqual(len(mail.outbox), 1)
            self.assertIn('testWelcome to Our Platform!', mail.outbox[0].subject)
            self.assertEqual(mail.outbox[0].to, [user.email])

class Test_2(TestCase):
    def test_2(self):
        try:
            print('hello')
        except Exception as e:
            self.fail(e)