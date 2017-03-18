from rest_framework import serializers 
from django.contrib.auth.models import User, Group
from cityster.models import (Tag, CitySter, FriendRequest, 
Feed, StatusUpdate, Message, Comment)

class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User 
        fields = ('first_name','last_name','username')

class TagSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Tag
        fields = ('tag','url') 

class CitySterSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = CitySter
        fields = ('user','url','bio','friends')

class FriendRequestSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = FriendRequest
        fields = ('sender','receiver','accepted','message')

class FeedSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Feed  
        fields = ('owner','status_updates')

class StatusUpdateSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = StatusUpdate
        fields = ('feed','body','public')

class MessageSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Message 
        fields = ('title','body','sender','receiver')

class CommentSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Comment 
        fields = ('title','url','body','comenter','content_object','point')



