from datetime import datetime
import io
import mimetypes
import os
from django.contrib import messages
import zipfile
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import redirect, render
import pandas as pd
import requests
from adm.models.company import Company
from adm.models.retention import Retention

def generate_request(url, params={}):
    response = requests.get(url, params=params)

    if response.status_code == 200:
        return response.json()

def get_username(params={}):
    response = generate_request('https://randomuser.me/api', params)
    if response:
       user = response.get('results')[0]
       return user.get('name').get('first')
    return ''

def import_FileFromExcel(file,sheet_name):
    df = None
    df = pd.read_excel(file,sheet_name)
    values = df.values
    return values

def get_record_value(value,long):
    long_value = len(value)
    if long_value == long:
        return value
    elif long_value < long:
        return value.zfill(long)
    elif long_value > long:
        cant = long_value - long
        return value[:cant]
    else:
        return "Ha ocurrido un error, la longitud del dato supera lo permitido"
        
def get_record_string_after(value,long):
    text = ""
    long_value = len(value)
    if long_value == long:
        return value
    elif long_value < long:
        cant = long-long_value
        for i in range(cant):
            text = text+" "
        return value+text
    elif long_value > long:
        return value[:long]
    else:
        return "Ha ocurrido un error, la longitud del dato"+value+"supera lo permitido"
    
def get_record_string_before(value,long):
    text = ""
    long_value = len(value)
    if long_value == long:
        return value
    elif long_value < long:
        cant = long-long_value
        for i in range(cant):
            text = " "+text
        return text+value
    elif long_value > long:
        cant = long_value - long
        return value[:cant]
    else:
        return "Ha ocurrido un error, la longitud del dato"+value+"supera lo permitido"
     
def download_reports(request):
    try:
        if request.method == "POST":
            year =  request.POST.get('year')
            month = request.POST.get('month')
            get_report_retention(request,year,month)
            get_report_company(request,year,month)
            get_export_retention_to_excel(request,year,month)
            response = get_report_datos()
            return response
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('retention_details')

def get_report_datos():
    NAME_ZIP = 'report.zip'
    PATH_DATOS = os.path.join(settings.MEDIA_ROOT+'/documents/', "DATOS.TXT")
    PATH_RETPER = os.path.join(settings.MEDIA_ROOT+'/documents/', "RETPER.TXT")
    PATH_RETENT = os.path.join(settings.MEDIA_ROOT+'/documents/', "RETENT.xlsx")
    PATH_ZIP = os.path.join(settings.MEDIA_ROOT+'/documents/',NAME_ZIP)
    zip_io = io.BytesIO()

    with zipfile.ZipFile(zip_io, mode='w') as myzip:
        myzip.write(PATH_DATOS, arcname='DATOS.TXT')
        myzip.write(PATH_RETPER, arcname='RETPER.TXT')
        myzip.write(PATH_RETENT, arcname='RETENT.xlsx')  
        
    response = HttpResponse(zip_io.getvalue(), content_type='application/x-zip-compressed')    
    response['Content-Disposition'] = 'attachment; filename={}'.format(NAME_ZIP)
    response['Content-Length'] = zip_io.tell()
    return response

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
   
#construye archivo DATOS.XT
def get_report_retention(request,year,month):
    list_retention = []
    retentions = Retention.objects.filter(status=True)
    try:
        #crea DATOS TXT
        for item in retentions:
            if str(item.date.year) == str(year) and str(item.date.month)==str(month): 
                list_retention.append(
                        get_record_value(str(item.date).replace('-',''),long_fecha)+
                        get_record_value(str(item.document_type),long_tipodoc)+
                        get_record_value(str(item.cuit),long_doc)+
                        get_record_value(str(item.receipt_type),long_tipo_comp)+
                        get_record_string_after(str(item.letter),long_letra)+
                        get_record_value(str(item.place_of_issue),long_cod_emis)+
                        get_record_value(str(item.number_receipt),long_numero)+
                        get_record_value(str(item.base_calculation),long_base_calc)+
                        get_record_value(str(item.tax),long_porc_alic)+
                        get_record_value(str(item.total_tax),long_mont_ret)     
                )
        file = open(os.path.join(settings.MEDIA_ROOT+'/documents/', "DATOS.TXT"), "w")
        for item in list_retention:
            if len(item) == 72:
                file.write(str(item)+"\n")
            else:
                messages.error(request,"Unos de los campos no tiene la longitud esperada: [%s]" % item)
                break
        file.close()
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return render('retention_details')


#construye archivo RETENT.xls
def get_export_retention_to_excel(request,year,month):
    list_retention = []
    retentions = Retention.objects.filter(status=True)
    try:
        #crea RETENT excel
        for item in retentions:
            if str(item.date.year) == str(year) and str(item.date.month)==str(month): 
                list_retention.append([
                    item.date,
                    item.document_type,
                    item.cuit,
                    Company.objects.get(cuit = item.cuit).name,
                    item.receipt_type,
                    item.letter,
                    item.place_of_issue,
                    item.base_calculation,
                    item.tax,
                    item.total_tax
                ])                
        # Conviertes la lista en un dataframe
        df = pd.DataFrame(list_retention,columns=['date','document_type','cuit','name','receipt_type','letter','place_of_issue','base_calculation','tax','total_tax'])
        #df_order = df.sort_values(['date','cuit'])
        # Guardas el dataframe en formato de excel
        PATH = str(settings.MEDIA_ROOT+'/documents/RETENT.xlsx')
        writer = pd.ExcelWriter(PATH,engine='xlsxwriter')
        df.to_excel(writer,sheet_name='Retentions',index=False)
        writer.close() 
        

    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return render('retention_details')

# parametros de longitud RETPER.TXT
long_nombre = 40 
long_domic = 40
long_num = 5
long_local = 15
long_prov = 15
long_sinus= 11
long_codpos = 8
########################

#construye archivo RETPER.TXT
def get_report_company(request,year,month):
    list_companies = []
    retentions = Retention.objects.filter(status=True)
    try:
        #crea RETPER TXT
        for item in retentions:
            if str(item.date.year) == str(year) and str(item.date.month) ==str(month): 
                company = Company.objects.filter(cuit=item.cuit).values()
                for diccionary in company:
                    value = list(diccionary.values())     
                    list_companies.append(
                        get_record_value(str(item.document_type),long_tipodoc)+
                        get_record_value(str(item.cuit),long_doc)+
                        get_record_string_after(value[1],long_nombre)+
                        get_record_string_after(value[2],long_domic)+
                        get_record_value(str(value[3]),long_num)+
                        get_record_string_after(value[5],long_local)+
                        get_record_string_after(value[4],long_prov)+
                        get_record_string_after(str("           "),long_sinus)+
                        get_record_string_before(str(value[6]),long_codpos)    
                    )
        file = open(os.path.join(settings.MEDIA_ROOT+'/documents/', "RETPER.TXT"), "w")
        for item in list_companies:
            if len(item) == 147:
                file.write(str(item)+"\n")
            else:
                messages.error(request,"Unos de los campos no tiene la longitud esperada: [%s]" % item)
                break
        file.close()
    except Exception as e:
        messages.error(request,'Ha ocurrido un error en report company %s' % e)
        #return render('retention_details')
