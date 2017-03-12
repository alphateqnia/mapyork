from django.conf.urls import url, include 
from jobcasa import views 

urlpatterns = [
    url(r'^$', views.index, name="home"),
]
