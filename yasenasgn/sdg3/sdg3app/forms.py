from django import forms
from .models import HealthRegistration

class HealthRegistrationForm(forms.ModelForm):

    class Meta:
        model = HealthRegistration
        fields = ['name', 'email', 'interest', 'message']

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name',
                'id': 'id_name',
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter your email address',
                'id': 'id_email',
            }),
            'interest': forms.Select(attrs={
                'id': 'id_interest',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Tell us why you want to join (optional)',
                'id': 'id_message',
                'rows': 4,
            }),
        }