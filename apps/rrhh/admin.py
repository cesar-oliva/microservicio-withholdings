from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from rrhh.models import details_vacation, vacation
from rrhh.models import employee,task,address

# Register your models here.

admin.site.register(task.Task)
admin.site.register(address.Address)

@admin.register(employee.Employee)
class EmployeeAdmin(ImportExportModelAdmin): 
    list_display = ('cuil','last_name','first_name','start_date','age','date_creation','date_updated','status') # campos que se 


@admin.register(details_vacation.Details_Vacation)
class Details_VacationAdmin(ImportExportModelAdmin): 
    list_display = ('start_day','end_day','period','state','date_creation','date_updated','status') # campos que se 


@admin.register(vacation.Vacation)
class VacationAdmin(ImportExportModelAdmin): 
    list_display = ('employee','period','vacations_days','enjoyed_days','pending_days','status') # campos que se muestran
    #ordering = ('-employee',) # ordenamiento
    #search_fields = ('employee',) # busqueda
    #list_editable = ('employee',) # campo editable
    #list_display_links = ('employee',) # link para edicion
    #list_filter = ('employee',) # filtro de muestra1
    #list_per_page = 10 # numero de item por pagina
    #exclude = ('date_creation','date_updated') #excluye los campos en el formulario admin
