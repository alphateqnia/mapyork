"""mapyork URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/1.10/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  url(r'^$', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  url(r'^$', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.conf.urls import url, include
    2. Add a URL to urlpatterns:  url(r'^blog/', include('blog.urls'))
"""
from django.conf.urls import url, include 
from django.contrib import admin
from cityster.views import api_home

#Import all the api routers from the various MapYork apps' APIs
from blog.api.urls import blog_api_router


urlpatterns = [
    url(r'^api/', api_home, name="api"),
    url(r'^api/', include(blog_api_router.urls, namespace="blog_api")),
    url(r'^api-auth/$', include('rest_framework.urls', namespace="rest_framework")),
    url(r'^admin/', admin.site.urls),
    url(r'^blog/', include('blog.urls', namespace="blog")),
    url(r'^scout/', include('scout.urls',namespace="scout")),
    url(r'^jobcasa/', include('jobcasa.urls', namespace="jobcasa")),
    url(r'^geo/', include('geocity.urls', namespace="geocity")),
    url(r'', include('cityster.urls', namespace="cityster")),
    url(r'', include('explorer.urls', namespace="explorer")),
]
