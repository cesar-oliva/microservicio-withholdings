from django.db import models
from datetime import datetime
from adm.models.company import Company

# Create your models here.
class Retention(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'retention'
        verbose_name_plural = 'retentions'
        ordering = ['number']

    def __str__(self):
        return self.receipt

    date = models.DateField(default=datetime.now, verbose_name='Fecha')
    number = models.IntegerField(blank=False, null=False, verbose_name='Numero')
    id_company = models.ForeignKey(Company, on_delete=models.CASCADE)
    tax = models.DecimalField(max_digits=9, decimal_places=3, blank=False, null=False, verbose_name='Alicuota')
    receipt = models.CharField(max_length=10, blank=False, null=False, verbose_name='Comprobante')
    amount = models.DecimalField(max_digits=9, decimal_places=5, blank=False, null=False, verbose_name='Monto')
    total= models.DecimalField(default=0.00, max_digits=9, decimal_places=2, verbose_name='Importe')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    

