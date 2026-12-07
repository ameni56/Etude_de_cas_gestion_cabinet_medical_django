from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import AppointmentApp
from AccountApp.models import *
# Create your views here.
def Hello(request):
    return render(request,'hello.html')

def ListAppointments(request):
    appointments=AppointmentApp.objects.all()
    context={
        'rdvs':appointments
    }
    return render(request,'list_appointments.html',
    context)
def AppointmentPatient(request,id_rdv,id_patient):
    patient=get_object_or_404(Patient,id=id_patient)
    try:
        rdv=AppointmentApp.objects.get(id=id_rdv,patient=patient)
        context={
            'patient':patient,
            'rdv':rdv
        }
    except AppointmentApp.DoesNotExist:
        raise Http404
    return render(request,'rdv_patient.html',context)
STATUS_LIST={
    'en-attente':AppointmentApp.Status.PENDING,
    'confirme':AppointmentApp.Status.CONFIRMED,
    'annule':AppointmentApp.Status.CANCELLED
}
def ListAppointmentByStatus(request,status):
    status_update=STATUS_LIST[status]
    appointments=AppointmentApp.objects.filter(status=status_update)
    context={
        'appointments':appointments
    }
    
    return render(request,'list_appointments_by_status.html',context)
