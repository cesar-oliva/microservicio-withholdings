from django.shortcuts import render
from django.http import JsonResponse
from adm.controller.retention_controller import *
from adm.controller.global_controller import *
from django.contrib.auth.decorators import login_required


# Create your views here.

# Create your views here.
@login_required
def list_retentions(_request):
    retentions = list(Retention.objects.values())
    data = {'retentions': retentions}
    return JsonResponse(data)



@login_required
def home(request):
    return render(request, 'adm/index.html')
@login_required
def retention_details(request):
    return get_all_retention(request)
@login_required
def retention_add(request):
    return add_retention(request)
@login_required
def retention_delete(request, number):
    return delete_retention(request, number)
@login_required
def retention_update(request, number):
    return update_retention(request, number)
@login_required
def retention_pdf(request, number):
    print(number)
    return render_to_pdf(request, number)
@login_required
def retention_download(request):
    return download_reports(request)

    
