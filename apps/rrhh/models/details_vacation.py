from django.db import models
from rrhh.models.vacation import Vacation

# Create your models here.
class Details_Vacation(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'Details_Vacation'
        verbose_name_plural = 'Details_Vacations'
        ordering = ['period','start_day']
    
    def __str__(self):
        return '{} - {}'.format(self.start_day.strftime("%d/%m/%y"), self.end_day.strftime("%d/%m/%y"))

    STATE = [('A', 'Approved'), ('P', 'Pending'), ('C', 'Cancelled')]

    vacation = models.ForeignKey(Vacation,  null=True, on_delete=models.CASCADE, limit_choices_to = {'status': True})
    start_day = models.DateField('Fecha Inicio', blank=True, null=False)
    end_day = models.DateField('Fecha Fin',blank=True, null=False)
    application_date = models.DateField('Fecha Solicitud', blank=True, null=True)
    period = models.SmallIntegerField('Año', blank=True, null=True)
    observation = models.TextField('Observación', blank=True, null=True)
    state = models.CharField(max_length=1, choices=STATE, default='P', blank=True, null=False)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=True)
