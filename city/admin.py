from django.contrib.gis import admin
from city.models import (
    Borough, Park, Library
)
# Register your models here.
admin.site.register(Borough, admin.GISModelAdmin)
admin.site.register(Park, admin.GISModelAdmin)
admin.site.register(Library, admin.GISModelAdmin)
