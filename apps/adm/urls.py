from django.urls import path
from adm.views.company_views import *
from adm.views.retention_views import *
from adm.views.home_views import *
from adm.views.handler404_views import *


urlpatterns = [
	path('', home, name='adm_home'),
    path('retention/pdf/<int:number>', retention_pdf, name='retention_pdf'),
    path('retention/details', retention_details, name='retention_details'),
    path('retention/delete/<int:number>', retention_delete, name='retention_delete'),
    path('retention/add', retention_add, name='retention_add'),
    path('retention/update/<int:number>', retention_update, name='retention_update'),
    path('retention/download', retention_download, name='retention_download'),
    path('company/details', company_details, name='company_details'),
    path('company/update/<int:cuit>', company_update, name='company_update'),
    path('company/upload', company_upload_file, name='company_upload'),
    path('company/delete/<int:cuit>', company_delete, name='company_delete'),
    path('company/add',company_add, name='company_add'),
    path('company/find',company_find_file, name='company_find'),
    path('companies/data/',list_companies, name='list_companies'),
    path('retentions/data/',list_retentions, name='list_retentions'),  
]

handler404 = handler404
handler500 = handler500