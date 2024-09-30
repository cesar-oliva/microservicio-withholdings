from django.contrib import admin
from main.models import country,state,town,city,zipCode
from import_export.admin import ImportExportModelAdmin

# Register your models here.

@admin.register(country.Country)
class CountryAdmin(ImportExportModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('-description',) # ordenamiento
    search_fields = ('description',) # busqueda


@admin.register(state.State)
class StateAdmin(ImportExportModelAdmin):
    list_display = ('id','description') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda


@admin.register(city.City)
class CityAdmin(ImportExportModelAdmin):
    list_display = ('id','description','state_id') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description',) # busqueda

@admin.register(town.Town)
class TownAdmin(ImportExportModelAdmin): 
    list_display = ('id','description','code') # campos que se muestran
    ordering = ('description',) # ordenamiento
    search_fields = ('description','code') # busqueda

@admin.register(zipCode.ZipCode)
class ZipCodeAdmin(ImportExportModelAdmin): 
    list_display = ('code',) # campos que se muestran
    ordering = ('code',) # ordenamiento
    search_fields = ('code',) # busqueda

