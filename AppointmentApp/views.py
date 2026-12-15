from django.shortcuts import render,get_object_or_404,redirect
from django.urls import reverse
from django.http import HttpResponse
from .models import AppointmentApp
from AccountApp.models import *
from django.views.generic import UpdateView,DeleteView,CreateView
from django.urls import reverse_lazy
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

#generic-based views
class update_appointment(UpdateView):
    model=AppointmentApp
    template_name="update_appointment.html"
    fields=['appointment_date','reason']
    queryset=AppointmentApp.objects.filter(
        status=AppointmentApp.Status.PENDING
    )
    success_url = '/test/list_appointments/'

def AnnulerRdv(request, rdv_id):
    rdv = get_object_or_404(AppointmentApp, id=rdv_id)

    if request.method == 'POST':
        rdv.status = AppointmentApp.Status.CANCELLED
        rdv.save()

    return redirect('mes_rdv', id_patient=rdv.patient.id)
class DeleteRdv(DeleteView):
    model = AppointmentApp
    template_name = 'delete_rdv.html'
    success_url = reverse_lazy('list_patient')

class PrendreRdv(CreateView):
    model = AppointmentApp
    template_name = 'prendre_rdv.html'
    fields = ['doctor', 'appointment_date', 'reason']

    def form_valid(self, form):
        patient = get_object_or_404(
            Patient,
            id=self.kwargs['patient_id']
        )

        form.instance.patient = patient
        form.instance.status = AppointmentApp.Status.PENDING

        return super().form_valid(form)

    def get_success_url(self):
        return reverse(
            'mes_rdv',
            kwargs={'id_patient': self.kwargs['patient_id']}
        )