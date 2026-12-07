from django.shortcuts import render, redirect
from django.db.models import Q
from core.models import News


def search(request):
    query = request.GET.get('q', '').strip()
    news = News.objects.none()
    if query:
        news = News.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query),
            is_published=True,
        )
    ctx = {
        'news': news,
        'query': query,
    }
    return render(request, 'search.html', ctx)


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # Bu yerda saqlash yoki emailga yuborish mumkin
        return redirect('contact')
    ctx = {}
    return render(request, 'contact.html', ctx)