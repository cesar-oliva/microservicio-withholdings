from apps.adm.services.services_companies import *
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def companies_details(request):
    return details_companies(request)
@login_required
def company_upload_file(request):
    return file_upload(request)
@login_required
def company_add(request):
    return add_company(request)
@login_required               
def company_update(request, cuit):
    return update_company(request, cuit)
@login_required               
def company_find_file(request, cuit):
    return file_find(request, cuit)


