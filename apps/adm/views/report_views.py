from django.shortcuts import render, redirect
from django.contrib import messages
from adm.services.services_reports import *


# Create your views here.
def report_details(request):
    context = details_reports()
    return render(request, 'report/report_details.html',context)

def report_upload_file(request):
    if request.method == "POST":
        msj = file_upload(request)
        if(msj):
            messages.success(request,'Data upload was successful')
            return redirect('report_details')
        else:
            messages.error(request,'wrong format')
            return redirect('report_details')
                

    