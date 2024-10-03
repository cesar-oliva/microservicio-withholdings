from django.db import models # type: ignore
from adm.models.company import Company # type: ignore
from main.models.taxType import TaxType # type: ignore

# Create your models here.
class Supplier(Company):
    class Meta:
        app_label = 'adm'
        verbose_name = 'supplier'
        verbose_name_plural = 'suppliers'
        ordering = ['cuit',]

    def __str__(self):
        return '{}, {}'.format(self.cuit, self.description)
        
    TaxesTypes = models.ManyToManyField(TaxType,  through = 'SupplierTaxType') #ManyToMany
   