from django.urls import path
from . import *

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
   # path('specialists/', listSpecialists, name='listSpecialists'),
    path('specialists/list/', listSpecialistsView.as_view(), name='listSpecialistsView'),
    path('specialists/<int:id>/', detailSpecialist, name='detailSpecialist'), 
    path  ('specialists/add/', AddSpecialistView.as_view(), name='createSpecialist'),
]