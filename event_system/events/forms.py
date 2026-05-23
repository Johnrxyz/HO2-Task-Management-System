from django import forms
from .models import EventRegistration


class EventRegistrationForm(forms.ModelForm):
    class Meta:
        model = EventRegistration
        fields = ['full_name', 'email', 'age', 'password']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'placeholder': 'e.g. Maria Santos',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'yourname@gmail.com',
            }),
            'age': forms.NumberInput(attrs={
                'placeholder': '18',
                'min': '18',
            }),
            'password': forms.PasswordInput(attrs={
                'placeholder': 'At least 8 characters',
            }),
        }

    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name')
        if len(full_name) < 5:
            raise forms.ValidationError('Full name must be at least 5 characters long.')
        return full_name

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email.endswith('@gmail.com'):
            raise forms.ValidationError('Email must be a Gmail address ending with @gmail.com.')
        return email

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age < 18:
            raise forms.ValidationError('You must be at least 18 years old to register.')
        return age

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if len(password) < 8:
            raise forms.ValidationError('Password must be at least 8 characters long.')
        return password
