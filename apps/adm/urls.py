from django.urls import path
from adm.views.views import home, reports_details, retention_register

urlpatterns = [
	path('', home),
    path('retencion/', reports_details),
    path('registrarRetencion/', retention_register),

]
