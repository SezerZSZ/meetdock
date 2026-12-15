from django import forms
from .models import MaintenanceTicket

class MaintenanceTicketCreateForm(forms.ModelForm):
    class Meta:
        model = MaintenanceTicket
        exclude = ['reported_by', 'is_resolved', 'reported_at']
        widgets = {
            'room': forms.Select(attrs={'class': 'form-select'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. HDMI cable damaged'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Describe the issue...'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
        }

class MaintenanceTicketUpdateForm(forms.ModelForm):
    class Meta:
        model = MaintenanceTicket
        fields = ['subject', 'description', 'priority', 'is_resolved']
        widgets = {
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'is_resolved': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
