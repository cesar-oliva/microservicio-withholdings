from django.db import models
from adm.models.company import Company

# Create your models here.
class Report(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'report'
        verbose_name_plural = 'reports'
        ordering = ['id']

    def __str__(self):
        cadena = str(self.id_company)
        return cadena

    id_company = models.ForeignKey(Company, db_column='cuit', on_delete=models.CASCADE)
    start_date = models.DateField('start', blank=True, null=True)
    end_date = models.DateField('end', blank=True, null=True)
    condition =  models.CharField(default='CL', max_length=2, blank=False, null=False)
    tax = models.DecimalField(default=0.00, max_digits=6, decimal_places=3, blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    state = models.BooleanField(default=True)
