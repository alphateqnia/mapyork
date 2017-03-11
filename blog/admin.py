from django.contrib import admin

# Register your models here.
from blog.models import (Blogger, Blog, BlogCategory, BlogPost, Tag)

class BloggerAdmin(admin.ModelAdmin):
    fields = []

class BlogAdmin(admin.ModelAdmin):
    fields = []

class BlogCategoryAdmin(admin.ModelAdmin):
    fields = []

class BlogPostAdmin(admin.ModelAdmin):
    fields = []

class TagAdmin(admin.ModelAdmin):
    fields = []


admin.site.register(Blogger, BloggerAdmin)
admin.site.register(Blog, BlogAdmin)
admin.site.register(BlogCategory, BlogCategoryAdmin)
admin.site.register(BlogPost, BlogPostAdmin)
admin.site.register(Tag, TagAdmin)

