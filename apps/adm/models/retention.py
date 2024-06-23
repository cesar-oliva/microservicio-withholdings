from django.db import models
from datetime import datetime
from adm.models.company import Company

# Create your models here.
class Retention(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'retention'
        verbose_name_plural = 'retentions'
        ordering = ['-number',]

    def __str__(self):
        cadena = str(self.number)           
        return cadena

    number = models.IntegerField(blank=False, null=False, verbose_name='Number')
    date = models.DateField(default=datetime.now, verbose_name='Date')
    document_type = models.IntegerField(blank=False, default=80)
    cuit = models.ForeignKey(Company,  db_column='cuit', on_delete=models.CASCADE)
    receipt_type = models.IntegerField(blank=False, default=99)
    letter = models.CharField(max_length=1, blank=True, null=True, default='A')
    place_of_issue = models.IntegerField(blank=False, default=0, verbose_name='Place Of Issue')
    number_receipt = models.IntegerField(blank=False, default=0, null=False, verbose_name='Number Receipt')
    amount = models.DecimalField(default=0.00, max_digits=15, decimal_places=2, blank=False, null=False, verbose_name='Amount')
    base_calculation = models.DecimalField(default=0.00, max_digits=15, decimal_places=2, blank=False, null=False, verbose_name='Base Calculation')
    tax = models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False, verbose_name='Tax')
    total_tax= models.DecimalField(default=0.00, max_digits=15, decimal_places=2, verbose_name='Total Tax')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=True)
    
    def get_year(self):
        return self.date.year
    
    def get_month(self):
        return self.date.month