from django.urls import path
from adm.views.views import home, retention_details, retention_generate,list_retentions


urlpatterns = [
	path('', home),
    path('retencion/', list_retentions),
    path('retencion/generar/', retention_generate),  
]
