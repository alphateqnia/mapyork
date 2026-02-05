from __future__ import unicode_literals

from django.contrib.gis.db import models
from django.utils.text import slugify 
from django.utils import timezone 
from django.conf import settings 
from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType 
from django.contrib.contenttypes.fields import GenericForeignKey
from mapyork.fields import (ThumbnailImageFieldFile, ThumbnailImageField )


# Create your models here.
class Tag(models.Model):
    """
    A Tag that could be used with or more models instances/objects on the MapYork platform's apps
    """
    tag = models.CharField(max_length=50)
    url = models.SlugField(max_length=70, blank=True)

    def __unicode__(self):
        return self.tag 

    def save(self, *args, **kwargs):
        if not self.url: self.url = slugify(self.tag)
        super(Tag,self).save(*args, **kwargs)

class CitySter(models.Model):
    """
    A CitySter is a Profile model representing a User of the MapYork Cityster social network.
    """
    user = models.OneToOneField(
        User, 
        related_name="cityster",
        on_delete=models.CASCADE
        )
    url = models.SlugField(max_length=120, blank=True)
    join_date = models.DateTimeField(auto_now_add=True)
    bio = models.TextField()
    friends = models.ManyToManyField('self', related_name="friends")

    def __unicode__(self):
        return self.user.get_full_name()

    def get_absolute_url(self):
        return "/%s" % (self.url)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.user.username[:110])
        super(CitySter, self).save(*args, **kwargs)

class FriendRequest(models.Model):
    """
    A FriendRequest is a request sent by one CitySter to another to connect on the social network.
    """
    sender = models.ForeignKey(CitySter, related_name="requests_sent", on_delete=models.CASCADE)
    receiver = models.ForeignKey(CitySter, related_name="requests_received", on_delete=models.CASCADE)
    message = models.TextField(max_length=200)
    date_sent = models.DateTimeField(auto_now_add=True)
    accepted = models.BooleanField(default=False)
    requests_to_date = models.PositiveIntegerField(default=0, editable=False)

    def save(self, *args, **kwargs):
        self.requests_to_date += 1
        super(FriendRequest, self).save(*args, **kwargs)

    def __unicode__(self):
        return "Friend Request from %s" % (self.sender.user.get_full_name())

class Feed(models.Model):
    """
    A Feed is a container for a CitySter's 'status updates'.
    """
    owner = models.OneToOneField(CitySter, related_name="feed", on_delete=models.CASCADE)

class StatusUpdate(models.Model):
    """
    A StatusUpdate is a single instance of a posting by a CitySter on his/her social network Feed
    """
    feed = models.ForeignKey(Feed, related_name="status_updates", on_delete=models.CASCADE)
    body = models.TextField(max_length=300)
    pub_date = models.DateTimeField(auto_now_add=True)
    public = models.BooleanField(default=False)

    def __unicode__(self):
        return "Status Update by %s on %s" % (self.feed.owner.user.username, self.pub_date)

class Message(models.Model):
    """
    A Message is piece of text one CitySter sends to another, which is only visible to the reciever.
    """
    title = models.CharField(max_length=120)
    body = models.TextField(max_length=400)
    send_date = models.DateTimeField(auto_now_add=True)
    sender = models.ForeignKey(CitySter, related_name="messages_sent", on_delete=models.CASCADE)
    receiver = models.ForeignKey(CitySter, related_name="messages_received", on_delete=models.CASCADE)


class Comment(models.Model):
    """
    A Comment is a piece of feedback posted on any of the platform's model instances
    by a registered User. 
    """
    title = models.CharField(max_length=55, verbose_name="Title")
    url = models.SlugField(max_length=65, null=True)
    body = models.TextField(verbose_name="Your Comment")
    comment_dt = models.DateTimeField(auto_now_add=True, verbose_name="Date Added")
    commenter = models.ForeignKey(settings.SOCIAL_AUTH_USER_MODEL, editable=False, on_delete=models.CASCADE)
    content_type = models.ForeignKey(ContentType, related_name="comments", on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    point = models.PointField(null=True)
    objects = models.Manager()
    
    def __unicode__(self):
        return u"Comment by %s on %s" % (self.commenter, self.content_object)
        
    def get_absolute_url(self):
        return "/comments/%s/" % (self.url)
