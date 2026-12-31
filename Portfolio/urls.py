from django.contrib import admin
from django.urls import path
from Portfolio import views

urlpatterns = [
    path('', views.index, name='index'),
    path('thanks/', views.thanks, name='thanks'),
]