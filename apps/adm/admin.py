from django.contrib import admin
from adm.models import company, report, retention

# Register your models here.
@admin.register(company.Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('id','name','address','date_creation','date_updated','state')

@admin.register(report.Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('id','id_company','start_date','end_date','tax','date_creation','date_updated','state')

@admin.register(retention.Retention)
class RetentionAdmin(admin.ModelAdmin): 
    list_display = ('id','date','number','id_company','tax','receipt','amount','total','date_creation','date_updated') # campos que se muestran
    ordering = ('-number',) # ordenamiento
    search_fields = ('number','receipt') # busqueda
    list_editable = ('receipt',) # campo editable
    list_display_links = ('number',) # link para edicion
    list_filter = ('id_company',) # filtro de muestra
    list_per_page = 10 # numero de item por pagina
    exclude = ('date_creation','date_updated') #excluye los campos en el formulario admin
    
