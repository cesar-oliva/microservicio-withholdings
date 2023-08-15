from django.db import models

# Create your models here.
class Company(models.Model):
    class Meta:
        app_label = 'adm'
        verbose_name = 'company'
        verbose_name_plural = 'companies'
        ordering = ['cuit']

    def __str__(self):
        return self.name
    
    cuit = models.CharField(primary_key=True, unique=True, editable=True, max_length=11)
    name = models.CharField(max_length=90,blank=False, null=False, verbose_name='Name Company')
    address = models.CharField(max_length=90,blank=False, null=False, verbose_name='Address')
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    state = models.BooleanField(default=True)