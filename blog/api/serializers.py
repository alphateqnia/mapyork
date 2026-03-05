from rest_framework import serializers 
from blog.models import (BlogCategory, BlogPost)


class BlogCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogCategory
        fields = ('name','link','desc')


class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost 
        fields = ('title','link','body','post_dt')

