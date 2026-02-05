from django.contrib.gis import admin
from scout.models import (WiFiSpot, Museum, PublicToilet, CityPark)

# Register your models here.
class WiFiSpotAdmin(admin.GISModelAdmin):
    """
    Class to represent the admin interface for the WiFiSpot objects
    """
    fields = []

class MuseumAdmin(admin.GISModelAdmin):
    """
    Class to represent the admin interface for the Museum objects of the CityScout app
    """
    fields = []

class PublicToiletAdmin(admin.GISModelAdmin):
    """
    PublicToilet objects admin interface class
    """
    fields = []

class CityParkAdmin(admin.GISModelAdmin):
    """
    Admin interface for the CityScout app's CityPark objects
    """
    fields = []


admin.site.register(WiFiSpot, WiFiSpotAdmin)
admin.site.register(Museum, MuseumAdmin)
admin.site.register(PublicToilet, PublicToiletAdmin)
admin.site.register(CityPark, CityParkAdmin)