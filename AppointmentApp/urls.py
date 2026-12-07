
from . import views
from django.urls import path,re_path
urlpatterns=[
    path('hello/',views.Hello),
    path('list_appointments/',views.ListAppointments),
    path('rdv/patient/<int:id_rdv>/<int:id_patient>/',
    views.AppointmentPatient,name='details_rdv'),
    re_path(r'^rdv/status/(?P<status>en-attente|confirme|annule)/$',
    views.ListAppointmentByStatus)
]