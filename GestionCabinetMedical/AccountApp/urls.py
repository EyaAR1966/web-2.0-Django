from django.urls import path
from . import *
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
   # path('specialists/', listSpecialists, name='listSpecialists'),
    path('specialists/list/', listSpecialistsView.as_view(), name='listSpecialistsView'),
    path('specialists/<int:id>/', detailSpecialist, name='detailSpecialist'), 
    path ('specialists/create/', AddSpecialistView.as_view(), name='createSpecialist'),
    path('patients/list/', ListPatientView.as_view(), name='listPatientsView'),
    path('pattients/<int:user_id>/appointments/', MesPdvs.as_view(), name='listAppointmentsByPatient'),
    path('appointments/<int:pk>/update/', UpDateRdvView.as_view(), name='update'),
    path('appointments/<int:pk>/delete/', DeleteAppointment.as_view(), name='delete'),
    path('login/',LoginView.as_view(template_name='account/login.html'), name='login'),
    path('logout/',LogoutView.as_view(), name='logout'),
    path('patients/register/', PatientCreateForm.as_view(), name='patient_register'),
    path('doctors/register/', DocctorCreateForm.as_view(), name='doctor_register'),
    

]