from rest_framework import generics
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.decorators import api_view
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework_gis.filters import InBBoxFilter
from city.models import (Borough, Park, Library)
from city.api.serializers import (
    BoroughSerializer, ParkSerializer, LibrarySerializer
)

@api_view(['GET'])
def mapyork_api_root(request,format=None):
    """The API root of the MapYork Platform."""
    return Response({
        'blog': reverse('blog_api:blog_api_root', request=request, format=format),
        'city': reverse('city_api:city_api_root', request=request, format=format)
    })

@api_view(['GET'])
def city_api_root(request, format=None):
    """Root of the City API"""
    return Response({
        'boroughs': reverse('city_api:borough_list', request=request, format=format),
        'parks': reverse('city_api:park_list', request=request, format=format),
        'libraries': reverse('city_api:library_list', request=request, format=format),
    })

class BoroughList(generics.ListCreateAPIView):
    queryset = Borough.objects.all()
    serializer_class = BoroughSerializer
    lookup_field = 'link'

class BoroughDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Borough.objects.all()
    serializer_class = BoroughSerializer
    lookup_field = 'link'

class ParkList(generics.ListCreateAPIView):
    queryset = Park.objects.all()
    serializer_class = ParkSerializer
    lookup_field = 'link'
    bbox_filter_field = 'geom'
    filter_backends = (InBBoxFilter,)
    bbox_filter_include_overlapping = True

class ParkDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Park.objects.all()
    serializer_class = ParkSerializer
    lookup_field = 'link'

class LibraryList(generics.ListCreateAPIView):
    queryset = Library.objects.all()
    serializer_class = LibrarySerializer
    lookup_field = 'link'
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['borocode','zip','city']
    bbox_filter_field = 'geom'
    filter_backends = (InBBoxFilter,)
    bbox_filter_include_overlapping = True

class LibraryDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Library.objects.all()
    serializer_class = LibrarySerializer
    lookup_field = 'link'

