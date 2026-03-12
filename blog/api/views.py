from rest_framework import generics
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.decorators import api_view
from django_filters.rest_framework import DjangoFilterBackend
from blog.models import (BlogCategory, BlogPost)
from blog.api.serializers import (
    BlogCategorySerializer,BlogPostSerializer
)


@api_view(['GET'])
def blog_api_root(request, format=None):
    """Root of the blog API"""
    return Response({
        'categories': reverse('blog_api:category_list', request=request, format=format),
        'posts':reverse('blog_api:post_list', request=request, format=format)
    })

class BlogCategoryList(generics.ListCreateAPIView):
    queryset = BlogCategory.objects.all()
    serializer_class = BlogCategorySerializer
    lookup_field = 'link'

class BlogCategoryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogCategory.objects.all()
    serializer_class = BlogCategorySerializer
    lookup_field = 'link'

class BlogPostList(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    lookup_field = 'link'
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category__name','category__link']

class BlogPostDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    lookup_field = 'link'
