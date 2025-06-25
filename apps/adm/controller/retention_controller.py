from io import BytesIO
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


def update_retention(request, number):
    try:
        if request.method == "POST":    
            cuit = Company.objects.get(cuit = request.POST.get('cuit'))
            tax = Decimal(request.POST.get('tax'))
            
            number_receipt = request.POST.get('receipt')
            amount = Decimal(float(request.POST.get('amount').replace(",","").replace(",","").replace(",","")));           
            base_calculation = Decimal(float(request.POST.get('base').replace(",","").replace(",","").replace(",","")))
            total_tax = Decimal(float(request.POST.get('total').replace(",","").replace(",","").replace(",","")))
 
            retention = Retention.objects.get(number=number)
            retention.cuit = cuit
            retention.tax = tax
            retention.number_receipt = number_receipt 
            retention.amount =  amount
            retention.base_calculation = base_calculation   
            retention.total_tax = total_tax               
            retention.save()
            messages.success(request,'Se ha actualizado con exito la retencion %s' % cuit)
            return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return render('retention_details')


def add_retention(request):
    try:
        if request.method == "POST":
            if request.POST.get('tax') == '0.000':
                messages.warning(request,'No se ha generado la retencion, tiene una tasa nula')
                return redirect('company_details')
    
            date =  request.POST.get('date')
            number = next_retention()
            cuit = Company.objects.get(cuit = request.POST.get('cuit'))
            document_type = request.POST.get('document_type')
            receipt_type = request.POST.get('receipt_type')
            letter = request.POST.get('letter')
            place_of_issue = request.POST.get('place_of_issue')
            tax = Decimal(request.POST.get('tax'))
            number_receipt = request.POST.get('number_receipt')
            amount = Decimal(float(request.POST.get('amount').replace(",","").replace(",","").replace(",","")));           
            base_calculation = Decimal(float(request.POST.get('base').replace(",","").replace(",","").replace(",","")))
            total_tax = Decimal(float(request.POST.get('total').replace(",","").replace(",","").replace(",","")))
            
            retention =  Retention.objects.create(
                date=date, 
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
            retention.save()
            messages.success(request,'Se ha generado con exito la retencion %s' % number)
            return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def get_all_retention(request):
    try:
        retentions_list = Retention.objects.filter(status=True).order_by('-number')
        paginator = Paginator(retentions_list, 250)  # 250 registros por página
        page_number = request.GET.get('page')
        retentions = paginator.get_page(page_number)
        context = {'retentions': retentions}
        return render(request, 'retention/retention_details.html', context)
    except Exception as e:
        messages.error(request, 'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def next_retention():
    next = Retention.objects.all().first()
    return next.number+1
 

def delete_retention(request, number):
    try:
        retention = Retention.objects.get(number = number)
        #retention.delete()
        retention.status = False
        retention.save()
        messages.error(request,'Se ha eliminado con exito la retencion %s' % number)
        return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')
    
def render_to_pdf(request, number):
    try:
        template_path = 'retention/retention_pdf.html'
        retentions = Retention.objects.all()
        context = {
        'retentions': retentions.filter(number = number),
        'agent': 'LUBRE SRL',
        'cuit':'30710051859',
        'address': 'RUTA NACIONAL 9 KM 1306 ',
        'iibb': '924-404884-5'
        }
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="retention.pdf"'
        template = get_template(template_path)
        html = template.render(context)
        result = BytesIO()
        pdf = pisa.pisaDocument(BytesIO(html.encode("ISO-8859-1")), result)
        if not pdf.err:
            return HttpResponse(result.getvalue(), content_type='application/pdf')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')
     


