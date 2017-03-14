from __future__ import unicode_literals

from django.contrib.gis.db import models
from django.utils import timezone
from django.utils.text import slugify 
from django.contrib.auth.models import User
from geocity.models import Borough

# Create your models here.
class JobSeeker(models.Model):
    user = models.OneToOneField(User, related_name="jobseeker")
    url = models.SlugField(max_length=120, blank=True)
    bio = models.TextField(max_length=400, verbose_name="Looking For",
    help_text="Briefly state what you are looking for in a job: Type, place, etc.")
    join_date = models.DateTimeField(auto_now_add=True)
    home_borough = models.ForeignKey(Borough, 
    related_name="jobseeking_residents")

    def __unicode__(self):
        return self.user.username 

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.user.username)
        super(JobSeeker, self).save(*args, **kwargs)

class JobPosting(models.Model):
    slug = models.SlugField(max_length=120, blank=True)
    objects = models.GeoManager()
    job_point = models.MultiPointField(default=None, blank=True)
    centroid = models.PointField(default=None, blank=True)

class JobCart(models.Model):
    owner = models.ForeignKey(JobSeeker, related_name="jobcarts")
    name = models.CharField(max_length=100, 
    help_text="Give an identifying name for your own use.")
    desc = models.TextField(max_length=250, verbose_name="Description",
    help_text="Give a brief description of this JobCart to help you remember its purpose.")
    url = models.SlugField(max_length=120, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)
    jobs = models.ManyToManyField(JobPosting, related_name="jobcarts")

    def __unicode__(self):
        return "%s : %s" % (self.name, self.owner.user.username)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        super(JobCart, self).save(*args, **kwargs)

    