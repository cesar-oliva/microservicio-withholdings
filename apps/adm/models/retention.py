from django.db import models

# Create your models here.
class Retention(models.Model):
    class Meta:
        app_label = 'Retention'
        verbose_name = 'retention'
        verbose_name_plural = 'retentions'
        ordering = 'number'

    def __str__(self):
        return self.total

    number = models.IntegerField(blank=False, null=False)
    company = models.CharField(max_length=90, blank=False, null=False)
    date = models.DateField('date', blank=True, null=True)
    amount = models.DecimalField(max_digits=2, decimal_places=5, blank=False, null=False)
    total= models.CharField(max_digits=2, decimal_places=5, blank=False, null=False)

