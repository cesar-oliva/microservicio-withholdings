from django.db import models

# Create your models here.
class Report(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'report'
        verbose_name_plural = 'reports'
        ordering = ['cuit',]

    def __str__(self):
        cadena = str(self.cuit)
        return cadena

    cuit = models.CharField(primary_key=True, unique=True, editable=True, max_length=11)
    name = models.CharField(max_length=190,blank=False, null=False, verbose_name='Name Company')
    address = models.CharField(max_length=90,blank=True, null=True, verbose_name='Address')
    start_date = models.DateField('start', blank=True, null=True)
    end_date = models.DateField('end', blank=True, null=True)
    condition =  models.CharField(default='CL', max_length=2, blank=False, null=False)
    tax = models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    state = models.BooleanField(default=True)
