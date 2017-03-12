from django.contrib import admin
from cityster.models import Tag 
# Register your models here.


class TagAdmin(admin.ModelAdmin):
    fields = []


admin.site.register(Tag, TagAdmin)