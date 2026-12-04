from django.shortcuts import render, get_object_or_404
from core.views.alish import index, category
from core.views.shox import Contact, Search
from core.views.javlon import View, Coment




# def home(request):
#     news_list = News.objects.filter(is_published=True)
#     categories = Category.objects.all()
#     return render(request, 'index.html', {'news_list': news_list, 'categories': categories})
#
#
# def news_detail(request, slug):
#     news = get_object_or_404(News, slug=slug, is_published=True)
#     news.views += 1
#     news.save()
#     return render(request, 'view.html', {'news': news})
#
#
# def category_news(request, slug):
#     category = get_object_or_404(Category, slug=slug)
#     news_list = category.news.filter(is_published=True)
#     return render(request, 'category.html', {
#         'category': category,
#         'news_list': news_list,
#         'categories': Category.objects.all(),
#     })

