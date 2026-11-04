from django.http import HttpResponse
from django.shortcuts import render

from rest_framework import generics
from .models import Location, Item
from .serializers import LocationSerializer, ItemSerializer
from rest_framework.exceptions import ValidationError


# def hello_world(request):
#     return HttpResponse("Hello, world! I am using Python and Django!")

class LocationList(generics.ListCreateAPIView):
    serializer_class = LocationSerializer
    queryset = Location.objects.all() 

class LocationDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = LocationSerializer
    queryset = Location.objects.all()     

class ItemList(generics.ListCreateAPIView):
    serializer_class = ItemSerializer

    def get_queryset(self):
            queryset = Item.objects.all()
            location = self.request.query_params.get('location')

            if location is not None:
                if not location.isdigit():
                     raise ValidationError({'location': "Must be an integer id."})
                queryset = queryset.filter(itemLocation=location)

            return queryset

class ItemDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ItemSerializer
    queryset = Item.objects.all() 