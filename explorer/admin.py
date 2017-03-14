from django.contrib.gis import admin 
from explorer.models import (Explorer, VisitList, VisitablePlace, Place)

# Register your models here.
class ExplorerAdmin(admin.ModelAdmin):
    fields = []

class VisitListAdmin(admin.OSMGeoAdmin):
    fields = [] 

class VisitablePlaceAdmin(admin.OSMGeoAdmin):
    fields = []


class PlaceAdmin(admin.OSMGeoAdmin):
    fields = []

admin.site.register(Explorer, ExplorerAdmin)
admin.site.register(VisitList, VisitListAdmin)
admin.site.register(VisitablePlace, VisitablePlaceAdmin)
admin.site.register(Place, PlaceAdmin)