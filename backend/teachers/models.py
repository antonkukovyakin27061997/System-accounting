from django.db import models
from structure.models import Faculty

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=12)
    post = models.EmailField()
    faculty = models.ManyToManyField(Faculty,related_name='Facultet')