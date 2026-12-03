from django.shortcuts import render
from django.shortcuts import HttpResponse
from .models import Speciality
from dijango.views.generic import ListView


def home(request, name):
    return HttpResponse(f"Hello, {name}!")
def listSpecialists(request):
    list=Speciality.objects.all()
    return render(request, 'account/list.html', {'specialists': list})

class listSpecialistsView(ListView):
    model = Speciality
    template_name = 'account/list.html'
    context_object_name = 'specialists'
    class AddSpecialistView(CreateView):
        model = Speciality
        
        template_name = 'account/add_specialist.html'
        fields = '_All_'
        success_url = reverse_lazy('listSpecialistsView')

def detailSpecialist(request, id):
    try:
        specialist = Speciality.objects.get(pk=id)
        list_doctors = specialist.doctor_set.all()
    except Speciality.DoesNotExist:
        raise http404("this doctor does't exis!")
        return HttpResponse("Specialist not found.", status=404)
    return render(request, 'account/detail_specialty.html', {'specialist': specialist, 'doctors': list_doctors})
