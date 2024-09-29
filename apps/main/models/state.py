from django.db import models
from main.models.country import Country

# Create your models here.
class State(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'State'
        verbose_name_plural = 'States'
        ordering = ['description']

    def __str__(self):
        return self.description
    
    description = models.CharField(max_length=40, blank=False, null=False)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, blank=True, null=True)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)


