from django.db import models
from datetime import date, timedelta
from django.db.models import Q
from rrhh.models.employee import Employee

# Create your models here.
class Vacation(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'Vacation'
        verbose_name_plural = 'Vacation'
        ordering = ['employee', 'period']

    def __str__(self):
        return '{} ({})'.format(self.employee, self.period)

    @property
    def requested_day(self):
        return (self.end_day - self.start_day).days + 1

    @property
    def business_day(self):
        dias = 0
        for n in range(self.requested_day):
            if (self.start_day + timedelta(n)).weekday() < 5:
                days += 1
        return days
    
    employee = models.ForeignKey(Employee,
                                 on_delete=models.CASCADE, null=False,
                                 limit_choices_to = {'status': True})
    period = models.SmallIntegerField(default=0)
    vacations_days = models.SmallIntegerField(default=0)
    enjoyed_days = models.SmallIntegerField(default=0)
    pending_days = models.SmallIntegerField(default=0)
    date_creation = models.DateTimeField(auto_now=True) # se registra una sola vez
    date_updated = models.DateTimeField(auto_now_add=True) #va cambiando a medida que se actualiza
    status = models.BooleanField(default=True)



"""
    @property
    def vacations(self):
        x = date(self.get_anio(), 12, 31)
        total_day = 00
        business_day = 0
        approved_day = 0
        pending_day = 0

        if (self.employee.end_date != None):
            worked = int((x - self.employee.end_date).days / 365)
            if worked >= 1 and worked < 5:
                total_day = 14
            elif worked >= 5 and worked < 10:
                total_day = 21
            elif worked >= 10 and worked < 20:
                total_day = 28
            elif worked >= 20:
                total_day = 35
            else:
                if self.employee.end_date.month < 7:
                    total_day = 14
                else:
                    total_day = int((x - self.employee.end_date).days / 30)
            business_day  = int((total_day / 7) * 5)

        filtro = Q(employee = self.employee.dni) & Q(end_date__year = self.get_anio()) & Q(status = True)
        requested = Vacation.objects.filter(filtro)
        for vac in requested:
            if vac.estado == 'A':
                approved_day  += vac.business_day 
            elif vac.estado == 'P':
                pending_day += vac.business_day 

        response = {'total': total_day,
               'business': business_day, 
               'approved': approved_day,
               'pending': pending_day ,
               'lack': business_day - (approved_day+ pending_day)}
        return response  
        """
    