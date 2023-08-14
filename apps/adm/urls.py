from django.urls import path
from adm.views.views import home, retention_details, retention_register

urlpatterns = [
	path('', home),
    path('retencion/', retention_details),
    path('registrarRetencion/', retention_register),

]
