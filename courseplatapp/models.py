from django.db import models
from django.contrib.auth.models import User
class Instructor(models.Model):
    instructor_id=models.AutoField(primary_key=True)
    instructor_name=models.CharField(max_length=100)
    user=models.OneToOneField(User,on_delete=models.CASCADE,null=True)
    def __str__(self):
        return self.instructor_name
class Course(models.Model):
    course_id=models.AutoField(primary_key=True)
    course_name=models.CharField(max_length=100)
    inst_id=models.ForeignKey(Instructor,on_delete=models.CASCADE,related_name="courses_created")
    def __str__(self):
        return self.course_name 
class Student(models.Model):
    student_id=models.AutoField(primary_key=True)
    student_name=models.CharField(max_length=100)
    courses=models.ManyToManyField(Course)
    def __str__(self):
        return self.student_name
# Create your models here.
