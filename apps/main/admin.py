from django.contrib import admin
from main.models import country,state,town

# Register your models here.

admin.site.register(country.Country)
admin.site.register(state.State)
admin.site.register(town.Town)