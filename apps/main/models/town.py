from django.db import models
from main.models.state import State

# Create your models here.
class Town(models.Model):
    class Meta:
        app_label = 'main'
        verbose_name = 'Town'
        verbose_name_plural = 'Towns'
        ordering = ['description']

    def __str__(self):
        return self.description

    state = models.ForeignKey(State, on_delete=models.CASCADE, blank=True, null=True)
    description = models.CharField(max_length=40, blank=False, null=False)
    zip = models.CharField(max_length=12, blank=False, null=False)
    
