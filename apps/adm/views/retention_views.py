from django.shortcuts import render
from adm.services.services_retentions import *


# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def retention_details(request):
    return get_all_retention(request)

def retention_add(request):
    return add_retention(request)

def retention_remove(request, number):
    return remove_retention(request, number)

def retention_update(request, number):
    return update_retention(request, number)
        
def retention_pdf(request, number):
    print(number)
    return render_to_pdf(request, number)


    
