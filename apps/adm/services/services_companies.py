from datetime import date, datetime
from django.utils import timezone
from decimal import Decimal
import decimal

from requests import request
from adm.models.company import Company
from tablib import Dataset
from django.shortcuts import redirect, render
import pandas as pd
from django.conf import settings
from pandas import ExcelWriter
from django.contrib import messages
from IPython.display import display
from tabulate import tabulate


def get_companies():
    companies = Company.objects.all();
    return companies

def details_companies(request):
    try:
        companies = Company.objects.filter(status = True)
        return render(request, 'company/companies_details.html',context ={'companies':companies,'date': date.today()}) 
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('companies_details')

def update_company(request, cuit):
    try:
        if request.method == "POST":    
            cuit =  request.POST.get('cuit')
            name =  request.POST.get('company')
            street = request.POST.get('street')
            number = request.POST.get('number')
            zip = request.POST.get('zipe')
            town = request.POST.get('town')
            state = request.POST.get('state')
            condition = request.POST.get('condition')
            tax = Decimal(request.POST.get('tax'))
 
            company = Company.objects.get(cuit=cuit)
            company.name = name
            company.street = street
            company.number = number
            company.zip = zip
            company.town = town
            company.state = state
            company.tax = tax
            company.condition = condition
            company.save()
            messages.success(request,'Se ha actualizado con exito el compania %s' % cuit)
            return redirect('companies_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('companies_details')

def add_company(request):
    try:
        if request.method == "POST":    
            cuit =  request.POST.get('cuit')
            name =  request.POST.get('company')
            street = request.POST.get('street')
            number = request.POST.get('number')
            zip = request.POST.get('zip')
            town = request.POST.get('town')
            state = request.POST.get('state')
            tax = request.POST.get('tax')
            condition = request.POST.get('condition')

            company = Company.objects.create(
                cuit = cuit,
                name = name,
                street = street,
                number = number,
                zip = zip,
                town = town,
                state = state,
                condition = condition,
                tax = tax,
                status = True,
                date_updated = timezone.now())
            company.save() 
            messages.success(request,'Se ha creado con exito el compania %s' % cuit)
            return redirect('companies_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('companies_details')

def file_find(request):
    try:
        if request.method == "GET":    
            cuit =  request.GET.get('cuit')
            date_dt = datetime.today().strftime('%m-%Y')
            df = pd.read_excel(settings.MEDIA_ROOT+'/documents/archivo_'+date_dt+'.xlsx')    
            values = df.values
            for data in values:
                if cuit == str(data[0]):
                    context = {
                        'cuit': str(data[0])
                    }
                    messages.success(request,'Lo he encontrado..!!')
                    return(request,context) 
                else:
                    pass
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('companies_details')

def file_upload(request):
    try:
        print('init: '+str(timezone.now()))
        if request.method == "POST":    
            new_company = request.FILES['companyFile']      
            if not new_company.name.endswith('TXT'):
                messages.error(request,'wrong format')    
                return redirect('companies_details')
            #abrir el archivo, inciiar en la 4 fila
            df = pd.read_csv(new_company, header=4,delimiter=";", encoding='ISO-8859-1')
            # asignar nombre al nuevo archivo de Excel
            date_dt = datetime.today().strftime('%m-%Y')
            df.to_csv(settings.MEDIA_ROOT+'/documents/ACREDITAN_'+date_dt+".TXT", sep='\t', encoding='ISO-8859-1')
            list = create_list(df)
            msj = update_company_best(list)
            messages.success(request,msj)
            print('finish: '+str(timezone.now()))
            return redirect('companies_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('companies_details')
    
                
def create_list(df):
    #guardar los datos en un array
    list = []
    for index, row in df.iterrows():
        list.append((str(row[0][0:11]),str(row[0][40:191]).strip(),str(row[0][16:18]),str(row[0][192:198]).strip()))
    #ordeno la lista    
    return sorted(list, key=lambda lis:lis[0]) 

def search_element(list, cuit):
    size = len(list)
    init = 0
    finish = size-1
    while init <= finish:
        flat = (init+finish)//2
        if list[flat][0]== cuit:
            return flat
        elif list[flat][0]< cuit:
            init = flat+1
        elif list[flat][0]> cuit:
            finish = flat-1
    return -1

def update_company_best(list):
    try:
        company = Company.objects.all()
        for item in company:
            pos = search_element(list, item.cuit)
            if pos == 0 or pos >0:
                if str(list[pos][3]) == "-----":
                    item.cuit = str(list[pos][0])
                    item.name = str(list[pos][1])
                    item.condition = str(list[pos][2])
                    item.tax = Decimal('0.00')
                    item.date_updated = timezone.now()
                    item.save()
                else:
                    item.cuit = str(list[pos][0])
                    item.name = str(list[pos][1])
                    item.condition = str(list[pos][2])
                    item.tax = Decimal(str(list[pos][3]))
                    item.date_updated = timezone.now()
                    item.save()
            else:
                item.condition = "SP"
                item.tax = 7
                item.date_updated = timezone.now()
                item.save()  
        return 'Data update was successfull'
    except Exception as e:
        print('finish: '+str(timezone.now()))
        return 'An error occurred: %s' % e
        
    

def update_company(df):
    company = Company.objects.all()
    find = False
    for item in company:
        find = False
        for index, row in df.iterrows():
            if item.cuit == str(row[0][0:11]):
                if str(row[0][192:198]) == "-----":
                    item.cuit = str(row[0][0:11])
                    item.name = str(row[0][40:191]).strip()
                    item.condition = str(row[0][16:18])
                    item.tax = Decimal('0.00')
                    item.date_updated = timezone.now()
                    item.save()
                    find = True
                    break
                else:
                    item.cuit = str(row[0][0:11])
                    item.name = str(row[0][40:191])
                    item.condition = str(row[0][16:18])
                    item.tax = Decimal(str(row[0][192:198]).strip())
                    item.date_updated = timezone.now()
                    item.save()
                    find = True
                    break
            else:
                pass
        if find:
            pass
        else:
            item.condition = "SP"
            item.tax = 7
            item.date_updated = timezone.now()
            item.save()
    messages.success(request,'Data update was successfull')
    return redirect('companies_details')