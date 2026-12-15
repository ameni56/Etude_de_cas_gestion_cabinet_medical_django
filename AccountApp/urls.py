

from django.urls import path
from . import views
urlpatterns=[
    path('list_doctors/',views.ListDoctor),
    path('list_patients/',views.ListPatient,name="list_patient"),
    path('patient/<int:id_patient>',views.ListAppointment_Patient,
    name='mes_rdv'),
    #Generic-Based Views
    path('list_doctors_generic/',views.list_doctors_generic.as_view()),
    path('list_patients_generic/',views.list_patients_generic.as_view())
    
]