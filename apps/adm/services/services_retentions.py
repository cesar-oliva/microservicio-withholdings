from io import BytesIO
from django.contrib import messages
from django.shortcuts import redirect, render
from adm.models.retention import Retention
from adm.models.report import Report
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa


def add_new_retention(request):
    try:
        if request.method == "POST":
            print(request.POST.get('tax'))
            if request.POST.get('tax') == '0.000':
                messages.warning(request,'No se ha generado la retencion, tiene una tasa nula')
                return redirect('report_details')
    
            date =  request.POST.get('date')
            number = new_retention()
            cuit = Report.objects.get(cuit = request.POST.get('cuit'))
            tax = request.POST.get('tax')
            number_receipt = request.POST.get('receipt')
            amount = request.POST.get('amount')
            base_calculation = request.POST.get('base')
            total_tax = request.POST.get('total')

            retention =  Retention.objects.create(
                date=date, number=number, cuit_company=cuit, tax=tax, number_receipt=number_receipt, amount=amount,base_calculation=base_calculation , total_tax=total_tax)
            retention.save()
            messages.success(request,'Se ha generado con exito la retencion %s' % number)
            return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def get_all_retention(request):
    try:
        retentions = Retention.objects.all()
        context = {
            'retentions': retentions
        }
        return render(request, 'retention/retention_details.html',context)
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def new_retention():
    try:
        next = Retention.objects.all().first()
        return next.number+1
    except Exception as e:
        messages.error('Ha ocurrido un error %s' % e)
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
    
