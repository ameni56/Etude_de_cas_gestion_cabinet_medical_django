from django.contrib import admin
from AccountApp.models import User,Doctor,Patient,Speciality
from AppointmentApp.admin import AppointmentInline
# Register your models here.
# admin.site.register(User)
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display=(
        'username',
        'licence_number',
        'phone'
    )
    list_per_page=1
    fieldsets=(
        ('Compte',{'fields':('username','last_name','first_name')}),
        ('Medecin',{'fields':('licence_number','phone','specialities')})
    )
    inlines=[AppointmentInline]

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display=(
        'username',
        'national_id',
        'phone',
        'birth_date'
    )
    list_per_page=1
    fieldsets=(
        ('Compte',{'fields':('username','last_name','first_name')}),
        ('Patient',{'fields':('national_id','phone','birth_date')})
    )
admin.site.register(Speciality)
