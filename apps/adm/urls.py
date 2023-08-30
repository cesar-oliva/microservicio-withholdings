from django.urls import path
from adm.views.report_views import *
from adm.views.retention_views import *
from adm.views.home_views import *


urlpatterns = [
	path('', home, name='home'),
    path('retention/pdf/<int:number>', retention_pdf, name='retention_pdf'),
    path('retention/', retention_details, name='retention_details'),
    path('retention/remove/<int:number>', retention_remove, name='retention_remove'),
    path('retention/add', retention_add, name='retention_add'),
    path('report/', report_details, name='report_details'),
    path('report/update/<str:cuit>', report_update, name='report_update'),
    path('report/upload', report_upload_file, name='report_upload'),
]
