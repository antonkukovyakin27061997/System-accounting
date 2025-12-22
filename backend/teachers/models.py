from django.db import models
from structure.models import Department

# учителя
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateTimeField(null=True) # дата рождения
    department = models.ForeignKey(Department, on_delete=models.CASCADE,null=True) # отдел
    hire_date = models.DateTimeField(null=True) # дата найма на работу
    salary = models.PositiveIntegerField(null=True) # зарплата

    def __str__(self):
        return self.name

# должность учителя
class TeacherPosition(models.Model):
    name = models.CharField(max_length=100)
    teachers = models.ManyToManyField(Teacher)