from django.urls import path
from .views import *


urlpatterns = [
    path('register/', registerPage, name='register'),
    path('', loginPage, name='login'),
    path('logout/', logoutPage, name='logout'),
    path('dashboard/', dashboardPage, name='dashboard'),
    path('teacherProfile/', teacherProfilePage, name='teacherProfile'),
    path('studentProfile/', studentProfilePage, name='studentProfile'),
    path('course/', coursePage, name='course'),
    path('attendance/', attendancePage, name='attendance'),
    path('attendanceList/', attendanceListPage, name='attendanceList'),
]