from django.db import models
from AccountApp.models import Doctor,Patient
from django.utils import timezone
from django.core.validators import FileExtensionValidator
from django.core.exceptions import ValidationError
# Create your models here.
class AppointmentApp(models.Model):
    reason=models.TextField("Raison")
    prescription=models.FileField(
        blank=True,
        upload_to='prescription/',
        validators=[FileExtensionValidator(
            allowed_extensions=['pdf']
        )]
    )
    class Status(models.TextChoices):
        PENDING='PENDING','En attente'
        CONFIRMED='CONFIRMED','Confirmé'
        CANCELLED='CANCELLED','Annulé'
    status=models.CharField(
        choices=Status.choices,
        default=Status.PENDING
    )
    duration_minutes=models.PositiveIntegerField("La durée du rdv",default=30)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    doctor=models.ForeignKey(
       Doctor,
       related_name='appointments',
       on_delete=models.CASCADE
    )
    patient=models.ForeignKey(
       Patient,
       related_name='appointments',
       on_delete=models.CASCADE
    )
    appointment_date=models.DateTimeField()

    def clean(self):
        date_changed=self._state.adding or(
            not AppointmentApp.objects.filter(
                pk=self.pk,
                appointment_date=self.appointment_date
            ).exists
        ) 
        if date_changed and self.appointment_date<=timezone.now():
            raise ValidationError(
                {"appointment_date":'La date du rdv doit etre postérieur à la date du jour'}
            )
    class Meta:
        constraints=[models.UniqueConstraint(
            fields=['doctor','appointment_date'],
            name='unique_doctor_appointment_date'
        )]
        ordering=['appointment_date']
    def __str__(self):
        return (
            f" La date du rdv est {self.appointment_date}"
            f" Le docteur est {self.doctor}"
            f" Le patient est {self.patient}"
            f" Le status est {self.status}"
        )