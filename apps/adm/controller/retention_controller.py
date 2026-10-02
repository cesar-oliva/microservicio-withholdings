from io import BytesIO
from datetime import datetime
import json
from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render
from adm.models.retention import Retention
from adm.models.company import Company
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from decimal import Decimal
from django.core.paginator import Paginator
from datetime import date
from django.db.models import Max
from apps.adm.services.retention_service import RetentionService


def update_retention(request, year, number):
    try:
        if request.method == "POST":    
            cuit = Company.objects.get(cuit = request.POST.get('cuit'))
            tax = Decimal(request.POST.get('tax'))
            
            number_receipt = request.POST.get('receipt')
            amount = RetentionService.parse_decimal(request.POST.get('amount'))
            base_calculation = RetentionService.parse_decimal(request.POST.get('base'))
            total_tax = RetentionService.parse_decimal(request.POST.get('total'))
            
            RetentionService.update(year, number, {
                'cuit': cuit,
                'tax': tax,
                'number_receipt': number_receipt,
                'amount': amount,
                'base_calculation': base_calculation,
                'total_tax': total_tax,
            })
            messages.success(request,'Se ha actualizado con exito la retencion %s' % cuit)
            return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')


def add_retention(request):
    try:
        if request.method == "POST":
            if request.POST.get('tax') == '0.000':
                messages.warning(request,'No se ha generado la retencion, tiene una tasa nula')
                return redirect('company_details')
    
            retention_date = datetime.strptime(
                request.POST.get('date'), '%Y-%m-%d'
            ).date()
            number = RetentionService.next_number(retention_date)
            cuit = Company.objects.get(cuit = request.POST.get('cuit'))
            document_type = request.POST.get('document_type')
            receipt_type = request.POST.get('receipt_type')
            letter = request.POST.get('letter')
            place_of_issue = request.POST.get('place_of_issue')
            tax = Decimal(request.POST.get('tax'))
            number_receipt = request.POST.get('number_receipt')
            amount = RetentionService.parse_decimal(request.POST.get('amount'))
            base_calculation = RetentionService.parse_decimal(request.POST.get('base'))
            total_tax = RetentionService.parse_decimal(request.POST.get('total'))
            
            RetentionService.create(
                date=retention_date,
                number=number, 
                cuit=cuit, 
                document_type = document_type, 
                receipt_type = receipt_type, 
                letter = letter,
                place_of_issue = place_of_issue,
                tax=tax, 
                number_receipt=number_receipt, 
                amount=amount,
                base_calculation=base_calculation, 
                total_tax=total_tax)
            messages.success(request,'Se ha generado con exito la retencion %s' % number)
            return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def get_all_retention(request):
    try:
        retentions_list = RetentionService.search(request.GET)
        paginator = Paginator(retentions_list, 500)
        page_number = request.GET.get('page')
        retentions = paginator.get_page(page_number)
        context = {'retentions': retentions}
        return render(request, 'retention/retention_details.html', context)
    except Exception as e:
        messages.error(request, f'Ha ocurrido un error {e}')
        return redirect('retention_details')

def next_retention():
    return RetentionService.next_number()


def delete_retention(request, year, number):
    try:
        if request.method != 'POST':
            return redirect('retention_details')
        RetentionService.soft_delete(year, number)
        messages.error(request,'Se ha eliminado con exito la retencion %s' % number)
        return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')


def restore_retention(request, year, number):
    try:
        if request.method != 'POST':
            return redirect('retention_details')
        RetentionService.restore(year, number)
        messages.success(request, f'La retención {year}-{number:04d} fue restaurada.')
    except Exception as error:
        messages.error(request, f'No se pudo restaurar la retención: {error}')
    return redirect('retention_details')
    
def render_to_pdf(request, year, number):
    try:
        template_path = 'retention/retention_pdf.html'
        
        retention = Retention.objects.select_related('cuit').filter(
            number=number, date__year=year, status=True
        ).first()
        if not retention:
            messages.error(request, f"No se encontró la retención {number}.")
            return redirect('retention_details')
        context = {
        'retentions': [retention],
        'agent': 'LUBRE SRL',
        'cuit':'30710051859',
        'address': 'RUTA NACIONAL 9 KM 1306 ',
        'iibb': '924-404884-5'
        }
        # response = HttpResponse(content_type='application/pdf')
        # response['Content-Disposition'] = 'inline; filename="retention_6334.pdf"'
        template = get_template(template_path)
        html = template.render(context)
        result = BytesIO()
        pdf = pisa.pisaDocument(BytesIO(html.encode("ISO-8859-1")), result)
        
        if not pdf.err:
            # Datos dinámicos del nombre del archivo
            mes = retention.date.month
            anio = retention.date.year
            numero = str(retention.number).zfill(4)

            # ⚠️ Asegúrate de tener un campo en Company para el nombre
            proveedor = getattr(retention.cuit, "name", "Proveedor")

            # --- Limpieza del nombre ---
            # 1. Reemplazar guiones bajos y puntos por espacios
            proveedor = proveedor.replace("_", " ").replace(".", " ")

            # Formato: mes-año-numero-proveedor.pdf
            filename = f"{mes:02d}-{anio}-{numero}-{proveedor}.pdf"

            # Respuesta HTTP con nombre personalizado
            response = HttpResponse(result.getvalue(), content_type='application/pdf')
            response['Content-Disposition'] = f'inline; filename="{filename}"'
            return response

    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')
     


