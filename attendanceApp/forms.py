from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class UserForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['username', 'user_type','email', 'password1', 'password2']

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'

class AuthForm(AuthenticationForm):
    class Meta:
        model = UserModel
        fields = ['username', 'password']

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'

class CourseForm(forms.ModelForm):
    class Meta:
        model = CourseModel
        fields = "__all__"       

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'

class TeacherForm(forms.ModelForm):
    class Meta:
        model = TeacherModel
        fields = "__all__" 
        exclude = ['user']      

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'
class StudentForm(forms.ModelForm):
    class Meta:
        model = StudentModel
        fields = "__all__" 
        exclude = ['user']      

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = AttendanceModel
        fields = "__all__" 
        exclude = ['teacher', 'course']      

    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for i_name,i in self.fields.items():
            i.widget.attrs['class']='form-control'





