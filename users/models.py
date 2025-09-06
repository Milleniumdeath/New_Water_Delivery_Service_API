from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
     class ROLE(models.TextChoices):
         STUDENT = 'student', 'student'
         TEACHER = 'teacher', 'teacher'
         ADMIN = 'admin', 'admin'

     role = models.CharField(max_length=20, choices=ROLE.choices, null=True, blank=True)

     def __str__(self):
         return  f"{self.username} - {self.role}"
