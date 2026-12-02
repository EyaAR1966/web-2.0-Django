from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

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
def clean(self):
    modified_date = self._state.adding or (
        Appointment.objects.filter(
            pk.self.pk,appointment_date=self.appointment_date
        ).exists()
    )
    if modified_date and self.appointement_date<=timezone.now():
        raise ValidationError("la date de rdv doite etre postéreure à la date d'aujourd'hui")
class Meta:
    ordering=["-appointement_date"]
    constraints=[
        models.UniqueConstraint(
            fields=["doctor","appointment_date"],
            name="unicite_patient_doctor_date",
            violation_error_code="ce docteur posséde un rdv avec cette date"
        )
    ]
