# EmployeeForm is used for Add and Edit employee screens
from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['emp_id', 'name', 'department', 'role', 'experience_years', 'skills', 'email']

        widgets = {
            'skills': forms.Textarea(attrs={'placeholder': 'Python, Django, SQL'}),
        }