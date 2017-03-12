from django.conf.urls import url, include 
from explorer import views 

urlpatterns = [
    url(r'^$', views.index, name="home"),
]
