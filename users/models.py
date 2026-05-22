from django.contrib.auth.models import AbstractUser
from django.db import models

ROLE_CHOICES = (
    ('admin', 'Admin'),
    ('staff', 'Staff'),
    ('student', 'Student'),
)

class CustomUser(AbstractUser):
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')

    def save(self, *args, **kwargs):

        if self.is_superuser:
            self.role = 'admin'

        super().save(*args, **kwargs)