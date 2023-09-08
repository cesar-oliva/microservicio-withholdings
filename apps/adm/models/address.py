from django.db import models
from adm.models.company import Company

# Create your models here.
class Address(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'address'
        verbose_name_plural = 'addresses'
        ordering = ['id',]

    def __str__(self):
        cadena = str(self.street+" "+str(self.number))
        return cadena
    
    cuit = models.ForeignKey(Company, on_delete=models.CASCADE)
    street = models.CharField(max_length=40,blank=False, null=False, verbose_name='Street')
    number = models.CharField(max_length=6,blank=True, null=True, verbose_name='Number')
    town =  models.CharField(default='TUCUMAN', max_length=40, blank=False, null=False)
    state = models.CharField(default='SM TUCUMAN', max_length=40, blank=False, null=False)
    zipe =  models.CharField(default='4000', max_length=8, blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
