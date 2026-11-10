from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_page, name='home_page'),
    path('interests/', views.interest_list, name='interest_list'),
    path('interests/new/', views.interest_create, name='interest_create'),
    path('interests/<int:pk>/edit/', views.interest_edit, name='interest_edit'),
    path('interests/<int:pk>/delete/', views.interest_delete, name='interest_delete'),
    path('report/', views.report, name='report')
]