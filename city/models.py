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

    def __str__(self):
        return self.boroname
    
    def save(self, *args, **kwargs):
        if not self.link:
            self.link = slugify(self.boroname)
        super(Borough, self).save(*args, **kwargs)

class Park(models.Model):
    pass

class WifiSpot(models.Model):
    pass 

class Garden(models.Model):
    pass 

class Library(models.Model):
    pass 
