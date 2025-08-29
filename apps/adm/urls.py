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
    path('company/search', company_search, name='company_search'),
    path('company/update/<str:cuit>', company_update, name='company_update'),
    path('company/upload', company_upload_file, name='company_upload'),
    path('company/delete/<str:cuit>', company_delete, name='company_delete'),
    path('company/add',company_add, name='company_add'),
    path('company/find',company_find_file, name='company_find'),
]

handler404 = handler404
handler500 = handler500