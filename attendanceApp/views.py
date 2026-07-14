from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .models import *
from .forms import *


def registerPage(request):

    if request.method =="POST":
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user:
                login(request, user)
                return redirect('dashboard')
    form = UserForm()
    context = {
        'form':form,
        'title':"Create Account",
        'btn':"Create",
    }
    return render(request, 'pages/baseForm.html', context)


def loginPage(request):

    if request.method == "POST":
        form = AuthForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            if user:
                login(request, user)
                return redirect('dashboard')
    form = AuthForm()
    context = {
        'form': form,
        'title': "Login Account",
        'btn': "Login",
    }
    return render(request, 'pages/baseForm.html',context)

def logoutPage(request):
    logout(request)
    return redirect('login')


def dashboardPage(request):
    return render(request, 'pages/dashboard.html')

def coursePage(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
    form = CourseForm()
    context = {
        'form':form,
        'title': "Add Course",
        'btn': "add",
    }
    return render(request, 'pages/baseForm.html',context)

def teacherProfilePage(request):
    try:
        user = TeacherModel.objects.get(user = request.user)
    except TeacherModel.DoesNotExist:
        user = TeacherModel.objects.create(user = request.user)
        
    if request.method == "POST":
        form = TeacherForm(request.POST, instance = user)
        if form.is_valid():
            form.save()
    form = TeacherForm(instance = user)
    context = {
        'form':form,
        'title': "Update Teacher info",
        'btn': "Update",
    }
    return render(request, 'pages/baseForm.html',context)

def studentProfilePage(request):
    try:
        user = StudentModel.objects.get(user = request.user)
    except StudentModel.DoesNotExist:
        user = StudentModel.objects.create(user = request.user)
    if request.method == "POST":
        form = StudentForm(request.POST, instance = user)
        if form.is_valid():
            form.save()
    form = StudentForm(instance = user)
    context = {
        'form':form,
        'title': "Update Student info",
        'btn': "Update",
    }
    return render(request, 'pages/baseForm.html',context)

def attendancePage(request):
    teacher = TeacherModel.objects.get(user = request.user)    
    students = StudentModel.objects.all()
    
    if request.method == "POST":
        for s in students:
            status = request.POST.get(f'student_{s.id}')

            AttendanceModel.objects.create(
                teacher = teacher,
                course = teacher.course,
                student = s,
                status = status

            )
            return redirect('attendanceList')

    
    con = {
        'students':students
    }
    return render(request, 'pages/attendance.html',con)

def attendanceListPage(request):
    attendence = AttendanceModel.objects.all()
    con = {
        'attendance':attendence
    }
    return render(request, 'pages/attendanceList.html',con )