from datetime import date
from io import BytesIO
from adm.models.retention import Retention
from adm.models.report import Report
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa


def add_new_retention(request):
    try:
        date =  request.POST.get('date')
        number = request.POST.get('number')
        cuit = Report.objects.get(cuit = request.POST.get('cuit'))
        tax = request.POST.get('tax')
        number_receipt = request.POST.get('receipt')
        amount = request.POST.get('amount')
        base_calculation = request.POST.get('base')
        total_tax = request.POST.get('total')

        retention =  Retention.objects.create(
            date=date, number=number, id_company=cuit, tax=tax, number_receipt=number_receipt, amount=amount,base_calculation=base_calculation , total_tax=total_tax)
        retention.save()
        return number
    except Exception as e:
        return e

def get_all_retention():
    try:
        retentions = Retention.objects.all()
        context = {
            'retentions': retentions
        }
        return context
    except Exception as e:
        return e

def new_retention():
    try:
        next = Retention.objects.all().last()
        context = {
            'number': next.number+1,
            'date': date.today(),
        }
        return context
    except Exception as e:
        return e
    
def render_to_pdf(number):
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
    response['Content-Disposition'] = 'attachment; filename="retention-279.pdf"'
    template = get_template(template_path)
    html = template.render(context)
    result = BytesIO()
    pdf = pisa.pisaDocument(BytesIO(html.encode("ISO-8859-1")), result)
    if not pdf.err:
        return HttpResponse(result.getvalue(), content_type='application/pdf')
    return None  
