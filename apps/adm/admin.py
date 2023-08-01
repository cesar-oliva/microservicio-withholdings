from django.contrib import admin
from adm.models import company, report, retention

# Register your models here.
admin.site.register(company.Company)
admin.site.register(report.Report)
admin.site.register(retention.Retention)