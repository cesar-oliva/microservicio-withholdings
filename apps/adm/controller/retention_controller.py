from io import BytesIO
from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect, render
from adm.models.retention import Retention
from adm.models.company import Company
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from decimal import Decimal
import mimetypes
import os
from tkinter import filedialog
from pathlib import Path
from apps.adm.controller.global_controller import get_record_string, get_record_value


# parametros de longitud DATOS.TXT
long_fecha = 8
long_tipodoc = 2
long_doc = 11
long_tipo_comp = 2
long_letra = 1 
long_cod_emis = 4
long_numero = 8
long_base_calc = 15
long_porc_alic = 6
long_mont_ret = 15
long_total = 72
###############################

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
    
def download_retention(request):
    try:
        if request.method == "POST":
            year =  request.POST.get('year')
            month = request.POST.get('month')
            list_datos = get_report_retention(year,month)
            file = open(os.path.join(settings.MEDIA_ROOT+'/documents/', "DATOS.TXT"), "w")
            for item in list_datos:
                if len(item) == 72:
                    file.write(str(item)+"\n")
                else:
                    print ("Unos de los campos no tiene la longitud esperada")
                    break
            file.close()
            response = get_report_datos()
            messages.success(request,"The 'DATA.TXT' and 'RETPER.TXT' file were saved successfully. Look for it on your desktop.")
            return response
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def get_report_retention(year,month):
    list_datos = []
    #TODO: debo definir el cero a la derecha en los numeros   
    retentions = Retention.objects.filter(status=True)

    for item in retentions:
        if str(item.date.year) == str(year) and str(item.date.month) ==str(month): 
            list_datos.append(
                    get_record_value(str(item.date).replace('-',''),long_fecha)+
                    get_record_value(str(item.document_type),long_tipodoc)+
                    get_record_value(str(item.cuit),long_doc)+
                    get_record_value(str(item.receipt_type),long_tipo_comp)+
                    get_record_string(str(item.letter),long_letra)+
                    get_record_value(str(item.place_of_issue),long_cod_emis)+
                    get_record_value(str(item.number_receipt),long_numero)+
                    get_record_value(str(item.base_calculation),long_base_calc)+
                    get_record_value(str(item.tax),long_porc_alic)+
                    get_record_value(str(item.total_tax),long_mont_ret)     
            )
    return list_datos

    
def get_report_datos():
    mime_type, _ = mimetypes.guess_type(os.path.join(settings.MEDIA_ROOT+'/documents/DATOS.TXT'))
    path = open(os.path.join(settings.MEDIA_ROOT+'/documents/DATOS.TXT'), 'r') 
    response = HttpResponse(path, content_type = mime_type)
    response['Content-Disposition'] = f"attachment; filename={'DATOS.TXT'}"
    return response