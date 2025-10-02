from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings  # обязательный импорт

class CustomUser(AbstractUser):    
    bio = models.TextField(max_length=500, blank=True)
    def __str__(self):
        return self.username
class Message(models.Model):
    sender = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='sent_messages', on_delete=models.CASCADE)
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='received_messages', on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    body = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.sender} → {self.recipient}: {self.subject}'


