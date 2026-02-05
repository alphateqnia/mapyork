from __future__ import unicode_literals

from django.contrib.gis.db import models
from django.utils.text import slugify 
from django.utils import timezone 
from django.contrib.auth.models import User 

from geocity.utils import geocode, reverse_geocode 
# Create your models here.

class GeoSter(models.Model):
    user = models.OneToOneField(User, related_name="geoster", on_delete=models.CASCADE)
    home_borough = models.ForeignKey("Borough", related_name="residents", on_delete=models.CASCADE)
    join_date = models.DateTimeField(auto_now_add=True)
    url = models.SlugField(max_length=100, blank=True)

    def __unicode__(self):
        return "%s: %s" % (self.user.get_full_name(), self.home_borough.name)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.get_full_name()[:90])
        super(GeoSter, self).save(*args, **kwargs)

class Borough(models.Model):
    name = models.CharField(max_length=100)
    url = models.SlugField(max_length=120, blank=True)
    geom = models.MultiPolygonField(default=None, blank=True)
    centroid = models.PointField(null=True, blank=True)
    objects = models.Manager()

    def __unicode__(self):
        return self.name 

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)[:120]
        if not self.centroid:
            if self.geom:
                self.centroid = self.geom.centroid
        super(Borough, self).save(*args, **kwargs)

class Address(models.Model):
    residents = models.ManyToManyField(GeoSter, related_name="addresses")
    full_address = models.CharField(max_length=130, verbose_name="Full Address",
    help_text="Enter full address including borough and zip code, if known.")
    points = models.MultiPointField(null=True, blank=True)
    centroid = models.PointField(null=True)
    url = models.SlugField(max_length=150, blank=True)
    objects = models.Manager()

    def __unicode__(self):
        return self.full_address 

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.full_address)[:150]
        if not self.point:
            self.point = geocode(self.full_address)
        if not self.centroid:
            try:
                self.centroid = self.points.centroid
            except (Exception, e):
                self.centroid = None
        super(Address, self).save(*args, **kwargs)


