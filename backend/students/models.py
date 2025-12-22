from django.db import models
from structure.models import Faculty
from education.models import Exam






# Группа студента
    
class StudentGroup(models.Model):
    name = models.CharField(max_length=10)
    course = models.IntegerField(null=True)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)


class Student(models.Model):
    name = models.CharField(max_length=100)
    group = models.CharField(max_length=10)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True,null=True)
    enrollment_year = models.DateTimeField(null=True)   # год зачисления
    scholarship = models.BooleanField(default=False)  # стипендия
    exam = models.ForeignKey(Exam,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return self.name
