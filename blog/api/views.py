from blog.models import (Blogger, Blog, BlogCategory, BlogPost)
from blog.api.serializers import (BloggerSerializer, BlogSerializer, 
BlogCategorySerializer, BlogPostSerializer)

from rest_framework import viewsets

class BloggerViewset(viewsets.ModelViewSet):
    """
    Blog API endpoint for performing CRUD operations on blog.Blogger instances.
    
    """
    queryset = Blogger.objects.all()
    serializer_class = BloggerSerializer

class BlogViewset(viewsets.ModelViewSet):
    """
    Blog API endpoint for performing CRUD operations on blog.Blog instances
    """
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer

class BlogCategoryViewset(viewsets.ModelViewSet):
    """
    A Blog API endpoint for performing CRUD operations on blog.BlogCategory objects
    """
    queryset = BlogCategory.objects.all()
    serializer_class = BlogCategorySerializer

class BlogPostViewset(viewsets.ModelViewSet):
    """
    A Blog API endpoint for CRUD-ing on blog.BlogPost model instances 
    """
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer




