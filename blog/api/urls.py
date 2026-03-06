from blog.api import views 
from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns 


app_name = "blog_api"

urlpatterns = format_suffix_patterns([
        path('categories/', views.BlogCategoryList.as_view(), name='category_list'),
        path('posts/', views.BlogPostList.as_view(), name='post_list'),
        path('categories/<slug:link>/', views.BlogCategoryDetail.as_view(), name='category_detail'),
        path('posts/<slug:link>/', views.BlogPostDetail.as_view(), name='post_detail'),
        path('', views.blog_api_root, name='blog_api_root'),
    ])
