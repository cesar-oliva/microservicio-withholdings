from django.urls import path
from adm.views import index, details_retention, generate_retention


urlpatterns = [
	path('', index),
    path('retention/generate/', generate_retention),
    path('retention/details/', details_retention)
]
