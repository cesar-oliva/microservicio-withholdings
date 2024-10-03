from django.db import models # type: ignore
from adm.models.businessPointOfSale import BusinessPointOfSale # type: ignore
from datetime import datetime

# Create your models here.
class BusinessDocumentType(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'businessDocumentType'
        verbose_name_plural = 'businessDocumentsTypes'
        ordering = ['id',]

    def __str__(self):
        cadena = (self.id)
        return cadena
    
    bussinesPointOfSale = models.ForeignKey(BusinessPointOfSale, on_delete=models.CASCADE)
    description = models.CharField(max_length=190,blank=False, null=False, verbose_name='Name Supplier Point')
    code = models.CharField(default=0,max_length=3,blank=True, null=False, verbose_name='Code')
    letter = models.CharField(default=0,max_length=1,blank=True, null=False, verbose_name='Letter')
    valid_from = models.DateTimeField(default=datetime.now, verbose_name='Date',null=False) # se registra una sola vez
    valid_to = models.DateTimeField(null=True) #va cambiando a medida que se actualiza
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    blocked = models.BooleanField(default=False)
