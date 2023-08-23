from datetime import date, datetime
from decimal import Decimal
from io import BytesIO
from adm.models.retention import Retention
from adm.models.report import Report
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from adm.models.resources import ReportResources
from tablib import Dataset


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

def generate_retention():
    try:
        reports = Report.objects.all()
        next = Retention.objects.all().last()
        context = {
            'number': next.number+1,
            'date': date.today(),
            'reports':reports,
        }
        return context
    except Exception as e:
        return e
    
def render_to_pdf(number):
    template_path = 'retention/retention_report.html'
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

def file_upload(request):
        report_resource = ReportResources()
        dataset =  Dataset()
        new_report = request.FILES['reportFile']

        if not new_report.name.endswith('xlsx'):
                return False
        
        imported_data = dataset.load(new_report.read(),format='xlsx')
        for data in imported_data:
            dateFormater = '%Y%m%d'
            start_string = str(data[3])
            end_string = str(data[4])

            if (Report.objects.get(cuit=str(data[0]))):
                report = Report.objects.get(cuit= str(data[0]))
                print(data[2])
                #report.start_date = datetime.strptime(start_string,dateFormater),
                #report.end_date = datetime.strptime(end_string,dateFormater),
                #report.condition = (data[2]),
                #report.tax = data[6],
                report.date_updated = datetime.now()
                report.save()
            else:
                value = Report(
                    cuit = data[0],
                    name = data[5],
                    start_date = datetime.strptime(start_string,dateFormater),
                    end_date = datetime.strptime(end_string,dateFormater),
                    condition = data[2],
                    tax = data[6],
                    date_updated = datetime.now()
                )
                value.save()
