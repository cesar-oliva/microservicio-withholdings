from adm.controller.company_controller import (
    add_company,
    check_companies_monthly_update,
    delete_company,
    file_upload,
    get_companies,
    restore_company,
    search_company_opt,
    update_company,
)
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone

# Create your views here.
@login_required
def company_details(request):
    try:
        now = timezone.now()

        # 1. CHECK primero
        updated = check_companies_monthly_update()

        if not updated:
            messages.error(
                request,
                f'Debe actualizar las alícuotas para el mes: {now.month}'
            )

        # 2. GET datos
        companies = get_companies(request.GET)

        # 3. RENDER
        return render(request, 'company/company_details.html', {
            'companies': companies,
            'date': now.date()
        })

    except Exception as e:
        messages.error(request, f'Ha ocurrido un error: {e}')
        return redirect('company_details')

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
def company_find_file(request):
    return search_company_opt(request)
@login_required
def company_delete(request, cuit):
    return delete_company(request, cuit)
@login_required
def company_restore(request, cuit):
    return restore_company(request, cuit)
@login_required
def company_search(request):
    return search_company_opt(request)


