from django.contrib import admin
from AppointmentApp.models import AppointmentApp
from django.utils import timezone
from datetime import timedelta
# Register your models here.

class AppointmentInline(admin.TabularInline):
    model=AppointmentApp
    fields=('appointment_date','duration_minutes','patient','status')

class AdminFilter(admin.SimpleListFilter):
    title='Filtrer par date de rdv'
    parameter_name='date_range'
    def lookups(self,request,model_admin):
        return[
            ('Today',"Aujourd'hui"),
            ('This week',"Cette semaine"),
            ('Upcoming',"A venir"),  
        ]
    def queryset(self,request,queryset):
        today=timezone.now().date()#ou bien localdate()
        if self.value()=='Today':
            return queryset.filter(appointment_date__date=today)
        elif self.value()=='This week':
            start=today-timedelta(days=today.weekday())
            end=start+timedelta(days=7)
            return queryset.filter(
                appointment_date__date__gt=start,
                appointment_date__date__lt=end
            )
        elif self.value()=='Upcoming':
            return queryset.filter(
                appointment_date__date__gt=today
            )
        return queryset
@admin.register(AppointmentApp)
class AdminInterface(admin.ModelAdmin):
    list_display=(
        'doctor',
        'patient',
        'appointment_date',
        'status',
        'duration_minutes',
        'reason'
    )
    list_per_page=1 #Pagination
    ordering=['-appointment_date']
    list_filter=['doctor','status',AdminFilter]
    search_fields=[
        'patient__last_name',
        'doctor__last_name',
        'patient__national_id',
        'doctor__licence_number'
    ]
    readonly_fields=['created_at','updated_at']
    fieldsets=[
        ("Participants",
        {"fields":('doctor','patient')}),
         ("Planification",
        {"fields":('appointment_date','duration_minutes','status')}),
         ("Dossier",
        {"fields":['reason','prescription']}),
         ("Suivi",
        {"fields":('created_at','updated_at')})
    ]
    actions=['annuler_rdv','confirmer_rdv']
    @admin.action(description='Annuler tous les rdv')
    def annuler_rdv(self,request,queryset):
        queryset.update(status='CANCELLED')
    @admin.action(description='confirmer tous les rdv')
    def confirmer_rdv(self,request,queryset):
        queryset.update(status='CONFIRMED')
            
# admin.site.register(AppointmentApp,AdminInterface)
