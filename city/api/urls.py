from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns 
from city.api import views

app_name = "city_api"

urlpatterns = format_suffix_patterns([
    path('boroughs/', views.BoroughList.as_view(), name='borough_list'),
    path('parks/', views.ParkList.as_view(), name='park_list'),
    path('libraries/', views.LibraryList.as_view(), name='library_list'),
    path('boroughs/<slug:link>/',views.BoroughDetail.as_view(), name='borough_detail'),
    path('parks/<slug:link>/', views.ParkDetail.as_view(), name='park_detail'),
    path('libraries/<slug:link>/', views.LibraryDetail.as_view(), name='library_detail'),
    path('', views.city_api_root, name='city_api_root'),
])