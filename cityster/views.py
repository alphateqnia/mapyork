from django.shortcuts import render
from django.http import HttpResponse
from cityster.models import (Tag)
# Create your views here.

def index(request):
    return HttpResponse("Project home page.")

