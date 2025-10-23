from django.urls import path
from my_app.views import CountryAPIView, CustomerSingle, PlacesAPIView, PlacesSingle 

urlpatterns = [
    
    path('countryapi/', CountryAPIView.as_view()),
    path('countryapi/<int:cus_id>/', CustomerSingle.as_view()),
    path('placesapi/', PlacesAPIView.as_view()),
    path('placesapi/<int:place_id>/', PlacesSingle.as_view()),
]