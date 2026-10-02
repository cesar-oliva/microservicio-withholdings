from django.shortcuts import render
from adm.controller.retention_controller import (
    add_retention,
    delete_retention,
    get_all_retention,
    render_to_pdf,
    restore_retention,
    update_retention,
)
from adm.controller.global_controller import download_reports
from django.contrib.auth.decorators import login_required


# Create your views here.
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
def retention_delete(request, year, number):
    return delete_retention(request, year, number)
@login_required
def retention_restore(request, year, number):
    return restore_retention(request, year, number)
@login_required
def retention_update(request, year, number):
    return update_retention(request, year, number)
@login_required
def retention_pdf(request, year, number):
    return render_to_pdf(request, year, number)
@login_required
def retention_download(request):
    return download_reports(request)

    
