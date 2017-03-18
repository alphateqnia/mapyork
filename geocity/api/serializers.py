from rest_framework import serializers 
from geocity.models import (GeoSter, Borough, Address)

class Serializer(serializers.HyperlinkeModelSerializer):
    class Meta:
        model = GeoSter
        fields = ('user','home_borough','url')

class BoroughSerializer(serializers.HyperlinkeModelSerializer):
    class Meta:
        model =  Borough
        fields = ('name','url','geom','centroid')

class AddressSerializer(serializers.HyperlinkeModelSerializer):
    class Meta:
        model = Address 
        fields = ('residents','full_address','url','points','centroid')

