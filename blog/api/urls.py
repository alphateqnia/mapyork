from django.conf.urls import url
from rest_framework import routers 
from blog.api import views

blog_api_router = routers.DefaultRouter()
blog_api_router.register(r'bloggers', views.BlogViewset)
blog_api_router.register(r'blogs', views.BlogViewset)
blog_api_router.register(r'blogcategories', views.BlogCategoryViewset)
blog_api_router.register(r'blogposts', views.BlogPostViewset)




