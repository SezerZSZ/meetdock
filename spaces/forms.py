from django import forms
from .models import OfficeHub, MeetingRoom

class OfficeHubForm(forms.ModelForm):
    class Meta:
        model = OfficeHub
        fields = ['name', 'city', 'address', 'floor_count']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Sofia Tech Hub'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Sofia'}),
            'address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Street address'}),
            'floor_count': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
        }

class MeetingRoomCreateForm(forms.ModelForm):
    class Meta:
        model = MeetingRoom
        exclude = ['created_by', 'created_at']
        help_texts = {
            'capacity': 'Maximum seats allowed (1–100).',
        }
        widgets = {
            'hub': forms.Select(attrs={'class': 'form-select'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Orion Boardroom'}),
            'floor': forms.NumberInput(attrs={'class': 'form-control'}),
            'capacity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 100}),
            'hourly_rate': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.50'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'amenities': forms.CheckboxSelectMultiple(),
        }

class MeetingRoomEditForm(MeetingRoomCreateForm):
    # Disabled field #2 (hub cannot be changed once a room is created)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['hub'].disabled = True
        self.fields['hub'].help_text = 'Building assignment cannot be modified after the creation.'
