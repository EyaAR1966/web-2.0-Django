from django.shortcuts import render 
from django.shortcuts import HttpResponse 
from .models import Patient, Speciality 
from django.urls import reverse_lazy ,reverse
from django.views.generic import CreateView, ListView ,DeleteView
from AppointmentApp.models import Appointment
from AccountApp.forms import AppoointmentForm, InscriptionDoctorForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from AccountApp.forms import InscriptionPatientForm, InscriptionDoctorForm

def home(request, name):
    return HttpResponse(f"Hello, {name}!")
def listSpecialists(request):
    list=Speciality.objects.all()
    return render(request, 'account/list.html', {'specialists': list})

class listSpecialistsView(ListView):
    model = Speciality
    template_name = 'account/list.html'
    context_object_name = 'specialists'

    class AddSpecialistView(LoginRequiredMixin, CreateView):
        model = Speciality
        
        template_name = 'account/add_specialist.html'
        fields = '_All_'
        success_url = reverse_lazy('listSpecialistsView')
@login_required
def detailSpecialist(request, id):
    try:
        specialist = Speciality.objects.get(pk=id)
        list_doctors = specialist.doctor_set.all()
    except Speciality.DoesNotExist:
        raise http404("this doctor does't exis!")
        return HttpResponse("Specialist not found.", status=404)
    return render(request, 'account/detail_specialty.html', {'specialist': specialist, 'doctors': list_doctors})

class ListPatientView(LoginRequiredMixin, ListView):
    model = patient
    template_name = 'account/list_patient.html'
    context_object_name = 'patients'
class MesPdvs(ListView):
     model = Appointment
     templale_name = 'account/RendezVousByPatient.html'
     context_object_name = 'listerendezVous'
     def get_queryset(self):
         self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
         return Appointment.objects.filter(patient=self.patient).select_related('doctor')
     def get_context_data(self, **kwargd):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context 
class UpDateRdvView(LoginRequiredMixin, UpdateView):
    model = Appointment
    template_name = 'account/rdv_patient_form.html'
    #fields = ['reason', 'appointment_date']
    form_class = AppoointmentForm
    success_url = reverse_lazy('listAppointmentsByPatient')
    def get_success_url(self):
        return reverse_lazy('listAppointmentsByPatient', args=[self.object.patient.patient_id])
class DeleteAppointment (LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'account/confirm_rdv.html'
    def get_success_url(self):
        return reverse_lazy('listAppointmentsByPatient', args=[self.object.patient.patient_id])
    class PatientCreateForm(CreateView):
        model = Patient
        template_name = 'account/patient_form.html'
        form_class= InscriptionPatientForm
        success_url=reverse_lazy('login')
    class DocctorCreateForm(CreateView):
        model = Doctor
        template_name = 'account/doctor_form.html'
        form_class= InscriptionDoctorForm
        success_url=reverse_lazy('login')



            
       
     

