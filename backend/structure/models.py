from django.db import models

class University(models.Model):
    name = models.CharField(max_length=200)
    year_of_creation = models.CharField(max_length=100,blank=True,null=True)



class Faculty(models.Model):
    name = models.CharField(max_length=200)
    university = models.ForeignKey(University, on_delete=models.CASCADE)

class Group(models.Model):
    name = models.CharField(max_length=30)

