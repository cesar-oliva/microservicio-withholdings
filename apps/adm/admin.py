from django.contrib import admin
from adm.models import retention, address, company
from import_export.admin import ImportExportModelAdmin

# Register your models here.

@admin.register(company.Company)
class CompanyAdmin(ImportExportModelAdmin):
    list_display = ('id','cuit','address','name','condition','tax','date_creation','date_updated','status')
    ordering =('cuit',)
    search_fields = ('cuit','name') # busqueda

@admin.register(retention.Retention)
class RetentionAdmin(ImportExportModelAdmin): 
    list_display = ('id','date','number','cuit','tax','number_receipt','amount','base_calculation','total_tax','date_creation','date_updated','status') # campos que se muestran
    ordering = ('-number',) # ordenamiento
    search_fields = ('number','cuit') # busqueda
    #list_editable = ('number_receipt',) # campo editable
    list_display_links = ('number',) # link para edicion
    list_filter = ('cuit',) # filtro de muestra
    list_per_page = 10 # numero de item por pagina
    exclude = ('date_creation','date_updated') #excluye los campos en el formulario admin

@admin.register(address.Address)
class AddressAdmin(ImportExportModelAdmin): 
    list_display = ('id','street','number','town','state','zipe','date_creation','date_updated','status') # campos que se muestran
    ordering = ('id',) # ordenamiento
    search_fields = ('street','state') # busqueda
    #list_editable = ('number_receipt',) # campo editable
    list_display_links = ('street',) # link para edicion
    list_filter = ('street',) # filtro de muestra
    list_per_page = 10 # numero de item por pagina
    exclude = ('date_creation','date_updated') #excluye los campos en el formulario admin