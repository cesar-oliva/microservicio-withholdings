from django.db import models # type: ignore
from adm.models.supplier import Supplier # type: ignore
from main.models.town import Town # type: ignore


# Create your models here.
class SupplierPointOfSale(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'supplierPointOfSale'
        verbose_name_plural = 'suppliersPointsOfSales'
        ordering = ['cuit',]

    def __str__(self):
        cadena = (self.cuit)
        return cadena
    
    cuit = models.ForeignKey(Supplier,  db_column='cuit', on_delete=models.CASCADE)
    number = models.CharField(default=0,max_length=5,blank=True, null=False, verbose_name='Number')
    address = models.CharField(max_length=150,blank=False, null=False, verbose_name='Address')
    email = models.CharField(max_length=128,blank=False, null=False, verbose_name='Email')
    town = models.ForeignKey(Town, on_delete=models.CASCADE)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    blocked = models.BooleanField(default=False)