from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    branch = models.CharField(max_length=50)
    age = models.IntegerField()

    def __str__(self):
        return self.name

from django.db import models

class UserDataHandler(models.Model):   # ✅ MUST inherit models.Model
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
