from io import BytesIO
from django.contrib import messages
from django.shortcuts import redirect, render
from adm.models.retention import Retention
from adm.models.company import Company
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from decimal import Decimal
import csv
import os
from tkinter import filedialog

from apps.adm.services.services import get_record_string, get_record_value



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
        messages.success(request,'Se ha actualizado con exito el compania')
        return redirect('retention_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def xxx(request):
    
    #guardar en escritorio
    desktop = os.path.expanduser("~/Desktop")
    file = open(os.path.join(desktop, "DATOS.TXT"), "w")
    #elegir Ruta de guardado
    #ruta = filedialog.asksaveasfilename(initialdir = "/",filetypes=[('text file','*.txt')],defaultextension='.txt') # cuadro de dialogo salvar como
    #file=open(ruta, 'w') 



    for item in list_datos:
        if len(item) == 72:
            file.write(str(item)+"\n")
        else:
            print ("Unos de los campos no tiene la longitud esperada")
            break
    file.close()

    print("RET PER")

        # datos registrados en la BD para RETPER.TXT
    ret = [[80,20383473102,"nombre","domicilio",251,"localidad","provincia",'',"codpos"],
            [80,20282237203,"nombre","domicilio",12,"localidad","provincia",'',"codpos"],
            [80,30717645800,"nombre","domicilio",1,"localidad","provincia",'',"codpos"],
            [80,30702355601,"nombre","domicilio",1136,"localidad","provincia",'',"codpos"],
            [80,30708796065,"nombre","domicilio",12,"localidad","provincia",'',"codpos"],
            [80,30714450928,"nombre","domicilio",126,"localidad","provincia",'',"codpos"],
            [80,30707964053,"nombre","domicilio",56,"localidad","provincia",'',"codpos"],
            [80,30717027821,"nombre","domicilio",756,"localidad","provincia",'',"codpos"],
            [80,30715422243,"nombre","domicilio",63,"localidad","provincia",'',"codpos"],
    ]

    # parametros de longitud RETPER.TXT

    long_nombre = 40 
    long_domic = 40
    long_num = 5
    long_local = 15
    long_prov = 15
    long_sinus= 11
    long_codpos = 8

    list_ret = []

    for item in ret:
        list_ret.append(
                get_record_value(str(item[0]),long_tipodoc)+
                get_record_value(str(item[1]),long_doc)+
                get_record_string(str(item[2]),long_nombre)+
                get_record_string(str(item[3]),long_domic)+
                get_record_value(str(item[4]),long_num)+
                get_record_string(str(item[5]),long_local)+
                get_record_string(str(item[6]),long_prov)+
                get_record_string(str(item[7]),long_sinus)+
                get_record_string(str(item[8]),long_codpos)
        )

    #guardar en escritorio
    desktop = os.path.expanduser("~/Desktop")
    file = open(os.path.join(desktop, "RETPER.TXT"), "w")

    for item in list_ret:
        if len(item) == 147:
            file.write(str(item)+"\n")
        else:
            print ("Unos de los campos no tiene la longitud esperada")
            break
    file.close()

    print("The 'DATA.TXT' and 'RETPER.TXT' file were saved successfully. Look for it on your desktop.")

