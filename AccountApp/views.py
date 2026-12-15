from django.shortcuts import render,get_object_or_404
from .models import *
from django.views.generic import ListView,UpdateView
# Create your views here.
def ListDoctor(request):
    doctors=Doctor.objects.all()
    context={
        'docs':doctors
    }
    return render(request,'list_doctors.html',context)
def ListPatient(request):
    patients=Patient.objects.all()
    context={
        'patients':patients
    }
    return render(request,'list_patients.html',context)
def ListAppointment_Patient(request,id_patient):
    patient=get_object_or_404(Patient,id=id_patient)
    appointments=patient.appointments.all()
    context={
        'patient':patient,
        'appointments':appointments
    }
    return render(request,'list_appointments_patient.html',
    context)

#Generic-Based Views
class list_doctors_generic(ListView):
    model=Doctor
    template_name='list_doctors.html'
    context_object_name='docs'

class list_patients_generic(ListView):
    model=Patient
    template_name="list_patients.html"
    context_object_name="patients"


