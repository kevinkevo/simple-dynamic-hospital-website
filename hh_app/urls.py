from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('testimonials/', views.testimonials, name='testimonials'),
    path('useful-links/', views.useful_links, name='useful_links'),
]