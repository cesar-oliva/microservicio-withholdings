from datetime import date, datetime
from adm.models.company import Company
from tablib import Dataset
from django.shortcuts import redirect, render
from django.contrib import messages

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
            address = request.POST.get('address')
            tax = request.POST.get('tax')
            condition = request.POST.get('condition')
 
            company = Company.objects.get(cuit=cuit)
            company.name = name
            company.address = address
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
            address = request.POST.get('address')
            tax = request.POST.get('tax')
            condition = request.POST.get('condition')
 
            company = Company.objects.create(
                cuit = cuit,
                name = name,
                condition = condition,
                address = address,
                tax = tax,
                state = True,
                date_updated = datetime.now(),)
            company.save() 
            messages.success(request,'Se ha creado con exito el compania %s' % cuit)
            return redirect('companies_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('companies_details')

def file_upload(request):
    try:
        if request.method == "POST":    
            dataset =  Dataset()
            new_company = request.FILES['companyFile']

            if not new_company.name.endswith('xlsx'):
                messages.error(request,'wrong format')    
                return redirect('companies_details')
            
            imported_data = dataset.load(new_company.read(),format='xlsx')
            for data in imported_data:
                obj = Company.objects.filter(cuit=str(data[0]))
                if obj.exists():
                    company = Company.objects.get(cuit=str(data[0]))
                    company.cuit = data[0]
                    company.name = data[2]
                    company.condition = data[1]
                    company.tax = data[3]
                    company.date_updated = datetime.now()
                    company.save()
                else:
                    company = Company.objects.create(
                        cuit = data[0],
                        name = data[2],
                        condition = data[1],
                        tax = data[3],
                        date_updated = datetime.now(),)
                    company.save()  
        messages.success(request,'Data update was successfull')
        return redirect('companies_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('companies_details')

                