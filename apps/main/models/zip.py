from django.db import models
from main.models.town import Town

# Create your models here.
class Zip(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'Zip'
        verbose_name_plural = 'Zipes'
        ordering = ['description']

    def __str__(self):
        return self.description

    town = models.ForeignKey(Town, on_delete=models.CASCADE, blank=True, null=True)
    zip = models.CharField(max_length=8, blank=False, null=False)
    
