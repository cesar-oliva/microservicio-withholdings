from django.contrib import admin
from adm.models import report, retention
from import_export.admin import ImportExportModelAdmin
# Register your models here.

@admin.register(report.Report)
class ReportAdmin(ImportExportModelAdmin):
    list_display = ('cuit','name','address','condition','tax','date_creation','date_updated','state')
    ordering =('cuit',)
    search_fields = ('cuit','name') # busqueda

@admin.register(retention.Retention)
class RetentionAdmin(ImportExportModelAdmin): 
    list_display = ('id','date','number','cuit_company','tax','number_receipt','amount','base_calculation','total_tax','date_creation','date_updated') # campos que se muestran
    ordering = ('-number',) # ordenamiento
    search_fields = ('number','cuit_company') # busqueda
    #list_editable = ('number_receipt',) # campo editable
    list_display_links = ('number',) # link para edicion
    list_filter = ('cuit_company',) # filtro de muestra
    list_per_page = 10 # numero de item por pagina
    exclude = ('date_creation','date_updated') #excluye los campos en el formulario admin
    
