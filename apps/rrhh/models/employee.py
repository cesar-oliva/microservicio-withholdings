from django.db import models
from datetime import date, timedelta
from django.utils import timezone
from rrhh.models.person import Person
from rrhh.models.task import Task
from django.contrib.auth.models import User

# Create your models here.
class Employee(Person):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'
        ordering = ['id']

    # definimos una propiedad que no será persistente
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._age = date.today().year

    def get_age(self):
        return self._age

    def set_age(self, value):
        self._age = value
    # fin de la definimos no persistente
        
    def __str__(self):
        return '{}, {}'.format(self.last_name, self.first_name)

    #def get_absolute_url(self, *args, **kwargs):
        # return reverse('rrhh:empl_detail', kwargs={'pk': self.pk})
        #return reverse_lazy('rrhh:empl_detail', args=(self.pk,))

    #def get_update_url(self):
        # def changelist_view(self, request, extra_context=None):
        #     if self.model.objects.all().count() == 1:
        #         obj = self.model.objects.all()[0]
        #         return HttpResponseRedirect(
        #             reverse("admin:%s_%s_change" % (self.model._meta.app_label, self.model._meta.model_name),
        #                     args=(self.pk,)))
        #     return super(ItemAdmin, self).changelist_view(request=request, extra_context=extra_context)
        #return "/admin/rrhh/empleado/%s/change/" % self.pk

    # def get_success_url(self):
    #     # return reverse('rrhh:empl_detail', args=(self.object.id,))
    #     return reverse('rrhh:empl_show')
    #
    # def get_update_url(self):
    #     return reverse('rrhh:empl_edit', args=(self.pk,))
    #
    # def get_delete_url(self):
    #     return reverse('rrhh:empl_delete', args=(self.pk,))
    @property
    def vacaciones(self):
        # Tu derecho se encuentra regulado en el art. 150 de la LCT y establece que: el trabajador gozará de un período
        # mínimo y continuado de descanso anual remunerado por los siguientes plazos:
        #
        # a) De catorce (14) días corridos cuando la antigüedad en el empleo no exceda de cinco (5) años.
        # b) De veintiún (21) días corridos cuando siendo la antigüedad mayor de cinco (5) años no exceda de diez (10).
        # c) De veintiocho (28) días corridos cuando la antigüedad siendo mayor de diez (10) años no exceda de veinte (20).
        # d) De treinta y cinco (35) días corridos cuando la antigüedad exceda de veinte (20) años.
        #
        # Para determinar la extensión de las vacaciones atendiendo a la antigüedad en el empleo, se computará como tal
        # aquélla que tendría el trabajador al 31 de diciembre del año al que correspondan las mismas. Si tu antigüedad
        # es menor a un año, para tener derecho a gozar de los días de vacaciones (mencionados en el punto a), deberías
        # haber prestado servicios durante la mitad, como mínimo, de los días hábiles comprendidos en el año calendario
        # o aniversario respectivo. Si no llegas a esta cantidad de días trabajados te corresponde 1 día de vacaciones
        # por cada 20 días de trabajo efectivo.
        # x = date(date.today().year, 12, 31)
        x = date(self.get_age(), 12, 31)


        total = 0
        habiles = 0
        aprobadas = 0
        pendientes = 0

        if (self.fec_ing != None):
            trabajado = int((x - self.fec_ing).days / 365)
            if trabajado >= 1 and trabajado < 5:
                total = 14
            elif trabajado >= 5 and trabajado < 10:
                total = 21
            elif trabajado >= 10 and trabajado < 20:
                total = 28
            elif trabajado >= 20:
                total = 35
            else:
                if self.fec_ing.month < 7:
                    total = 14
                else:
                    total = int((x - self.fec_ing).days / 30)

            habiles = int((total / 7) * 5)

    file = models.CharField(max_length=4, blank=False, null=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, blank=True, null=True)
    start_date = models.DateField('start date', blank=True, null=True)
    end_date = models.DateField('end date',blank=True, null=True)
    image = models.FileField(upload_to='rrhh/employee/', blank=True, null=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, blank=True, null=True)
    age = property(get_age, set_age)
