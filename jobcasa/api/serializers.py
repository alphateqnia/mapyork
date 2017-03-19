from rest_framework import serializers 
from jobcasa.models import (JobSeeker, JobPosting, JobCart)

class Serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = JobSeeker
        fields = ('user','url','bio','home_borough')

class Serializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = JobPosting 
        fields = '__all__'

class JobCartSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = JobCart  
        fields = ('owner','name','desc','url','jobs')



