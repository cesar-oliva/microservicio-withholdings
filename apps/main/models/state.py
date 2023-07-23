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

    country = models.ForeignKey(Country, on_delete=models.CASCADE, blank=True, null=True)
    description = models.CharField(max_length=40, blank=False, null=False)


