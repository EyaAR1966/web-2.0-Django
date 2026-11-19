from django.db import models
from django.core.validators import FileExtensionValidator

class Status(models.TextChoices):
    PENDING = 'PENDING', 'En attente'
    CONFIRMED = 'CONFIRMED', 'Confirmé'
    CANCELLED = 'CANCELLED', 'Annulé'

class Appointment(models.Model):

    reason = models.TextField()

    prescription = models.FileField( upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(['pdf'])]
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )
    duration_minutes = models.PositiveIntegerField(default=30)

created_at = models.DateTimeField(auto_now_add=True)

updated_at = models.DateTimeField(auto_now=True)
appointment_date = models.DateTimeField()
doctor = models.ForeignKey(
    'AccountApp.Doctor',
    on_delete=models.CASCADE,
    related_name='appointments'
)

patient = models.ForeignKey(
    'AccountApp.Patient',
    on_delete=models.CASCADE,
    related_name='appointments'
)