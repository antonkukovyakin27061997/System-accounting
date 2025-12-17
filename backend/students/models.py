from django.db import models
from structure.models import Faculty,Group

class Student(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=12)
    post = models.EmailField()
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    group = models.ForeignKey(Group,on_delete=models.CASCADE)

