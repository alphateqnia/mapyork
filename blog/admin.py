from django.contrib import admin
from blog.models import (BlogCategory, BlogPost)
# Register your models here.

admin.site.register(BlogCategory, admin.ModelAdmin)
admin.site.register(BlogPost, admin.ModelAdmin)
