from django.contrib import admin
from django.urls import path, include
from . import views
urlpatterns = [
    path('signup',views.signup, name='signup'),
    path('profile/',views.profile_view, name='profile'),
    path('edit_profile',views.edit_profile, name='edit_profile'),
]
