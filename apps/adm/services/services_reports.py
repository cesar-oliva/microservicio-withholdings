from datetime import date, datetime
from adm.models.report import Report
from adm.models.resources import ReportResources
from tablib import Dataset
from django.shortcuts import redirect, render
from django.contrib import messages

def get_reports():
    reports = Report.objects.all();
    return reports

def details_reports(request):
    try:
        reports = Report.objects.filter(state = True).values('cuit','name','address','tax','condition','date_updated')
        return render(request, 'report/report_details.html',context ={'reports':reports,'date': date.today()}) 
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('report_details')

def update_report(request, cuit):
    try:
        if request.method == "POST":    
            cuit =  request.POST.get('cuit')
            name =  request.POST.get('company')
            address = request.POST.get('address')
            tax = request.POST.get('tax')
            condition = request.POST.get('condition')
 
            report = Report.objects.get(cuit=cuit)
            report.name = name
            report.address = address
            report.tax = tax
            report.condition = condition
            report.save()
            messages.success(request,'Se ha actualizado con exito el reporte %s' % cuit)
            return redirect('report_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('report_details')

def add_report(request):
    try:
        if request.method == "POST":    
            cuit =  request.POST.get('cuit')
            name =  request.POST.get('company')
            address = request.POST.get('address')
            tax = request.POST.get('tax')
            condition = request.POST.get('condition')
 
            report = Report.objects.create(
                cuit = cuit,
                name = name,
                condition = condition,
                address = address,
                tax = tax,
                state = True,
                date_updated = datetime.now(),)
            report.save() 
            messages.success(request,'Se ha creado con exito el reporte %s' % cuit)
            return redirect('report_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('report_details')

def file_upload(request):
    try:
        if request.method == "POST":    
            dataset =  Dataset()
            new_report = request.FILES['reportFile']

            if not new_report.name.endswith('xlsx'):
                messages.error(request,'wrong format')    
                return redirect('report_details')
            
            imported_data = dataset.load(new_report.read(),format='xlsx')
            for data in imported_data:
                obj = Report.objects.filter(cuit=str(data[0]))
                if obj.exists():
                    report = Report.objects.get(cuit=str(data[0]))
                    report.cuit = data[0]
                    report.name = data[2]
                    report.condition = data[1]
                    report.tax = data[3]
                    report.date_updated = datetime.now()
                    report.save()
                else:
                    report = Report.objects.create(
                        cuit = data[0],
                        name = data[2],
                        condition = data[1],
                        tax = data[3],
                        date_updated = datetime.now(),)
                    report.save()  
        messages.success(request,'Data update was successfull')
        return redirect('report_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('report_details')

                