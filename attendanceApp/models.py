from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    user = [
        ("Admin","Admin"),
        ("Teacher","Teacher"),
        ("Student","Student")
        ]
    user_type = models.CharField(choices=user, null=True)

    def __str__(self):
        return self.username
    
class CourseModel(models.Model):
    name = models.CharField(max_length=250, null=True)

    def __str__(self):
        return self.name
    
class TeacherModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    course = models.ForeignKey(CourseModel, on_delete=models.CASCADE, null=True)
    name = models.CharField(max_length=250, null=True)
    address = models.CharField(max_length=250, null=True)
    phone = models.CharField(max_length=250, null=True)
    dept = models.CharField(max_length=250, null=True)

    def __str__(self):
        return self.name
    
class StudentModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    name = models.CharField(max_length=250, null=True)
    course = models.ForeignKey(CourseModel, on_delete=models.CASCADE, null=True)    
    address = models.CharField(max_length=250, null=True)
    phone = models.CharField(max_length=250, null=True)
    

    def __str__(self):
        return self.name

class AttendanceModel(models.Model):
    Status = [
        ("Absent","Absent"),
        ("Present","Present"),
    ]
    teacher = models.ForeignKey(TeacherModel, on_delete=models.CASCADE)
    course = models.ForeignKey(CourseModel, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentModel, on_delete=models.CASCADE)
    status = models.CharField(choices=Status, null=True)

    