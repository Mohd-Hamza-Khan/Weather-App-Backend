from django.urls import path
from . import views

urlpatterns = [
    path("", views.home),
    path("api/weather/", views.weather_search),
    path("api/weather/<int:pk>/", views.weather_detail),
]
