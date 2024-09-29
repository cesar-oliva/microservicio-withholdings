from django.db import models
from main.models.city import City

# Create your models here.
class Town(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'Town'
        verbose_name_plural = 'Towns'
        ordering = ['description','code']

    description = models.CharField(max_length=40, blank=False, null=False)
    city = models.ForeignKey(City, on_delete=models.CASCADE, blank=True, null=True)
    code = models.CharField(max_length=8, blank=False, null=False) 
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
    
    
