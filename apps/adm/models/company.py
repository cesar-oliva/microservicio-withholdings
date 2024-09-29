from django.db import models
from main.models.town import Town

# Create your models here.
class Company(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'company'
        verbose_name_plural = 'companies'
        ordering = ['cuit',]

    def __str__(self):
        cadena = (self.cuit)
        return cadena
    
    cuit = models.CharField(primary_key=True, editable=True, max_length=11)
    name = models.CharField(max_length=190,blank=False, null=False, verbose_name='Name Company')
    street = models.CharField(max_length=40,blank=False, null=False, verbose_name='Street')
    number = models.IntegerField(default=0,blank=True, null=True, verbose_name='Number')
    town = models.ForeignKey(Town, on_delete=models.CASCADE, blank=True, null=True)
    condition =  models.CharField(default='SP', max_length=4, blank=False, null=False)
    tax = models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
