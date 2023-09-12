from django.db import models
from import_export import resources
from adm.models.company import Company

# Create your models here.
class Resources(resources.ModelResource):
    class Meta:
        model = Company
        exclude = ('id',)
        import_id_fields = ['cuit']
