from io import BytesIO
from django.contrib import messages
from django.shortcuts import redirect, render
from adm.models.retention import Retention
from adm.models.company import Company
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from decimal import Decimal



def update_retention(request, number):
    print('hola')
    try:
        if request.method == "POST":    
            cuit = Company.objects.get(cuit = request.POST.get('cuit'))
            print(request.POST.get('tax'))
            tax = Decimal(request.POST.get('tax'))
            
            number_receipt = request.POST.get('receipt')
            amount = request.POST.get('amount')
            base_calculation = request.POST.get('base')
            total_tax = request.POST.get('total')
 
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
            tax = Decimal(request.POST.get('tax'))
            number_receipt = request.POST.get('receipt')
            amount = request.POST.get('amount')
            base_calculation = request.POST.get('base')
            total_tax = request.POST.get('total')

            retention =  Retention.objects.create(
                date=date, number=number, cuit=cuit, tax=tax, number_receipt=number_receipt, amount=amount,base_calculation=base_calculation , total_tax=total_tax)
            retention.save()
            messages.success(request,'Se ha generado con exito la retencion %s' % number)
            return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def get_all_retention(request):
    try:
        retentions = Retention.objects.filter(status=True)
        context = {
            'retentions': retentions
        }
        return render(request, 'retention/retention_details.html',context)
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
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
    
