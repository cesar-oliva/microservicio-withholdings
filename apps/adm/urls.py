from django.urls import path
from adm.views.views import index, retention_details, retention_generate


urlpatterns = [
	path('', index),
    path('retencion/', retention_details),
    path('retencion/generar/', retention_generate),  
]
