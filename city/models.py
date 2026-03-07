from django.contrib.gis.db import models
from django.utils import timezone 
from django.utils.text import slugify 

# Create your models here.
class Borough(models.Model):
    """The Boundary of a single NYC Borough"""
    borocode = models.FloatField()
    boroname = models.CharField(max_length=254)
    link = models.SlugField(max_length=280, blank=True)
    shape_area = models.FloatField()
    shape_leng = models.FloatField()
    geom = models.MultiPolygonField(srid=4326)
    center = models.PointField(blank=True)

    def __str__(self):
        return self.boroname
    
    def save(self, *args, **kwargs):
        if not self.link:
            self.link = slugify(self.boroname)
        if not self.center:
            self.center = self.geom.centroid
        super(Borough, self).save(*args, **kwargs)

class Park(models.Model):
    gispropnum = models.CharField(max_length=254)
    link = models.SlugField(max_length=280, blank=True)
    propertyna = models.CharField(max_length=254)
    acres = models.FloatField()
    forverwild = models.CharField(max_length=254)
    geom = models.MultiPolygonField(srid=4326)

    def __str__(self):
        return self.gispropnum
    
    def save(self, *args, **kwargs):
        if not self.link:
            self.link = slugify(self.gispropnum)
        super(Park, self).save(*args, **kwargs)


class Library(models.Model):
    name = models.CharField(max_length=254)
    link = models.SlugField(max_length=275, blank=True)
    streetname = models.CharField(max_length=254)
    housenum = models.CharField(max_length=254, null=True)
    city = models.CharField(max_length=254)
    zip = models.CharField(max_length=254)
    url = models.CharField(max_length=254)
    bin = models.FloatField()
    bbl = models.CharField(max_length=254)
    x = models.FloatField()
    y = models.FloatField()
    system = models.CharField(max_length=254)
    borocode = models.FloatField()
    geom = models.MultiPointField(srid=4326)

    class Meta:
        verbose_name_plural = "Libraries"

    def __str__(self):
        return self.name 
    
    def save(self, *args, **kwargs):
        if not self.link: self.link =slugify(self.name)
        super(Library, self).save(*args, **kwargs)


