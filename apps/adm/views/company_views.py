from apps.adm.services.services_companies import *

# Create your views here.
def companies_details(request):
    return details_companies(request)

def company_upload_file(request):
    return file_upload(request)

def company_add(request):
    return add_company(request)
                
def company_update(request, cuit):
    return update_company(request, cuit)

 

