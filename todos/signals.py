from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import *


@receiver(post_save, sender=Category)
def category_signal(sender, instance, created, **kwargs):
    if created:
        print(f'{instance.name} created successfully!')

@receiver(post_save, sender=Todo)
def todo_signal(sender, instance, created, **kwargs):
     if created:
         print(f'{instance.title} created successfully!')


