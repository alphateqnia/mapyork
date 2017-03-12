from __future__ import unicode_literals

from django.db import models
from django.utils.text import slugify 

# Create your models here.
class Tag(models.Model):
    tag = models.CharField(max_length=50)
    url = models.SlugField(max_length=70, blank=True)

    def __unicode__(self):
        return self.tag 

    def save(self, *args, **kwargs):
        if not self.url: self.url = slugify(self.tag)
        super(Tag,self).save(*args, **kwargs)


