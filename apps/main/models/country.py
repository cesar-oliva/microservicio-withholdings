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

