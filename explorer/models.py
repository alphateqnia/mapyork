from __future__ import unicode_literals

from django.contrib.gis.db import models
from django.contrib.auth.models import User 
from django.utils import timezone
from django.utils.text import slugify 
from django.contrib.contenttypes.models import ContentType 
from django.contrib.contenttypes.fields import GenericForeignKey
from geocity.models import Address 


# Create your models here.

class Explorer(models.Model):
    """
    Profile Model for the platform's 'Explorer' app.
    """
    user = models.OneToOneField(User, related_name="explorer", on_delete=models.CASCADE)
    signup_date = models.DateTimeField(auto_now_add=True)
    url = models.SlugField(max_length=120, blank=True)
    
    def __unicode__(self):
        return self.user.get_full_name()

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.user.get_full_name()[:100])
        super(Explorer, self).save(*args, **kwargs)

class VisitList(models.Model):
    """
    A VisitList is a 'Wish List' or list of places an Explorer wants to visit.
    """
    owner = models.ForeignKey(Explorer, related_name="visitlists", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    desc = models.TextField(max_length=200, verbose_name="Description",
    help_text="Add some notes to help you remember what this VisitList is for.")
    url = models.SlugField(max_length=120, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(null=True, editable=False)
    visitable_places = models.ManyToManyField("VisitablePlace", related_name="visitlists")


    def __unicode__(self):
        return "%s by %s" %s (self.name, self.owner.user.username)
    
    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        if self.created_date:
            self.last_updated = timezone.now()
        super(VisitList, self).save(*args, **kwargs)

class VisitablePlace(models.Model):
    """
    A VisitablePlace is a versatile model that encompasses any MapYork geo Feature (model)
    that a User/Explorer wants to visit or add to a VisitList. Uses the django.contrib.contenttype models.
    """
    title = models.CharField(max_length=100)
    url = models.SlugField(max_length=120, blank=True)
    address = models.ForeignKey(Address, related_name="visitlists", null=True, on_delete=models.CASCADE)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type','object_id')
    #place = models.ForeignKey("Place", null=True, related_name="visitlists")
    location_point = models.PointField(null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True, 
    verbose_name="Date Added")

    def __unicode__(self):
        return self.title 

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.title)
        if self.address:
            self.location_point = self.address.point 
        elif self.place:
            self.location_point = self.place.point
        else:
            self.location_point = None 
        super(VisitablePlace, self).save(*args, **kwargs)

class Place(models.Model):
    name = models.CharField(max_length=100, 
    help_text="Name of this place or landmark.")
    url = models.SlugField(max_length=120, blank=True)
    point = models.PointField(null=True, blank=True)

    def __unicode__(self):
        return self.name 

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        super(Place, self).save(*args, **kwargs)

