from apps.adm.controller.company_controller import *
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def company_details(request):
    return details_company(request)
@login_required
def company_upload_file(request):
    return file_upload(request)
@login_required
def company_add(request):
    return add_company(request)
@login_required               
def company_update(request):
    return update_company(request)
@login_required               
def company_find_file(request):
    return file_find(request)


