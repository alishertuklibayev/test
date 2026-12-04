from django.shortcuts import render, redirect
from core.models import News, Category




def view(request):
    ctx={}
    return render(request, 'view.html', ctx)
