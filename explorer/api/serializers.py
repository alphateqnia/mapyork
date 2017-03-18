from rest_framework import serializers 
from explorer.models import (Explorer, VisitList, VisitablePlace,Place)

class ExplorerSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Explorer 
        fields = ('user','url')

class VisitListSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = VisitList
        fields = ('owner','name','desc','url','visitable_places')

class VisitablePlaceSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = VisitablePlace  
        fields = ('title','url','content_object','location_point')

class PlaceSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Place 
        fields = ('name','url','point')



