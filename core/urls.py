from django.contrib.auth.views import LogoutView
from django.urls import path

from core.auth_views import (
    link_telegram,
    login_view,
    profile,
    signup,
    verify_telegram_otp,
)
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("login/", login_view, name="login"),
    path("otp/", verify_telegram_otp, name="verify_otp"),
    path("telegram/link/", link_telegram, name="link_telegram"),
    path("signup/", signup, name="signup"),
    path("logout/", LogoutView.as_view(next_page="home"), name="logout"),
    path("profile/", profile, name="profile"),
    path("api/market-data/", views.market_data, name="market_data"),
    path("api/currency-rates/", views.currency_rates, name="currency_rates"),
    path("category/", views.category, name="category"),
    path("category/<slug:slug>/", views.category, name="category_detail"),
    path("search/", views.search, name="search"),
    path("contact/", views.contact, name="contact"),
    path("subscribe/", views.subscribe, name="subscribe"),
    path("news/<int:pk>/", views.view, name="view"),
]
