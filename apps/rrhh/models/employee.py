from django.db import models
from datetime import date, timedelta
from django.utils import timezone
from rrhh.models.person import Person
from rrhh.models.task import Task
from django.contrib.auth.models import User
from rrhh.models.person import Person

# Create your models here.
class Employee(Person):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'
        ordering = ['dni', 'start_date']

    def get_age(self):
        return self._age

    def set_age(self, value):
        self._age = value
    # fin de la definimos no persistente
        
    def __str__(self):
        return '{}, {}'.format(self.last_name, self.first_name)

    cuil= models.CharField(blank=True, null=True, max_length=11)
    start_date = models.DateField('start date', blank=True, null=True)
    end_date = models.DateField('end date',blank=True, null=True)
    image = models.ImageField(verbose_name="Image", upload_to='rrhh/employee')
    task = models.ForeignKey(Task, on_delete=models.CASCADE, blank=True, null=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, blank=True, null=True)
    age = property(get_age, set_age)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=True)
