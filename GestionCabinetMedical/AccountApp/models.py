from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

class User(AbstractUser):
    pass
class Doctor(User):
    national_id = models.CharField(
        max_length=6,
        unique=True,
        validators=[RegexValidator(r'^\d{8}$')]),
    phone = models.CharField( max_length=8),
    created_at = models.DateField(unique=True),
    update_at = models.DateField(mvalidators=[ MinLengthValidator(6)])
    

    specialties = models.ManyToManyField(
        'Specialty',
        related_name='doctors'
    )

class Patient(User):

    national_id = models.CharField(
        max_length=6,
        unique=True,
        validators=[RegexValidator(r'^\d{8}$')]

    )

    phone = models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$')]
    ),
    created_at = models.DateField(unique=True),
    update_at = models.DateField(mvalidators=[ MinLengthValidator(6)])
    

    birth_date = models.DateField(nbValide=[valide])

    def Valide(self):
    
        if self.birth_date >= timezone.localdate():
            raise ValidationError({
                'birth_date': 'La date de naissance doit être dans le passé.'
            })
        
        
class Specialty(models.Model):

    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
