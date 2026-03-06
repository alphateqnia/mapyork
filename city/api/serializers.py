from rest_framework_gis import serializers 
from city.models import (Borough, Park, Library)


class BoroughSerializer(serializers.GeoFeatureModelSerializer):
    # center = serializers.GeometrySerializerMethodField()
    class Meta:
        model = Borough
        geo_field = 'geom'
        id_field = 'link'
        fields = ('borocode', 'boroname','link', 'center')

class ParkSerializer(serializers.GeoFeatureModelSerializer):
    center = serializers.GeometrySerializerMethodField()

    def get_center(self, obj):
        return obj.geom.centroid.geojson
    
    class Meta:
        model = Park
        id_field = 'link'
        geo_field = 'geom'
        fields = ('gispropnum', 'link','center','propertyna','forverwild')


class LibrarySerializer(serializers.GeoFeatureModelSerializer):
    class Meta:
        model = Library
        id_field = 'link'
        geo_field = 'geom'
        fields = ('name','link','streetname','housenum','city','zip','borocode','url',)