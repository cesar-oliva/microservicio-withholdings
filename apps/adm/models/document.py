from django.db import models  # type: ignore
from datetime import datetime
from adm.models.supplierDocumentType import SupplierDocumentType # type: ignore
from adm.models.businessDocumentType import BusinessDocumentType # type: ignore
from adm.models.supplierTaxType import SupplierTaxType # type: ignore


# Create your models here.
class Document(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'document'
        verbose_name_plural = 'documents'
        ordering = ['-number',]

    def __str__(self):
        cadena = str(self.number)           
        return cadena

    businessDocumentType = models.ForeignKey(BusinessDocumentType,on_delete=models.CASCADE)
    supplierDocumentType = models.ForeignKey(SupplierDocumentType,on_delete=models.CASCADE)
    supplierTaxType = models.ForeignKey(SupplierTaxType,on_delete=models.CASCADE)
    date = models.DateField(default=datetime.now, verbose_name='Date')
    number = models.CharField(max_length=5,blank=False, null=False, verbose_name='Number')
    amount = models.DecimalField(default=0.00, max_digits=15, decimal_places=2, blank=False, null=False, verbose_name='Amount')
    base_amount = models.DecimalField(default=0.00, max_digits=15, decimal_places=2, blank=False, null=False, verbose_name='Base Calculation')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    blocked = models.BooleanField(default=True)
    
    def get_fullAmount(self):
        return (self.base_amount * SupplierTaxType.aliquot)
