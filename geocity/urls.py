from django.conf.urls import url, include 
from geocity import views 

urlpatterns = [
    url(r'^$', views.index, name="home"),
]