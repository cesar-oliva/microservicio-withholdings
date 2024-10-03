from django.db import models # type: ignore
from datetime import datetime

# Create your models here.
class IdentificationType(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'identificationType'
        verbose_name_plural = 'identificationTypes'
        ordering = ['description',]

    def __str__(self):
        cadena = (self.code)
        return cadena

    code = models.CharField(max_length=3,blank=True, null=False, verbose_name='Code')
    description = models.CharField(max_length=250, blank=False, null=False)
    valid_from = models.DateTimeField(default=datetime.now, verbose_name='Valid_from') # se registra una sola vez
    valid_to = models.DateTimeField(default=datetime.now, verbose_name='Valid_to') #va cambiando a medida que se actualiza