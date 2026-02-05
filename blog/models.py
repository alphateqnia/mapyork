from __future__ import unicode_literals

from django.db import models
from django.contrib.auth.models import User 
from django.utils.text import slugify 
from django.utils import timezone 
from cityster.models import Tag 

# Create your models here.
class Blogger(models.Model):
    """
    A Blogger is a profile model for a User who operates a blog
    """
    user = models.OneToOneField(User, related_name="blogger", on_delete=models.CASCADE)
    join_date = models.DateTimeField(auto_now_add=True)
    bio = models.TextField(max_length=450, verbose_name="About Me")
    url = models.SlugField(max_length=120, blank=True)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.user.get_full_name()[:110])
        super(Blogger, self).save(*args, **kwargs)

    def __unicode__(self):
        return "%s %s" % (self.user.username, self.url)


class Blog(models.Model):
    """
    A Blog is a single blog instance operated by a Blogger 
    """
    name = models.CharField(max_length=100, help_text="Name you wanto give your blog.")
    owner = models.ForeignKey(Blogger, related_name="blogs", on_delete=models.CASCADE)
    active = models.BooleanField(default=True)
    url = models.SlugField(max_length=120, blank=True)
    desc = models.TextField(verbose_name="Description")
    date_created = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.name)
        super(Blog, self).save(*args, **kwargs)

    def __unicode__(self):
        return "'%s' : %s" % (self.name, self.owner.user.username)


class BlogCategory(models.Model):
    """
    A BlogCategory is a content 'section' of a Blog 
    """
    blog = models.ForeignKey(Blog, related_name="categories", on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    url = models.SlugField(max_length=120, blank=True)
    created_date = models.DateTimeField(auto_now=True)
    desc = models.TextField(max_length=300, verbose_name="Description")

    class Meta:
        verbose_name_plural = "Blog Categories"

    def __unicode__(self):
        return "%s in %s" % (self.title, self.blog)

    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.title)
        super(BlogCategory, self).save(*args, **kwargs)


class BlogPost(models.Model):
    """
    A BlogPost is a single content posting on a Blog
    """
    category = models.ForeignKey(BlogCategory, related_name="blog_posts", on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    url = models.SlugField(max_length=120, blank=True)
    body = models.TextField(help_text="Enter the text of your blog post here.")
    tags = models.ManyToManyField(Tag, related_name="blog_posts")
    posted_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(default=None, blank=True)

    class Meta:
        verbose_name_plural = "Blog Posts"

    def __unicode__(self):
        return self.title 
    
    def save(self, *args, **kwargs):
        if not self.url:
            self.url = slugify(self.title)
        if self.posted_date:
            self.updated_date = timezone.now()
        super(BlogPost, self).save(*args, **kwargs)
