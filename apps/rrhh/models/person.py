from django.db import models

# Create your models here.
class Person(models.Model):
    class Meta:
        abstract = True
        app_label = 'rrhh'
        verbose_name = 'Person'
        verbose_name_plural = 'Peoples'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return '{}, {}'.format(self.last_name, self.first_name)

    @property
    def full_name(self):
        return '{} {}'.format(self.first_name, self.last_name)

    @property
    def full_last_name(self):
        return '{}, {}'.format(self.last_name, self.full_name)

    SEX = (('M', 'Male'), ('F', 'Female'))

    last_name = models.CharField(max_length=30, blank=False, null=False)
    first_name = models.CharField(max_length=60, blank=False, null=False)
    dni = models.CharField(max_length=8, blank=True, null=True)
    cuil = models.CharField(max_length=13, blank=True, null=True)
    sex = models.CharField(max_length=1, choices=SEX, default='M')
    birthday = models.DateField(blank=True, null=True)