from datetime import datetime
from decimal import Decimal
import os

import pandas as pd
from django.conf import settings
from django.contrib import messages
from django.core.cache import cache
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import redirect
from django.utils import timezone

from adm.models.company import Company
from apps.adm.globals import company_dict
from apps.adm.services.company_rate_service import CompanyRateFileService
from apps.adm.services.company_service import CompanyService


def get_companies(params=None):
    return CompanyService.search(params or {'status': 'active'})


def check_companies_monthly_update():
    now = timezone.now()
    return Company.objects.filter(
        status=True,
        date_updated__year=now.year,
        date_updated__month=now.month,
    ).exists()


def update_company(request, cuit):
    try:
        if request.method == 'POST':
            CompanyService.update(cuit, {
                'name': request.POST.get('name'),
                'street': request.POST.get('street'),
                'number': request.POST.get('number'),
                'zip': request.POST.get('zip'),
                'town': request.POST.get('town'),
                'state': request.POST.get('state'),
            })
            messages.success(request, f'La compañía {cuit} fue actualizada.')
        return redirect('company_details')
    except Exception as error:
        messages.error(request, f'No se pudo actualizar la compañía: {error}')
        return redirect('company_details')


def add_company(request):
    try:
        if request.method == 'POST':
            cuit = request.POST.get('cuit')
            name = request.POST.get('name')
            company_data = file_find_dict(cuit, name)
            CompanyService.create(
                cuit=cuit,
                name=company_data['name'],
                street=request.POST.get('street'),
                number=request.POST.get('number'),
                zip=request.POST.get('zip'),
                town=request.POST.get('town'),
                state=request.POST.get('state'),
                condition=company_data['condition'],
                tax=company_data['tax'],
                status=True,
            )
            messages.success(request, f'La compañía {cuit} fue creada.')
        return redirect('company_details')
    except Exception as error:
        messages.error(request, f'No se pudo crear la compañía: {error}')
        return redirect('company_details')


def file_upload(request):
    try:
        if request.method != 'POST':
            return redirect('company_details')

        uploaded_file = request.FILES['companyFile']
        if not uploaded_file.name.lower().endswith('.txt'):
            messages.error(request, 'Formato incorrecto: se esperaba un archivo .txt.')
            return redirect('company_details')

        dataframe = pd.read_csv(
            uploaded_file,
            header=4,
            delimiter='\t',
            encoding='ISO-8859-1',
            index_col=None,
        )
        date_key = datetime.today().strftime('%m-%Y')
        output_path = os.path.join(
            settings.MEDIA_ROOT,
            'documents',
            f'ACREDITAN_{date_key}.txt',
        )
        dataframe.to_csv(output_path, sep='\t', encoding='ISO-8859-1', index=False)

        if not process_company_file():
            raise ValueError('No se pudo procesar el archivo de empresas.')
        refresh_company()
        messages.success(request, 'Las alícuotas fueron actualizadas.')
        return redirect('company_details')
    except Exception as error:
        messages.error(request, f'No se pudo cargar el archivo: {error}')
        return redirect('company_details')


def delete_company(request, cuit):
    try:
        if request.method != 'POST':
            return redirect('company_details')
        CompanyService.soft_delete(cuit)
        messages.success(request, f'La compañía {cuit} fue eliminada.')
    except Exception as error:
        messages.error(request, f'No se pudo eliminar la compañía: {error}')
    return redirect('company_details')


def restore_company(request, cuit):
    try:
        if request.method != 'POST':
            return redirect('company_details')
        CompanyService.restore(cuit)
        messages.success(request, f'La compañía {cuit} fue restaurada.')
    except Exception as error:
        messages.error(request, f'No se pudo restaurar la compañía: {error}')
    return redirect('company_details')


def refresh_company():
    with transaction.atomic():
        for company in Company.objects.all():
            company_data = company_dict.get(company.cuit)
            if company_data:
                new_cuit, new_name, condition, raw_tax = company_data
                tax = Decimal(str(raw_tax))
                company.cuit = new_cuit
                company.name = new_name
                company.condition = condition
                company.tax = tax / 2 if condition == 'CM' else tax
            else:
                company.condition = 'SP'
                company.tax = Decimal('7.00')
            company.save()
    return 'Data update was successful'


def process_company_file():
    try:
        date_key = datetime.today().strftime('%m-%Y')
        file_path = os.path.join(
            settings.MEDIA_ROOT,
            'documents',
            f'ACREDITAN_{date_key}.txt',
        )
        dataframe = pd.read_csv(
            file_path,
            header=4,
            delimiter='\t',
            encoding='ISO-8859-1',
        )
        loaded_companies = {}
        for _, row in dataframe.iterrows():
            cuit = str(row.iloc[0][0:11]).strip().replace(' ', '')
            name = str(row.iloc[0][40:191]).strip()
            condition = str(row.iloc[0][16:18])
            tax = str(row.iloc[0][192:198]).strip()
            loaded_companies[cuit] = (
                cuit,
                name,
                condition,
                Decimal('0.00') if tax == '-----' else tax,
            )

        company_dict.clear()
        company_dict.update(loaded_companies)
        cache.set('company_dict', loaded_companies, timeout=None)
        return True
    except Exception:
        return False


def search_company_opt(request):
    if request.method != 'POST':
        return JsonResponse({'status': 'warning', 'message': 'Método no permitido'}, status=405)

    try:
        cuit = request.POST.get('cuit', '')
        company_data = CompanyRateFileService.find(cuit)
        if not company_data:
            return JsonResponse({
                'status': 'warning',
                'message': f'El CUIT {cuit} no está en el archivo. Se aplica 7%.',
                'data': {'condition': 'SP', 'cuit': cuit},
            })

        return JsonResponse({
            'status': 'success',
            'message': (
                f"CUIT {company_data['cuit']} encontrado en el archivo. "
                f"Alícuota: {company_data['final_tax']}%"
            ),
            'data': {
                'condition': 'OK',
                'name': company_data['name'],
                'tax': str(company_data['tax']),
                'cuit': company_data['cuit'],
                'cond': company_data['condition'],
            },
        })
    except Exception as error:
        return JsonResponse({'status': 'danger', 'message': f'Error: {error}'})


def file_find_dict(cuit, name):
    company_data = CompanyRateFileService.find(cuit)
    if company_data:
        return {
            'cuit': company_data['cuit'],
            'name': company_data['name'],
            'condition': company_data['condition'],
            'tax': company_data['tax'],
        }
    return {
        'cuit': cuit,
        'name': name,
        'condition': 'SP',
        'tax': Decimal('7.00'),
    }
