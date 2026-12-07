
from . import views
from django.urls import path
urlpatterns=[
    path('hello/',views.Hello),
    path('list_appointments/',views.ListAppointments),
    path('rdv/patient/<int:id_rdv>/<int:id_patient>/',
    views.AppointmentPatient,name='details_rdv')
]