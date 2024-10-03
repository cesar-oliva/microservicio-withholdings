from django.db import models # type: ignore
from adm.models.supplier import Supplier  # type: ignore
from main.models.taxType import TaxType  # type: ignore
from datetime import datetime

# Create your models here.
class SupplierTaxType(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'supplierTaxType'
        verbose_name_plural = 'suppliersTaxesTypes'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.cuit)
        return cadena
    
    cuit = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    taxType = models.ForeignKey(TaxType, on_delete=models.CASCADE)
    aliquot= models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False, verbose_name='Aliquot')
    valid_from = models.DateTimeField(default=datetime.now, verbose_name='Date',null=False) # se registra una sola vez
    valid_to = models.DateTimeField(null=True) #va cambiando a medida que se actualiza
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    blocked = models.BooleanField(default=False)