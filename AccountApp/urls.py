

from django.urls import path
from . import views
urlpatterns=[
    path('list_doctors/',views.ListDoctor),
    path('list_patients/',views.ListPatient),
    path('patient/<int:id_patient>',views.ListAppointment_Patient,
    name='mes_rdv')
    
]