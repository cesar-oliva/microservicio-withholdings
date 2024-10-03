from adm.models.company import Company # type: ignore

# Create your models here.
class Business(Company):
    class Meta:
        app_label = 'adm'
        verbose_name = 'business'
        verbose_name_plural = 'business'
        ordering = ['cuit',]

    def __str__(self):
        return '{}, {}'.format(self.cuit, self.description)
    