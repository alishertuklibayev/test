from django.shortcuts import render, redirect
from core.models import News, Category



def index(request):
    ctx={}
    return render(request, 'index.html', ctx)



def category(request):
    ctx={}
    return render(request, 'category.html', ctx)
