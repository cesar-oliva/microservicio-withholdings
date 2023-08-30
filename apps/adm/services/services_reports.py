from datetime import date, datetime
from adm.models.report import Report
from adm.models.resources import ReportResources
from tablib import Dataset
from django.shortcuts import redirect, render
from django.contrib import messages

def details_reports(request):
    try:
        reports = Report.objects.all()
        return render(request, 'report/report_details.html',context ={'reports':reports,'date': date.today()}) 
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('report_details')

def update_report(request, cuit):
    try:
        if request.method == "POST":    
            cuit =  request.POST.get('cuit')
            name =  request.POST.get('company')
            print(name)
            address = request.POST.get('address')
            tax = request.POST.get('tax')
            condition = request.POST.get('condition')
            start_date = request.POST.get('start_date')
            end_date = request.POST.get('end_date')
 
            report = Report.objects.get(cuit=cuit)
            #report.name = name
            report.address = address
            report.tax = tax
            report.condition = condition
            report.start_date = start_date
            report.end_date = end_date
            report.save()
            messages.success(request,'Se ha actualizado con exito el reporte %s' % cuit)
            return redirect('report_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('report_details')


def file_upload(request):
    try:
        if request.method == "POST":    
            report_resource = ReportResources()
            dataset =  Dataset()
            new_report = request.FILES['reportFile']

            if not new_report.name.endswith('xlsx'):
                messages.error(request,'wrong format')    
                return redirect('report_details')
            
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
        messages.success(request,'Data update was successfull')
        return redirect('report_details')
    except Exception as e:
        messages.error(request,'Ha ocurrido un error %s' % e)
        return redirect('report_details')

                