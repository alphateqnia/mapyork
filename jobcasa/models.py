from __future__ import unicode_literals

from django.contrib.gis.db import models
from django.utils import timezone
from django.utils.text import slugify 
from django.contrib.auth.models import User
from geocity.models import Borough

# Create your models here.
class JobSeeker(models.Model):
    """
    Profile model representing a User who is looking for jobs
    """
    user = models.OneToOneField(User, related_name="jobseeker", on_delete=models.CASCADE)
    url = models.SlugField(max_length=120, blank=True)
    bio = models.TextField(max_length=400, verbose_name="Looking For",
    help_text="Briefly state what you are looking for in a job: Type, place, etc.")
    join_date = models.DateTimeField(auto_now_add=True)
    home_borough = models.ForeignKey(
        Borough,
        related_name="jobseeking_residents",
        on_delete=models.CASCADE
    )

    def __unicode__(self):
        return self.user.username 

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.user.username)
        super(JobSeeker, self).save(*args, **kwargs)

class JobPosting(models.Model):
    """
    Model representing a job posting on the official NYC website
    as made available through its Open Data portal
    """
    url = models.SlugField(max_length=120, blank=True)
    job_id = models.PositiveIntegerField()
    agency = models.CharField(max_length=120, null=True)
    posting_type = models.CharField(max_length=50)
    business_title = models.CharField(max_length=150)
    civil_service_title = models.CharField(max_length=150)
    num_of_positions = models.PositiveIntegerField(default=1)
    title_code_no = models.CharField(max_length=15)
    level = models.CharField(max_length=15)
    salary_range_from = models.FloatField()
    salary_range_to = models.FloatField()
    salary_frequency = models.CharField(max_length=30)
    work_location = models.CharField(max_length=100, 
    default=None, blank=True, verbose_name="Work Location")
    division_work_unit = models.CharField(max_length=200, 
    verbose_name="Division/Work Unit")
    job_description = models.TextField(verbose_name="Job Description")
    minimum_qual_requirements = models.TextField(verbose_name="Minimum Qualification Requirements")
    preferred_skills = models.TextField(verbose_name="Preferred Skills")
    additional_information = models.TextField(null=True)
    to_apply = models.CharField(max_length=200, verbose_name="To Apply")
    hours_shift = models.CharField(max_length=200)
    work_location_1 = models.CharField(max_length=200, null=True)
    recruitment_contact = models.TextField()
    residency_requirement = models.TextField()
    posting_date = models.DateTimeField(null=True, blank=True)
    post_until = models.DateTimeField(null=True, blank=True)
    posting_updated = models.DateTimeField(null=True, blank=True)
    process_date = models.DateTimeField(null=True, blank=True)
    job_point = models.MultiPointField(default=None, blank=True)
    centroid = models.PointField(default=None, blank=True)
    objects = models.Manager()

    def __unicode__(self):
        return self.business_title

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = (self.job_id + " "+ self.business_title)
        super(JobPosting, self).save(*args,**kwargs)

class JobCart(models.Model):
    """
    A Job Cart is an ' item holder' (akin to a shopping cart)
    where a JobSeeker can add jobs that he is interested in.
    """
    owner = models.ForeignKey(JobSeeker, related_name="jobcarts", on_delete=models.CASCADE)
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

