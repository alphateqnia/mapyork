from django.contrib import admin
from cityster.models import (Tag, CitySter, FriendRequest, Feed, 
StatusUpdate,Message)
# Register your models here.


class TagAdmin(admin.ModelAdmin):
    fields = []

class CitySterAdmin(admin.ModelAdmin):
    fields = []

class FriendRequestAdmin(admin.ModelAdmin):
    fields = []

class FeedAdmin(admin.ModelAdmin):
    fields = []

class StatusUpdateAdmin(admin.ModelAdmin):
    fields = []

class MessageAdmin(admin.ModelAdmin):
    fields = []

admin.site.register(Tag, TagAdmin)
admin.site.register(CitySter, CitySterAdmin)
admin.site.register(FriendRequest, FriendRequestAdmin)
admin.site.register(Feed, FeedAdmin)
admin.site.register(StatusUpdate, StatusUpdateAdmin)
admin.site.register(Message, MessageAdmin)