from django.db import models


# университет

class University(models.Model):
    name = models.CharField(max_length=200)
    city = models.CharField(max_length=100,null=True)
    founded_year = models.PositiveIntegerField(null=True) # год основания

    def __str__(self):
        return self.name
# факультет

class Faculty(models.Model):
    name = models.CharField(max_length=200)
    short_name = models.CharField(max_length=50,null=True) # аббревиатура
    university = models.ForeignKey(University, on_delete=models.CASCADE)
    building = models.CharField(max_length=100,null=True) 
    def __str__(self):
        return self.name
# отдел
    
class Department(models.Model):
    name = models.CharField(max_length=200)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    office = models.CharField(max_length=20)

    def __str__(self):
        return self.name