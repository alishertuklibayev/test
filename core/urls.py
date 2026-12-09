from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("api/market-data/", views.market_data, name="market_data"),
    path("api/currency-rates/", views.currency_rates, name="currency_rates"),
    path("category/", views.category, name="category"),
    path("category/<slug:slug>/", views.category, name="category_detail"),
    path("search/", views.search, name="search"),
    path("contact/", views.contact, name="contact"),
    path("subscribe/", views.subscribe, name="subscribe"),
    path("news/<int:pk>/", views.view, name="view"),
]
