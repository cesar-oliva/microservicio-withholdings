from django.contrib import admin
from adm.models import retention, company, resources
from import_export.admin import ImportExportModelAdmin


# Register your models here.

@admin.register(company.Company)
class CompanyAdmin(ImportExportModelAdmin):
    resource_class = resources.Resources
    list_display = ('cuit','name','street','number','town','state','zip','condition','tax','date_creation','date_updated','status')
    ordering =('cuit',)
    search_fields = ('cuit','name') # busqueda

@admin.register(retention.Retention)
class RetentionAdmin(ImportExportModelAdmin): 
    list_display = ('number','date','cuit','tax','number_receipt','amount','base_calculation','total_tax','date_creation','date_updated','status') # campos que se muestran
    ordering = ('-number',) # ordenamiento
    search_fields = ('number','cuit__cuit') # busqueda
    #list_editable = ('number_receipt',) # campo editable
    list_display_links = ('number',) # link para edicion
    list_filter = ('cuit',) # filtro de muestra1
    list_per_page = 10 # numero de item por pagina
    exclude = ('date_creation','date_updated') #excluye los campos en el formulario admin
class UserAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'first_name', 'last_name', 'email',
        'is_staff', 'role', 'user_in_charge'
    )

    @admin.display(ordering='last_name', description='Role')
    def role(self, obj):
        return obj.profile.role

    @admin.display(ordering='last_name', description='Ejecutivo a Cargo')
    def user_in_charge(self, obj):
        return obj.profile.user_in_charge
