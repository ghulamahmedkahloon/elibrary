# Bismillahirahmanirahim
from django import forms
from .models import EBooksModel
from crispy_forms.helper import FormHelper
class EBooksForm(forms.ModelForm):
    CATEGORY_CHOICES = [
        ('Education','Education'),
        ('Fiction','Fiction'),
        ('Science','Science'),
        ('History','History'),
        ('Philosiphy','Philosiphy'),
    ]

    category = forms.ChoiceField(choices=CATEGORY_CHOICES)

    class Meta:
        model = EBooksModel
        fields = ['title','summary','pages','pdf','category']

    # Styling all the above fields togethor
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_class = 'space-y-4'
        self.helper.label_class = 'block text-md font-medium'
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'bg-slate-500 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500 text-white placeholder-gray-300 m-1',
                'placeholder': f'Enter {field.label}',
            })





# Using widget is getting messy and i need to repeat myself again and again.
class RegistrationForm(forms.Form):
    first_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'bg-slate-500 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500',
        'placeholder': 'Enter your First Name'
    }),max_length=100)
    last_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'bg-slate-500 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500',
        'placeholder': 'Enter your Last Name'
    }),max_length=100)
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'bg-slate-500 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500',
        'placeholder': 'Enter your Email'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'bg-slate-500 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500',
        'placeholder': 'Enter your password'
    }),max_length=100)

class LoginForm(forms.Form):
    email = forms.EmailField(widget= forms.EmailInput(attrs={
        'class': 'bg-slate-500 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500 m-2',
        'placeholder': 'Enter your Email'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'bg-slate-500 rounded-lg border-gray-300 focus:ring-blue-500 focus:border-blue-500 m-2',
        'placeholder': 'Enter your Password'
    }),max_length=100)
