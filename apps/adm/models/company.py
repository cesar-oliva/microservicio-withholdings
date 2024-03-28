from django.db import models

# Create your models here.
class Company(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'company'
        verbose_name_plural = 'companies'
        ordering = ['cuit',]

    def __str__(self):
        cadena = str(self.cuit)
        return cadena

    cuit = models.CharField(primary_key=True, editable=True, max_length=11)
    name = models.CharField(max_length=190,blank=False, null=False, verbose_name='Name Company')
    street = models.CharField(max_length=40,blank=False, null=False, verbose_name='Street')
    number = models.IntegerField(default=0,max_length=6,blank=True, null=True, verbose_name='Number')
    state =  models.CharField(default='TUCUMAN', max_length=40, blank=False, null=False)
    town = models.CharField(default='SM TUCUMAN', max_length=40, blank=False, null=False)
    zip =  models.IntegerField(default=4000, max_length=8, blank=False, null=False)
    condition =  models.CharField(default='SP', max_length=4, blank=False, null=False)
    tax = models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
