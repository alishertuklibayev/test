from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from core.models import Category, New


def index(request):
    news = (
        New.objects.filter(is_published=True)
        .select_related("category", "author")
        .prefetch_related("comments")
    )
    categories = Category.objects.filter(is_menu=True)
    latest_news = news.order_by("-created")[:12]
    popular_news = news.order_by("-view", "-created")[:6]
    context = {
        "categories": categories,
        "featured_news": latest_news[0] if latest_news else None,
        "latest_news": latest_news,
        "popular_news": popular_news,
        "latest_feed": latest_news[:8],
        "news_count": news.count(),
        "sections": [
            {"category": category, "news": news.filter(category=category)[:4]}
            for category in categories
        ],
    }
    return render(request, "index.html", context)


def category(request, slug=None):
    categories = Category.objects.filter(is_menu=True)
    category_slug = slug or request.GET.get("slug")
    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
    else:
        selected_category = categories.first()

    news = New.objects.filter(is_published=True).select_related("category", "author")
    if selected_category:
        news = news.filter(category=selected_category)

    paginator = Paginator(news.order_by("-created"), 9)
    page_obj = paginator.get_page(request.GET.get("page"))
    context = {
        "categories": categories,
        "category": selected_category,
        "selected_category": selected_category,
        "news": page_obj.object_list,
        "page_obj": page_obj,
        "news_count": paginator.count,
        "popular_news": New.objects.filter(is_published=True).order_by("-view", "-created")[:5],
    }
    return render(request, "category.html", context)
