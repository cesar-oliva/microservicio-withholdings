from datetime import datetime
from adm.models.report import Report
from adm.models.resources import ReportResources
from tablib import Dataset


def details_reports():
    try:
        reports = Report.objects.all()
        context = {
            'reports':reports,
        }
        return context
    except Exception as e:
        return e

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
