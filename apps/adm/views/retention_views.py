from django.shortcuts import render
from adm.services.services_retentions import *


# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def retention_new(request):
    return render(request, 'retention/retention_new.html')

def retention_details(request):
    return get_all_retention(request)

def retention_add(request):
    return add_new_retention(request)
        
def retention_pdf(request, number):
    return render_to_pdf(request, number)


    