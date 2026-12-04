from django.urls import path
from .views import index, category, search, contact, view

urlpatterns = [
    path('', index, name='home'),
    path('category/', category, name='category'),
    path('search/', search, name='search'),
    path('contact/', contact, name='contact'),
    path('view/', view, name='view'),
]