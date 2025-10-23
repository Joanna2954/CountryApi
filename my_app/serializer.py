from rest_framework import serializers
from my_app.models import *


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = '__all__'


class PlacesSerializer(serializers.ModelSerializer): 
    class Meta:
        model = Place
        fields = ['state']


