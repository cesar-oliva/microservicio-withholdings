from django.db import models # type: ignore

# Create your models here.
class TaxType(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'taxType'
        verbose_name_plural = 'taxesTypes'
        ordering = ['description',]

    def __str__(self):
        cadena = (self.description)
        return cadena
    
    description = models.CharField(max_length=48,blank=False, null=False, verbose_name='Name Tax')