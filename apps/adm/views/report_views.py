from adm.services.services_reports import *

# Create your views here.
def report_details(request):
    return details_reports(request)

def report_upload_file(request):
    return file_upload(request)

def report_add(request):
    return add_report(request)
                
def report_update(request, cuit):
    return update_report(request, cuit)

 

