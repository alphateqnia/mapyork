from django.db import models
from django.utils import timezone 
from django.utils.text import slugify 

# Create your models here.
class BlogCategory(models.Model):
    """ A category of a blog."""
    name = models.CharField(max_length=150)
    desc = models.TextField(max_length=500)
    link = models.SlugField(max_length=165, blank=True)
    created_dt = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Blog Category"
        verbose_name_plural = "Blog Categories"

    def __str__(self):
        return self.name 
    
    def save(self, *args, **kwargs):
        if not self.link:
            self.link = slugify(self.name)
        super(BlogCategory, self).save(*args, **kwargs)


class BlogPost(models.Model):
    """A Blog post in a BlogCategory."""
    title = models.CharField(max_length=150)
    category = models.ForeignKey(
        BlogCategory,
        related_name='posts',
        on_delete=models.CASCADE)
    link = models.SlugField(max_length=170, blank=True)
    body = models.TextField(max_length=3000)
    post_dt = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Blog Post"
        verbose_name_plural = "Blog Posts"
    

    def __str__(self):
        return "%s: %s" % (self.title, self.category.name)
    
    def save(self, *args, **kwargs):
        if not self.link:
            self.link = slugify(self.title)
        super(BlogPost, self).save(*args, **kwargs)

