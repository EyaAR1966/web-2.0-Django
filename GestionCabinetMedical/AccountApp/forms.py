from django.contrib.auth.forms import BaseUserCreationForm
from.models import patient



class InscriptionPatientForm(userCreationForm):
    class Meta:
        fields = ('username','first-name','last-name','email','national_id','phone','birth_date')
        labels = {
            national_id: 'National ID',
        }
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }

class InscriptionDoctorForm(userCreationForm):
    class Meta:
        fields = ('username','first-name','last-name','email','national_id','phone','birth_date', 'speciality')
        labels = {
            national_id: 'National ID',
        }
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }

