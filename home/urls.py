# from home.views import hello_world

from django.views.generic import RedirectView
from django.urls import path, include
from .views import LocationList, LocationDetail, ItemList, ItemDetail

urlpatterns = [
    # path('', hello_world),

    path('location/', LocationList.as_view()),
    path('location/<int:pk>/', LocationDetail.as_view()),
    path('item/', ItemList.as_view()),
    path('item/<int:pk>/', ItemDetail.as_view()),
]