from django.urls import path
from adm.views.views import home, retention_details, retention_generate


urlpatterns = [
	path('', home),
    path('retencion/', retention_details),
    path('retencion/generar/', retention_generate),  
]
