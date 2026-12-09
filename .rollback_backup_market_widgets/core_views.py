from django.shortcuts import render

from core.market import market_data
from core.view.alish import index, category
from core.view.javlon import view
from core.view.shox import search, contact, subscribe

__all__ = ["index", "category", "search", "contact", "subscribe", "view", "market_data"]
