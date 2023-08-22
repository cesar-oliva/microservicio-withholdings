from django.urls import path
from adm.views.views import home, retention_generate, retention_add, retention_details, retention_pdf, retention_upload_file

urlpatterns = [
	path('', home, name='home'),
    path('retention/report/<int:number>', retention_pdf, name='pdf'),
    path('retention/generate', retention_generate, name='generate'),
    path('retention/add', retention_add, name='add'),
    path('retention/details', retention_details, name='details'),
    path('retention/upload', retention_upload_file, name='upload'),
]
