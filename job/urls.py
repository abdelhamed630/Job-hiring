from django.contrib import admin
from django.urls import path, include
from . import views
from . import api
urlpatterns = [
    path('',views.job_list, name='job_list'),
    path('add/', views.add_job, name='add_job'),
    path('<str:slug>/', views.job_detail, name='job_detail'),
    path('api/jobs/<int:pk>/', api.job_detail, name='api_job_detail'),
    path('api/jobs/', api.job_list, name='api_job_list'),
]
