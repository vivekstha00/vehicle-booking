from django.db import models
from django.contrib.auth.models import User
class UserProfile(models.Model):
    username = models.CharField(max_length=150, unique=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

