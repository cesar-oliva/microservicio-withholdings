from django.db import models
from adm.models.address import Address

# Create your models here.
class Company(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'company'
        verbose_name_plural = 'companies'
        ordering = ['id',]

    def __str__(self):
        cadena = str(self.cuit)
        return cadena

    cuit = models.CharField(unique=True, editable=True, max_length=11)
    name = models.CharField(max_length=190,blank=False, null=False, verbose_name='Name Company')
    address = models.ForeignKey(Address, on_delete=models.CASCADE)
    condition =  models.CharField(default='SP', max_length=4, blank=False, null=False)
    tax = models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
