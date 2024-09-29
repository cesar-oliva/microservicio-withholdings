from django.db import models

# Create your models here.
class Country(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'Country'
        verbose_name_plural = 'Countries'
        ordering = ['description']

    def __str__(self):
        return self.description

    description = models.CharField(max_length=40, blank=False, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=False)
