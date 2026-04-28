from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('destinations/', views.destinations),
    path('itinerary/', views.itinerary),
    path('hotels/', views.hotels),
    path('reviews/', views.reviews),
]
