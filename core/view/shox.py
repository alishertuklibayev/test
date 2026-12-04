from django.shortcuts import render, redirect
from core.models import News, Category





def search(request):
    ctx={}
    return render(request, 'search.html', ctx)


def contact(request):
    ctx={}
    return render(request, 'contact.html', ctx)
