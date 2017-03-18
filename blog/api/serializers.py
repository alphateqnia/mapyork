from blog.models import (Blogger, Blog, BlogCategory, BlogPost)
from rest_framework import serializers


class BloggerSerializer(serializers.HyperlinkedModelSerializer):
    """
    BloggerSerializer is the API Serializer for the blog.Blogger model.
    """
    class Meta:
        model = Blogger 
        fields = ('user','bio','url')

class BlogSerializer(serializers.HyperlinkedModelSerializer):
    """
    BlogSerializer is the API Serializer class for the blog.Blog model
    """
    class Meta:
        model = Blog
        fields = ('name','owner','active','url','desc')

class BlogCategorySerializer(serializers.HyperlinkedModelSerializer):
    """
    BlogCategorySerializer is the serialized representation class for the blog.BlogCategory model
    """
    class Meta:
        model = BlogCategory 
        fields = ('blog','title','url','desc')

class BlogPostSerializer(serializers.HyperlinkedModelSerializer):
    """
    BlogPostSerializer is the API's serialized representation of the blog.BlogPost model.
    """
    class Meta:
        model = BlogPost 
        fields = ('category','title','url','body','tags')