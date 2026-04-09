from datetime import date, datetime
from django.utils import timezone
from decimal import Decimal
from requests import request
from adm.models.company import Company
from django.shortcuts import redirect, render
import pandas as pd
from django.conf import settings
from django.contrib import messages
from IPython.display import display
import os
import chardet
import time
from io import StringIO
from django.http import JsonResponse # si tenés esa función
import threading
from apps.adm.globals import company_dict
from django.core.cache import cache


def get_companies():
    companies = Company.objects.all();
    return companies

def details_company(request):
    try:
        companies = Company.objects.filter(status = True)
        if companies[0].date_updated.month == datetime.now().month:
            return render(request, 'company/company_details.html',context ={'companies':companies,'date': date.today()}) 
        else:
            messages.error(request,'Debe actualizar las alicuotas para el mes: %s' % str(datetime.now().month))
            return render(request, 'company/company_details.html',context ={'companies':companies,'date': date.today()})
    except Exception as e:
        messages.error(request,'Ha ocurrido un error en detalle %s' % e)
        return redirect('company_details')

def update_company(request, cuit):
    try:
        if request.method == "POST":    
            #name = request.POST.get('company')
            street = request.POST.get('street')
            number = request.POST.get('number')
            zip = request.POST.get('zip')
            town = request.POST.get('town')
            state = request.POST.get('state')
            #condition = request.POST.get('condition')
            #tax = Decimal(request.POST.get('tax'))
            
            company = Company.objects.get(cuit=cuit)
            #company.name = name
            company.street = street
            company.number = number
            company.zip = zip
            company.town = town
            company.state = state
            #company.tax = tax
            #company.condition = condition
            company.save()
            messages.success(request,'Se ha actualizado con exito el compania %s' % cuit)
            return redirect('company_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('company_details')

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

            value = file_find_dict(request,cuit, name)

            company = Company.objects.create(
                cuit = cuit,
                name = value['name'],
                street = street,
                number = number,
                zip = zip,
                town = town,
                state = state,
                condition = value['condition'],
                tax = value['tax'],
                status = True,
                date_updated = timezone.now())
            company.save() 
        messages.success(request,'Se ha creado con exito el compania %s' % cuit)
        return redirect('company_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('company_details')
""" 
def file_find(request,cuit, name):
    try: 
        list = create_list()
        pos = search_element(list, cuit)
        if pos == 0 or pos >0:
            if str(list[pos][3]) == "-----":
                tax = Decimal('0.00')
                context = {
                    'cuit': str(list[pos][0]),
                    'name': str(list[pos][1]),
                    'condition': str(list[pos][2]),
                    'tax': tax
                }
            else:
                tax = Decimal(str(list[pos][3]))
                context = {
                    'cuit': str(list[pos][0]),
                    'name': str(list[pos][1]),
                    'condition': str(list[pos][2]),
                    'tax': tax
                }
        else:
            tax = Decimal('7.00')
            context = {
                    'cuit':cuit,
                    'name':name,
                    'condition': "SP",
                    'tax': tax
                }
        return(context) 
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e) """

def detect_encoding(file):
    raw_data = file.read(10000)  # Leer una muestra de 10,000 bytes
    result = chardet.detect(raw_data)
    return result['encoding']

def file_upload(request): 
    try:
        print('init: ' + str(timezone.now()))
        if request.method == "POST":    
            new_company = request.FILES['companyFile']      
            
            # Verificar si el archivo tiene la extensión .txt
            if not new_company.name.lower().endswith('txt'):
                messages.error(request, 'Formato incorrecto, se esperaba un archivo .txt')    
                return redirect('company_details')
            
            # Detectar la codificación del archivo
            encoding = detect_encoding(new_company)
            print(f"Detected encoding: {encoding}")
            
            # Leer el archivo como binario y decodificarlo con la codificación detectada
            file_content = new_company.read().decode(encoding, errors='replace')
            file_buffer = StringIO(file_content)  # Usar StringIO para tratar el contenido como archivo

            # Abrir el archivo con la codificación detectada en la fila 4
            df = pd.read_csv(file_buffer, header=4, delimiter='\t', encoding=encoding, index_col=None)

     
            
            # Asignar nombre al nuevo archivo de texto con la fecha actual
            date_dt = timezone.now().strftime('%m-%Y')
            file_path = os.path.join(settings.MEDIA_ROOT, 'documents', f'ACREDITAN_{date_dt}.txt')

            # Guardar el DataFrame como archivo .txt
            df.to_csv(file_path, sep='\t', encoding='ISO-8859-1', index=False)
            
             # 🧵 Ejecutar procesamiento en segundo plano
            process_company_file()
            #list = create_list()  
            msj = refresh_company()
  
            messages.success(request, msj)
            print('finish: ' + str(timezone.now()))
            return redirect('company_details')

    except Exception as e:
        messages.error(request, f'Ha ocurrido un error: {str(e)}')
        return redirect('company_details')
""" 
LINUX
def file_upload(request):
    try:
        print('init: '+str(timezone.now()))
        if request.method == "POST":    
            new_company = request.FILES['companyFile']      
            if not new_company.name.endswith('TXT'):
                messages.error(request,'wrong format')    
                return redirect('company_details')
            #abrir el archivo, inciiar en la 4 fila
            df = pd.read_csv(new_company, header=4,delimiter='\t', encoding='ISO-8859-1',index_col=None)

            print(df)
            # asignar nombre al nuevo archivo de Excel
            date_dt = datetime.today().strftime('%m-%Y')
            df.to_csv(settings.MEDIA_ROOT+'/documents/ACREDITAN_'+date_dt+".txt", sep='\t', encoding='ISO-8859-1', index=False)
            list = create_list()
            msj = refresh_company(list)
            messages.success(request,msj)
            print('finish: '+str(timezone.now()))
            return redirect('company_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('company_details')
 """
def delete_company(request, cuit):
    try:
        company= Company.objects.get(cuit= cuit)
        company.status = False
        company.save()
        messages.error(request,'Se ha eliminado con exito la empresa %s' % cuit)
        return redirect('company_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('company_details') 
    
""" def search_company(request):
    if request.method == 'POST':
        try:
            cuit = request.POST.get('cuit')
            
            context = file_find(request, cuit, name='none')
            if context['condition'] == "SP": 
                return JsonResponse({
                    'status': 'warning',
                    'message': f'El CUIT {cuit} no está en el listado se aplica la alicuota mas alta.',
                    'data': context
                })
            return JsonResponse({
                'status': 'success',
                'message': f'CUIT {cuit} encontrado. Alícuota: {context["tax"]}%',
                'data': context
            })
        except Exception as e:
            return JsonResponse({'status': 'danger', 'message': f'Ha ocurrido un error: {e}'})
    return JsonResponse({'status': 'warning', 'message': 'Método no permitido'}, status=405)  
     """
""" def create_list():
    date_dt = datetime.today().strftime('%m-%Y')
    df = pd.read_csv(settings.MEDIA_ROOT+'/documents/ACREDITAN_'+date_dt+'.txt',header=4,delimiter=";", encoding='ISO-8859-1') 
    #guardar los datos en un array
    list = []
    for index, row in df.iterrows():
        list.append((str(row[0][0:11]),str(row[0][40:191]).strip(),str(row[0][16:18]),str(row[0][192:198]).strip()))
    #ordeno la lista por el primer campo [0] 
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
    return -1 """
""" 
def refresh_company(list):
    try:
        company = Company.objects.all()
        for item in company:

            pos = search_element(list, item.cuit)
            print('post'+ str(pos))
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
        return 'An error occurred: %s' % e """

def refresh_company():
    try:
        company_queryset = Company.objects.all()

        for item in company_queryset:
            cuit = item.cuit

            if cuit in company_dict:
                new_cuit, new_name, new_condition, new_tax = company_dict[cuit]

                item.cuit = new_cuit
                item.name = new_name
                item.condition = new_condition

                # Asegurarse de que tax sea Decimal
                if not isinstance(new_tax, Decimal):
                    new_tax = Decimal(new_tax)

                if new_condition == "CM":
                    item.tax = new_tax / 2
                    print(f"Updating {cuit}: {new_name}, Condition: {new_condition}, Tax reduced: {item.tax}")
                else:
                    item.tax = new_tax
                    print(f"Updating {cuit}: {new_name}, Condition: {new_condition}, Tax: {item.tax}")

            else:
                item.condition = "SP"
                item.tax = Decimal('7.00')
                print(f"CUIT {cuit} not found in dictionary, setting to SP with tax 7.00")

            item.date_updated = timezone.now()
            item.save()

        return 'Data update was successful'

    except Exception as e:
        return f'An error occurred: {e}'

def process_company_file():
    try:
        date_dt = datetime.today().strftime('%m-%Y')
        file_path = os.path.join(settings.MEDIA_ROOT, f'documents/ACREDITAN_{date_dt}.txt')
        df = pd.read_csv(file_path, header=4, delimiter="\t", encoding='ISO-8859-1')

        temp_dict = {}
        for index, row in df.iterrows():
            cuit = str(row.iloc[0][0:11])
            name = str(row.iloc[0][40:191]).strip()
            cond  = str(row.iloc[0][16:18])
            tax = str(row.iloc[0][192:198]).strip()
            
            if tax == '-----':
                tax = Decimal('0.00')
                
            temp_dict[cuit] = (cuit, name, cond, tax)

        # Actualizar el diccionario global
        company_dict.clear()
        company_dict.update(temp_dict)
        print("✔️ Diccionario actualizado en segundo plano")
        print(f"📊 Total de empresas cargadas: {len(company_dict)}")
     
        # Guardamos el diccionario en cache después de procesarlo
        cache.set('company_dict', temp_dict, timeout=None)
        print(f"📦 Diccionario cargado en cache con {len(temp_dict)} elementos")
    except Exception as e:
        print(f"❌ Error al procesar el archivo: {e}")
        
def search_company_opt(request): 
    if request.method == 'POST':
        try:
            cuit = request.POST.get('cuit')
            #company_data = company_dict.get(cuit)
            company_dict = cache.get('company_dict', {})
                        
            # CUIT recibido
            cuit_input = request.POST.get('cuit', '').strip().replace('-', '')
            print(f"🔎 CUIT recibido (normalizado): '{cuit_input}'")

            # Primeras 5 claves del diccionario
            sample_keys = list(company_dict.keys())[:5]
            print("📌 Primeras claves del diccionario:")
            for key in sample_keys:
                print(f"  '{key}'")

            # Comparación simple
            for key in sample_keys:
                if key == cuit_input:
                    print(f"✅ Coincidencia exacta encontrada: {key}")
                elif key.endswith(cuit_input) or key.startswith(cuit_input):
                    print(f"⚠ Coincidencia parcial encontrada: {key}")
                elif cuit_input in key or key in cuit_input:
                    print(f"⚠ Contiene parcialmente: {key}")

            # Número de coincidencias exactas en todo el diccionario
            matches = [k for k in company_dict.keys() if k == cuit_input]
            print(f"📊 Coincidencias exactas en todo el diccionario: {len(matches)}")
            
            company_data = company_dict.get(cuit)
            print(f"🔎 CUIT recibido: '{cuit}'")
            print(f"🔎 Tipo: {type(cuit)}")
            print(f"🔎 Ejemplo clave dict: '{next(iter(company_dict.keys()))}'")

            print(f"🧠 PID actual: {os.getpid()}") 
            # DEBUG del diccionario
            print(f"📊 Tamaño del diccionario: {len(company_dict)}")

            if company_dict:
                first_key = next(iter(company_dict))
                first_value = company_dict[first_key]

                print(f"🔑 Primer CUIT en dict: '{first_key}'")
                print(f"📦 Datos asociados: {first_value}")
                print(f"🔤 Tipo clave: {type(first_key)}")
            else:
                print("❌ El diccionario está vacío")
                                    
            if not company_data:
                # Si no está en el diccionario, devuelvo el caso especial
                return JsonResponse({
                    'status': 'warning',
                    'message': f'El CUIT {cuit} no está en el listado. Se aplica la alícuota más alta 7%.',
                    'data': {'condition': 'SP', 'cuit': cuit}
                })
            
            # Ejemplo: extraigo información relevante del registro
            _, name, cond, tax = company_data
          
            context = {
                'condition': 'OK',
                'name': name,
                'tax': tax,
                'cuit': cuit,
                'cond': cond
            }

            if(cond == 'CM'):
                aliquota_reducida = Decimal(tax) / 2
                return JsonResponse({
                    'status': 'success',
                    'message': f'CUIT {cuit} encontrado. Alícuota reducida por CM: {aliquota_reducida}%',
                    'data': context
                })
            else:
                aliquota_normal = Decimal(tax)
                return JsonResponse({
                    'status': 'success',
                    'message': f'CUIT {cuit} encontrado. Alícuota: {aliquota_normal}%',
                    'data': context
                })


        except Exception as e:
            return JsonResponse({
                'status': 'danger',
                'message': f'Ha ocurrido un error: {e}'
            })
    
    return JsonResponse({
        'status': 'warning',
        'message': 'Método no permitido'
    }, status=405)
    
def file_find_dict(request, cuit, name):
    try:
        company_data = company_dict.get(cuit)

        if company_data:
            _, real_name, condition, raw_tax = company_data

            if raw_tax == "-----":
                tax = Decimal('0.00')
            else:
                tax = Decimal(str(raw_tax))

            context = {
                'cuit': cuit,
                'name': real_name,
                'condition': condition,
                'tax': tax
            }
        else:
            # No está en el diccionario
            tax = Decimal('7.00')
            context = {
                'cuit': cuit,
                'name': name,
                'condition': "SP",
                'tax': tax
            }

        return context

    except Exception as e:
        messages.error(request, f'Ha ocurrido un error: {e}')
        return None