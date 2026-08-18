from django.db import models

# Create your models here.

class Student(models.Model):
    student_id = models.CharField(max_length=10)
    name = models.CharField(max_length =50)
    branch = models.CharField(max_length=60)
     
     
    def __str__(self): # type: ignore
        return self.name  