from django.db import models
from teachers.models import Teacher
from structure.models import Department

# предмет
class Subject(models.Model):
    name = models.CharField(max_length=100)
    hours = models.PositiveIntegerField(null=True) # количество часов
    department = models.ForeignKey(Department, on_delete=models.CASCADE,null=True)
    semester = models.CharField(max_length=100,null=True) 

    def __str__(self):
        return self.name

# курс
class Course(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    year = models.DateTimeField(null=True)
    classroom = models.CharField(max_length=20, blank=True)


# экзамен
class Exam(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date = models.DateTimeField()
    examiner = models.ForeignKey(Teacher, on_delete=models.CASCADE) # экзаменатор
    

