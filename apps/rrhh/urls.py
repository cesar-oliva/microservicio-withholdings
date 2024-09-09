from django.urls import path
from rrhh.views.employee_views import *
from rrhh.views.home_views import *


urlpatterns = [
	path('', home, name='home'),
    path('employee/details', employee_details, name='employee_details'),
]
