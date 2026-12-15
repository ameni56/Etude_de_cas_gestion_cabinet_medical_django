
from . import views
from django.urls import path,re_path
urlpatterns=[
    path('hello/',views.Hello),
    path('list_appointments/',views.ListAppointments),
    path('rdv/patient/<int:id_rdv>/<int:id_patient>/',
    views.AppointmentPatient,name='details_rdv'),
    re_path(r'^rdv/status/(?P<status>en-attente|confirme|annule)/$',
    views.ListAppointmentByStatus),
    path('update/<int:pk>/',views.update_appointment.as_view(),name='update_rdv'),
    path('annuler/<int:rdv_id>/', views.AnnulerRdv, name='annuler_rdv'),
    path('delete/<int:pk>/',views.DeleteRdv.as_view(),name='delete_rdv'),
    path('<int:patient_id>/nouveau/',views.PrendreRdv.as_view(),name='prendre_rdv'
),
    
]