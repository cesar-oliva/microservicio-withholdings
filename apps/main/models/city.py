from django.db import models
from main.models.state import State

# Create your models here.
class City(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'City'
        verbose_name_plural = 'Cities'
        ordering = ['description']

    def __str__(self):
        return self.description
    
    description = models.CharField(max_length=40, blank=False, null=False)
    state = models.ForeignKey(State, on_delete=models.CASCADE, blank=True, null=True)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
