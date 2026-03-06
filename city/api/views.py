from rest_framework import generics
from rest_framework.response import Response
from rest_framework.reverse import reverse
from rest_framework.decorators import api_view
from city.models import (Borough, Park, Library)
from city.api.serializers import (
    BoroughSerializer, ParkSerializer, LibrarySerializer
)

@api_view(['GET'])
def city_api_root(self, request, format=None):
    """Root of the City API"""
    pass

class BoroughList(generics.ListCreateAPIView):
    queryset = Borough.objects.all()
    serializer_class = BoroughSerializer

class BoroughDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Borough.objects.all()
    serializer_class = BoroughSerializer

class ParkList(generics.ListCreateAPIView):
    pass 

class ParkDetail(generics.RetrieveUpdateDestroyAPIView):
    pass 

class LibraryList(generics.ListCreateAPIView):
    pass 

class LibraryDetail(generics.RetrieveUpdateDestroyAPIView):
    pass 

