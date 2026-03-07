from rest_framework_gis import serializers 
from rest_framework.serializers import SerializerMethodField
from city.models import (Borough, Park, Library)


class BoroughSerializer(serializers.GeoFeatureModelSerializer):
    # center = serializers.GeometrySerializerMethodField()
    class Meta:
        model = Borough
        geo_field = 'geom'
        id_field = 'link'
        fields = ('borocode', 'boroname','link', 'center')
        auto_bbox = True

class ParkSerializer(serializers.GeoFeatureModelSerializer):
    center = serializers.GeometrySerializerMethodField()
    bbox = SerializerMethodField()

    def get_center(self, obj):
        return obj.geom.centroid
    
    def get_bbox(self, obj):
        return obj.geom.extent
    
    class Meta:
        model = Park
        id_field = 'link'
        geo_field = 'geom'
        fields = ('gispropnum', 'link','center','propertyna','forverwild','bbox',)


class LibrarySerializer(serializers.GeoFeatureModelSerializer):
    class Meta:
        model = Library
        id_field = 'link'
        geo_field = 'geom'
        fields = ('name','link','streetname','housenum','city','zip','borocode','url',)