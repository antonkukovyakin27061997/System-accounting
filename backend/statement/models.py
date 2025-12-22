from django.db import models
from students.models import Student
from education.models import Course

# оценка
class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    value = models.CharField(max_length=20, choices=[
        ('1','1'),
        ('2','2'),
        ('3','3'),
        ('4','4'),
        ('5','5'),
    ], default='1' ) # вид оценки оценки
    date = models.DateTimeField(auto_now=False,null=True) # дата оценки
    grade_type = models.CharField(max_length=20, choices=[
        ('exam', 'Экзамен'),
        ('test', 'Зачет'),
        ('absent','Отсутствовал'),
    ], default="Отсутствовал")

    def __str__(self):
        return self.course



# посещаемость
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    date = models.DateTimeField(null=True) 

