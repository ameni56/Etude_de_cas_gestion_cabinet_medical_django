from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator,RegexValidator
# Create your models here.

def validate_past_date(value):
    if  value>=timezone.localdate():
        raise ValidationError(
            "La date de naissance doit etre antérieur à la date du jour"
        )
class Speciality(models.Model):
    name=models.CharField(max_length=100)
    class Meta:
        verbose_name='Speciality'
        verbose_name_plural='Specialities'
    def __str__(self):
        return self.name
class User(AbstractUser):
    pass
class Doctor(User):
    licence_number=models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )
    phone=models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$')]
    )
    specialities=models.ManyToManyField(
        Speciality,
        related_name='doctors'
    )

    class Meta:
        verbose_name='Doctor'
        verbose_name_plural='Doctors'
class Patient(User):
    national_id=models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(r'^\d{8}$')]
    )
    phone=models.CharField(
        max_length=8,
        validators=[RegexValidator(r'^\d{8}$')]
    )
    birth_date=models.DateField(
        validators=[validate_past_date]
    )
    class Meta:
        verbose_name='Patient'
        verbose_name_plural='Patients'
