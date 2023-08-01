from django.contrib import admin
from rrhh.models import employee,task,address

# Register your models here.

admin.site.register(employee.Employee)
admin.site.register(task.Task)
admin.site.register(address.Address)
