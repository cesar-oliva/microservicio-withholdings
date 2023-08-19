from io import BytesIO
import os
from django.http.response import JsonResponse
from django.shortcuts import render, redirect
from adm.models.retention import Retention
from adm.models.company import Company
from adm.models.report import Report
from django.http import HttpResponse
from datetime import datetime, date
from django.conf import settings
from django.template.loader import get_template
from xhtml2pdf import pisa
from django.contrib.staticfiles import finders

try:  # python2 and python3
    from adm.utils import extract_request_variables
except:
    from adm.utils import extract_request_variables

# Create your views here.
def home(request):
    return render(request, 'adm/index.html')

def retention_generate(request):
    reports = Report.objects.all()
    company= Company.objects.all()
    next = Retention.objects.all().last()
    context = {
        'number': next.number+1,
        'date': date.today(),
        'reports':reports,
        'company':company
    }
    return render(request, 'retention/retention_generate.html',context)

def retention_details(request):
    retentions = Retention.objects.all()
    context = {
        'retentions': retentions
    }
    return render(request, 'retention/retention_details.html',context)

def retention_add(request):
    if request.method == "POST":
        date =  request.POST.get('date')
        number = request.POST.get('number')
        cuit = Company.objects.get(cuit = request.POST.get('cuit'))
        tax = request.POST.get('tax')
        number_receipt = request.POST.get('receipt')
        amount = request.POST.get('amount')
        base_calculation = request.POST.get('base')
        total_tax = request.POST.get('total')

        retention =  Retention.objects.create(
           date=date, number=number, id_company=cuit, tax=tax, number_receipt=number_receipt, amount=amount,base_calculation=base_calculation , total_tax=total_tax)
        retention.save()
        return redirect('details')
    
    return redirect('home')





def retention_pdf(request):
    template_path = 'retention/retention_report.html'
    #context = extract_request_variables(request)
    retentions = Retention.objects.all()
    context = {
    'retentions': retentions.filter(number = 279),
    'agent': 'LUBRE SRL',
    'cuit':'30710051859',
    'address': 'RUTA NACIONAL 9 KM 1306 ',
    'iibb': '924-404884-5'
    }
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="retention-279.pdf"'
    
    if request.POST.get('show_html', ''):
        response['Content-Type'] = 'application/text'
        response['Content-Disposition'] = 'attachment; filename="retention-279.txt"'
        response.write(html)
    else:
        template = get_template(template_path)
        html = template.render(context)
        result = BytesIO()
        pdf = pisa.pisaDocument(BytesIO(html.encode("ISO-8859-1")), result)
        if not pdf.err:
            return HttpResponse(result.getvalue(), content_type='application/pdf')
        return None
    return response

    