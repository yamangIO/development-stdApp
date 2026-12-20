from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ('student_id', 'full_name', 'email', 'phone', 'course')
        widgets = {
            'student_id': forms.TextInput(attrs={'placeholder': 'e.g. STU-001'}),
            'full_name': forms.TextInput(attrs={'placeholder': 'Student full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'student@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Phone number'}),
            'course': forms.TextInput(attrs={'placeholder': 'Course or program'}),
        }
