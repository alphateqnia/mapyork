from __future__ import unicode_literals

from django.contrib.gis.db import models
from django.utils import timezone 
from django.utils.text import slugify 
from django.contrib.auth.models import User 
#from explorer.models import Explorer 
from geocity.models import Borough
from geocity.utils import geocode, build_point 
from django.contrib.gis.geos import Point

# Create your models here.
class WiFiSpot(models.Model):
    """
    Model representing an individual WiFi spot in NYC.
    """
    object_id = models.PositiveIntegerField()
    borough = models.ForeignKey(Borough,related_name="wifi_spots", null=True, on_delete=models.CASCADE)
    type = models.CharField(max_length=50, null=True)
    provider = models.CharField(max_length=100, null=True)
    name = models.CharField(max_length=150)
    url = models.SlugField(max_length=170, blank=True)
    location = models.CharField(max_length=150)
    latitude = models.FloatField()
    longitude = models.FloatField()
    x = models.CharField(max_length=50)
    y = models.CharField(max_length=50)
    location_t = models.CharField(max_length=50)
    remarks = models.TextField()
    #Use self.city to get matching value for self.borough using Model.__name__
    city = models.CharField(max_length=25)
    ssid = models.CharField(max_length=100)
    sourceid = models.PositiveIntegerField(null=True)
    location_lat_long = models.CharField(max_length=50, null=True)
    point = models.PointField(null=True)
    objects = models.Manager()

    def __unicode__(self):
        return "%s at %s" % (self.ssid, self.location)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        if not self.point:
            self.point = build_point(self.longitude, self.latitude)
        super(WiFiSpot, self).save(*args, **kwargs)

class Museum(models.Model):
    """
    An individual NYC Museum 
    """
    city = models.CharField(max_length=254)
    name = models.CharField(max_length=254)
    url = models.SlugField(max_length=270, blank=True)
    address2 = models.CharField(max_length=254, null=True)
    tel = models.CharField(max_length=254)
    zip = models.FloatField()
    adress1 = models.CharField(max_length=254)
    m_url = models.URLField(max_length=254, null=True)
    geom = models.MultiPointField(srid=4326)
    objects = models.Manager()

    def __unicode__(self):
        return "%s in %s" % (self.name, self.city) 

class PublicToilet(models.Model):
    """
    A model representation of a Public Toilet in NYC
    """
    name = models.CharField(max_length=150, null=True)
    url = models.SlugField(max_length=170, blank=True)
    location = models.CharField(max_length=200, null=True)
    open_year_round = models.NullBooleanField()
    handicap_accessible = models.NullBooleanField()
    borough_text = models.CharField(max_length=15, null=True)
    borough = models.ForeignKey(
        'geocity.Borough',
         null=True, 
         related_name="public_toilets",
         on_delete=models.CASCADE
    )
    comments = models.TextField()
    point = models.PointField(null=True)
    objects = models.Manager()

    def __unicode__(self):
        return "Toilet: %s in %s" % (self.name, self.borough.name)
    
    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        if not self.point:
            if self.location:
                try:
                    self.point = geocode(self.location)
                except (Exception, e):
                    print(e) 
                    self.point = None 
        super(PublicToilet, self).save(*args, **kwargs)

from scout.utils import assign_borough

class CityPark(models.Model):
    """
    An NYC Park property
    """
    location = models.CharField(max_length=254)
    communityb = models.CharField(max_length=254)
    nys_senate = models.CharField(max_length=254)
    signname = models.CharField(max_length=254)
    zipcode = models.CharField(max_length=254)
    us_congres = models.CharField(max_length=254)
    gispropnum = models.CharField(max_length=254)
    borough_str = models.CharField(max_length=254)
    borough = models.ForeignKey(Borough, related_name="parks", null=True, on_delete=models.CASCADE)
    waterfront = models.CharField(max_length=254)
    nys_assemb = models.CharField(max_length=254)
    councildis = models.CharField(max_length=254)
    acres = models.FloatField()
    typecatego = models.CharField(max_length=254)
    address = models.CharField(max_length=254)
    url = models.SlugField(max_length=270, blank=True)
    geom = models.MultiPolygonField(srid=4326)
    centroid = models.PointField(null=True)
    objects = models.Manager()

    def __unicode__(self):
        return "%s: %s" % (self.signname, self.typecatego)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.signname)
        if self.geom:
            self.centroid = self.geom.centroid
        if not self.borough:
            assign_borough(self)
        super(CityPark, self).save(*args, **kwargs)

