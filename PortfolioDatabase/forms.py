
from django import forms
from .models import Contact, Portfolio


class ContactForm(forms.ModelForm):

    class Meta:
        model = Contact
        fields = ['name', 'email', 'message']


class PortfolioForm(forms.ModelForm):

    class Meta:
        model = Portfolio
        fields = ['name', 'description', 'image', 'github_url']
        labels = {
            'github_url': 'GitHub Repository Link',
        }
        widgets = {
            'github_url': forms.URLInput(attrs={
                'placeholder': 'https://github.com/username/project'
            }),
        }
