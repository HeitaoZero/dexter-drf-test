from django.db import models
from django.contrib import admin
# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=32)
    age = models.IntegerField()
    city = models.CharField(max_length=32)
    school = models.CharField(max_length=32)

admin.site.register(Student)