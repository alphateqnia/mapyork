from django.conf.urls import include, url 
from cityster import views 

urlpatterns = [
    url(r'^$', views.index, name="home"),
    #url(r'^api/', views.project_api, name="api"),
]