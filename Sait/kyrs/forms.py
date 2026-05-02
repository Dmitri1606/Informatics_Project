from django import forms
from .models import Course

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'content']  # добавь нужные поля
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Название курса'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Краткое описание'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 10, 'placeholder': 'Полное содержание курса'}),
        }