from django.urls import path
from .api_views import ClientListAPI, DealListAPI

urlpatterns = [
    path('clients/', ClientListAPI.as_view()),
    path('deals/', DealListAPI.as_view()),
]

