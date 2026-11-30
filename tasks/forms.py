from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'completed']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter task title',
                'required': 'required'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-input form-textarea',
                'placeholder': 'Enter task description',
                'rows': 4
            }),
            'completed': forms.CheckboxInput(attrs={
                'class': 'form-checkbox'
            }),
        }
