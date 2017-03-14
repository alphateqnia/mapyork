from __future__ import unicode_literals

from django.db import models
from django.utils.text import slugify 
from django.utils import timezone 
from django.contrib.auth.models import User 

# Create your models here.
class Tag(models.Model):
    tag = models.CharField(max_length=50)
    url = models.SlugField(max_length=70, blank=True)

    def __unicode__(self):
        return self.tag 

    def save(self, *args, **kwargs):
        if not self.url: self.url = slugify(self.tag)
        super(Tag,self).save(*args, **kwargs)


class CitySter(models.Model):
    user = models.OneToOneField(User, related_name="cityster")
    url = models.SlugField(max_length=120, blank=True)
    join_date = models.DateTimeField(auto_now_add=True)
    bio = models.TextField()

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.user.username[:110])
        super(CitySter, self).save(*args, **kwargs)

class FriendRequest(models.Model):
    sender = models.ForeignKey(CitySter, related_name="requests_sent")
    receiver = models.ForeignKey(CitySter, related_name="requests_received")
    date_sent = models.DateTimeField(auto_now_add=True)
    accepted = models.BooleanField(default=False)

class Feed(models.Model):
    owner = models.OneToOneField(CitySter, related_name="feed")
    

class StatusUpdate(models.Model):
    feed = models.ForeignKey(Feed, related_name="status_updates")
    body = models.TextField(max_length=300)
    pub_date = models.DateTimeField(auto_now_add=True)

"""
class Comment(models.Model):
    pass 
"""
class Message(models.Model):
    title = models.CharField(max_length=120)
    body = models.TextField(max_length=400)
    send_date = models.DateTimeField(auto_now_add=True)
    sender = models.ForeignKey(CitySter, related_name="messages_sent")
    receiver = models.ForeignKey(CitySter, related_name="messages_received")

