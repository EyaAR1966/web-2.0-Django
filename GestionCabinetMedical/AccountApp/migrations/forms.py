from django import forms
from .models import Appointment

class AppoointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['reason', 'appointment_date']
        labels = {
            'appointment_date': 'Date du rendez-vous',
            'reason': 'Raison / motif',
        }
        widgets = {
            'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local'} ,format="%y-%m-%dT%H:%M", ),
            'reason': forms.Textarea(attrs={'rows': 4}),
        }

        