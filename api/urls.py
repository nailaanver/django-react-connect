from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('users/',views.get_user,name='users')
]