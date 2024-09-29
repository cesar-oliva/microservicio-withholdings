from datetime import timezone
from django.db import models

# Create your models here.
class ZipCode(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'ZipCode'
        verbose_name_plural = 'ZipCodes'
        ordering = ['code']

    def __str__(self):
        return self.code

    code = models.CharField(primary_key=True,editable=True, max_length=8)    
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
