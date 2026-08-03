from django.urls import path
from django_cityloc_pkg_zamnweskr.citylocations import views

urlpatterns = [
    path('loc-nyc', views.loc_nyc, name='loc-nyc'),
]