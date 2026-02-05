from django.contrib.gis import admin
from geocity.models import (GeoSter, Borough, Address)
# Register your models here.

class GeoSterAdmin(admin.ModelAdmin):
    fields = []

class BoroughAdmin(admin.GISModelAdmin):
    fields = []

class AddressAdmin(admin.GISModelAdmin):
    fields = []

admin.site.register(GeoSter, GeoSterAdmin)
admin.site.register(Borough, BoroughAdmin)
admin.site.register(Address, AddressAdmin)
