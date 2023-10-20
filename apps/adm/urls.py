from django.urls import path
from adm.views.company_views import *
from adm.views.retention_views import *
from adm.views.home_views import *


urlpatterns = [
	path('', home, name='home'),
    path('retencion/pdf/<int:number>', retention_pdf, name='retention_pdf'),
    path('retenciones/', retention_details, name='retentions_details'),
    path('retencion/remove/<int:number>', retention_remove, name='retention_remove'),
    path('retencion/add', retention_add, name='retention_add'),
    path('retencion/update/<int:number>', retention_update, name='retention_update'),
    path('empresas/', companies_details, name='companies_details'),
    path('empresa/update/<str:cuit>', company_update, name='company_update'),
    path('empresa/upload', company_upload_file, name='company_upload'),
    path('empresa/add',company_add, name='company_add'),
    path('empresa/find',company_find_file, name='company_find'),
]
 