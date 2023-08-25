from django.shortcuts import render
from adm.services.services_retentions import *


# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def retention_new(request):
    context = new_retention()
    return render(request, 'retention/retention_new.html',context)

def retention_details(request):
    context = get_all_retention()
    return render(request, 'retention/retention_details.html',context)

def retention_add(request):
    return add_new_retention(request)
        

def retention_pdf(request, number):
    return render_to_pdf(number)


    