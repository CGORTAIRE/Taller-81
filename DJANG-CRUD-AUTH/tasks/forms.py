from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'important']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Ej. Terminar el informe'}),
            'description': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Añade algunos detalles...'}),
        }

class SignupForm(UserCreationForm):
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={'placeholder': 'tu@correo.com'}))
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
