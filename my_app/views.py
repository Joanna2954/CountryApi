from django.shortcuts import render
from my_app.serializer import CountrySerializer, PlacesSerializer 
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from my_app.models import Country, Place  

@api_view(['GET'])
def country_view(request):  
    countries = Country.objects.all()
    serializer = CountrySerializer(countries, many=True)
    return Response({"success": "True", "country_data": serializer.data})

@api_view(['POST'])
def customer_post(request):
    serializer = CountrySerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"msg": "saved", "data": serializer.data})
    return Response(serializer.errors)

class CountryAPIView(APIView):
    def get(self, request):
        countries = Country.objects.all()
        serializer = CountrySerializer(countries, many=True)
        return Response({"country_data": serializer.data})
    
    def post(self, request):
        serializer = CountrySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "saved", "data": serializer.data})
        return Response(serializer.errors)

class CustomerSingle(APIView): 
    def get(self, request, cus_id):
        try:
            country = Country.objects.get(id=cus_id)
            serializer = CountrySerializer(country)
            return Response(serializer.data)
        except Country.DoesNotExist:
            return Response({"error": "Country not found"}, )
    
    def put(self, request, cus_id):
        try:
            country = Country.objects.get(id=cus_id)
            serializer = CountrySerializer(data=request.data, instance=country)
            if serializer.is_valid():
                serializer.save()
                return Response({"msg": "updated", "data": serializer.data})
            return Response(serializer.errors)
        except Country.DoesNotExist:
            return Response({"error": "Country not found"}, )
    
    def delete(self, request, cus_id):
        try:
            country = Country.objects.get(id=cus_id)
            country.delete()
            return Response({"msg": "deleted"})
        except Country.DoesNotExist:
            return Response({"error": "Country not found"}, )

class PlacesAPIView(APIView):
    def get(self, request):
        places = Place.objects.all()
        serializer = PlacesSerializer(places, many=True)
        return Response({"places_data": serializer.data})
    
    def post(self, request):
        serializer = PlacesSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "saved", "data": serializer.data})
        return Response(serializer.errors)

class PlacesSingle(APIView):
    def get(self, request, place_id):
        try:
            place = Place.objects.get(id=place_id)
            serializer = PlacesSerializer(place)
            return Response(serializer.data)
        except Place.DoesNotExist:
            return Response({"error": "Place not found"}, )
    
    def put(self, request, place_id):
        try:
            place = Place.objects.get(id=place_id)
            serializer = PlacesSerializer(data=request.data, instance=place)
            if serializer.is_valid():
                serializer.save()
                return Response({"msg": "updated", "data": serializer.data})
            return Response(serializer.errors)
        except Place.DoesNotExist:
            return Response({"error": "Place not found"}, )
    
    def delete(self, request, place_id):
        try:
            place = Place.objects.get(id=place_id)
            place.delete()
            return Response({"msg": "deleted"})
        except Place.DoesNotExist:
            return Response({"error": "Place not found"})
