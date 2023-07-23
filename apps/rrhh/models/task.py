from django.db import models

# Create your models here.
class Task(models.Model):
    class Meta:
        app_label = 'rrhh'
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'
        ordering = ['description']

    def __str__(self):
        return self.description

    description = models.CharField(max_length=40, blank=False, null=False)

