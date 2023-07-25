from django.urls import path
from adm.views import adm_retenciones

urlpatterns = [
	path("adm/retenciones/", adm_retenciones ),
]
