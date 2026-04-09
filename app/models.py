from django.db import models
from rest_framework import serializers
from rest_framework import viewsets

class Classroom(models.Model):
    name = models.CharField(max_length=100)

class Student(models.Model):
    name = models.CharField(max_length=100)
    marks = models.IntegerField()
    age = models.IntegerField()
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE)

class StudentLog(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    action = models.CharField(max_length=50)
