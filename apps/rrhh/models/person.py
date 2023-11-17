from django.db import models

# Create your models here.
class Person(models.Model):
    class Meta:
        abstract = True
        app_label = 'rrhh'
        verbose_name = 'Person'
        verbose_name_plural = 'Peoples'
        ordering = ['dni',]

    def __str__(self):
        return '{}, {}'.format(self.last_name, self.first_name)
    
    SEX = (('M', 'Male'), ('F', 'Female'))

    dni = models.CharField(primary_key=True, editable=True, max_length=8)
    last_name = models.CharField(max_length=30, blank=False, null=False)
    first_name = models.CharField(max_length=60, blank=False, null=False)
    cuil = models.CharField(max_length=13, blank=True, null=True)
    sex = models.CharField(max_length=1, choices=SEX, default='M')
    birthday = models.DateField(blank=True, null=True)