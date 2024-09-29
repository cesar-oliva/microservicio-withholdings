from rest_framework import serializers
from adm.models.retention import Retention
from adm.models.company import Company
from main.models.town import Town

class RetentionSerializer(serializers.ModelSerializer):
    company = serializers.CharField(source = 'company.name')

    class Meta:
        model = Retention
        fields = '__all__'

class CompanySerializer(serializers.ModelSerializer):
  town_name = serializers.CharField(source = 'town.name')
  class Meta:
    model = Company
    fields = '__all__'

class TownSerializer(serializers.ModelSerializer):
  class Meta:
    model = Town
    fields = '__all__'

