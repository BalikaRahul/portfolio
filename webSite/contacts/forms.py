
from django import forms
from .models import ContactForm

class ContactFormForm(forms.ModelForm):

    class Meta:
        model = ContactForm
        fields = ['your_name', 'email', 'company', 'offer']

        widgets = {
            'your_name': forms.TextInput(attrs={
                'placeholder': 'Enter your name',
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter your email',
                'class': 'form-control'
            }),
            'company': forms.TextInput(attrs={
                'placeholder': 'What is the name of your company?',
                'class': 'form-control'
            }),
            'offer': forms.Textarea(attrs={
                'placeholder': 'Describe the role, responsibilities, CTC...',
                'class': 'form-control'
            }),
        }
