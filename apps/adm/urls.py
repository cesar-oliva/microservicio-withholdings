from django.urls import path
from adm.views.report_views import *
from adm.views.retention_views import *
from adm.views.home_views import *


urlpatterns = [
	path('', home, name='home'),
    path('retencion/pdf/<int:number>', retention_pdf, name='retention_pdf'),
    path('retencion/', retention_details, name='retention_details'),
    path('retencion/remove/<int:number>', retention_remove, name='retention_remove'),
    path('retencion/add', retention_add, name='retention_add'),
    path('retencion/update/<int:number>', retention_update, name='retention_update'),
    path('reporte/', report_details, name='report_details'),
    path('reporte/update/<str:cuit>', report_update, name='report_update'),
    path('reporte/upload', report_upload_file, name='report_upload'),
    path('reporte/add', report_add, name='report_add'),
]
