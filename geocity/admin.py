from django.contrib.gis import admin
from geocity.models import (GeoSter, Borough, Address)
# Register your models here.

class GeoSterAdmin(admin.ModelAdmin):
    fields = []

class BoroughAdmin(admin.OSMGeoAdmin):
    fields = []

class AddressAdmin(admin.OSMGeoAdmin):
    fields = []

admin.site.register(GeoSter, GeoSterAdmin)
admin.site.register(Borough, BoroughAdmin)
admin.site.register(Address, AddressAdmin)
