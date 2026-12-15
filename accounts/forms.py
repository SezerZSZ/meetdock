from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import AppUser, EmployeeProfile

class RegisterUserForm(UserCreationForm):
    class Meta:
        model = AppUser
        fields = ['username', 'email', 'first_name', 'last_name', 'department']
        labels = {
            'department': 'Team / Department',
        }
        help_texts = {
            'username': 'Choose a unique handle (letters, digits, and @/./+/-/_ only).',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. alex.ivanov'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'alex@company.com'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last name'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Engineering'}),
        }
        error_messages = {
            'email': {
                'unique': 'An account with this email already exists.',
            },
        }

class LoginUserForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter your password'})
    )

class EmployeeProfileEditForm(forms.ModelForm):
    # Disabled field #1 (read-only account email displayed on profile edit)
    account_email = forms.EmailField(
        disabled=True,
        required=False,
        label='Corporate Email (Read-Only)',
        help_text='Contact an administrator to change your registered email.',
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    class Meta:
        model = EmployeeProfile
        exclude = ['user']
        widgets = {
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Product Designer'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+359 888 123 456'}),
            'avatar': forms.FileInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Short bio...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.user_id:
            self.fields['account_email'].initial = self.instance.user.email
