from rest_framework import serializers 
from scout.models import (WiFiSpot, Museum, PublicToilet, CityPark)

class WiFiSpotSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = WiFiSpot
        fields = '__all__'

class MuseumSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Museum
        fields = '__all__'

class PublicToiletSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = PublicToilet
        fields = '__all__'

class CityParkSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = CityPark
        fields = '__all__'









