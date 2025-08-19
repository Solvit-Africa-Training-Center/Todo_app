from django.db.models.signals import post_save

from .models import *
from django.dispatch import receiver

@receiver(post_save, sender=Team)
def new_team(sender, instance, created, **kwargs):
    if created:
        print(f'new {instance.name} created successfully!')

@receiver(post_save, sender=Todo)
def new_todo(sender, instance, created, **kwargs):
    if created:
        print(f'new {instance.title} task created successfully!')