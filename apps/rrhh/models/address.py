from django.db import models
from rrhh.models.employee import Employee

# Create your models here.
class Address(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'Address'
        verbose_name_plural = 'Addresses'
        ordering = ['id']

    def __str__(self):
        return self.address

    employee = models.OneToOneField(Employee, on_delete=models.CASCADE, default=1)
    Address = models.CharField(max_length=90, blank=False, null=False)
    town = models.CharField(max_length=40, blank=False, null=False)
    state = models.CharField(max_length=30, blank=False, null=False)
    country = models.CharField(max_length=30, blank=False, null=False)
