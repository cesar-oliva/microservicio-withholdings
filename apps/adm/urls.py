from django.urls import path
from adm.views.views import home, retention_generate, retention_add, retention_details

urlpatterns = [
	path('', home, name='home'),
    path('retention/generate', retention_generate, name='generate'),
    path('retention/add', retention_add, name='add'),
    path('retention/details', retention_details, name='details'),
]
