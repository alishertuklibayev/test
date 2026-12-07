from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from core.models import Category, News


def index(request):
    """Bosh sahifaga chop etilgan yangiliklar va kategoriyalarni yuboradi."""
    news_list = (
        News.objects
        .filter(is_published=True)
        .select_related("category", "author")
        .order_by("-created_at")
    )

    featured_news = news_list.first()

    context = {
        "categories": Category.objects.order_by("name"),
        "featured_news": featured_news,
        "latest_news": news_list[:10],
        "other_news": (
            news_list.exclude(pk=featured_news.pk)[:8]
            if featured_news else News.objects.none()
        ),
        "popular_news": news_list.order_by("-views", "-created_at")[:5],
        "news_count": news_list.count(),
    }

    return render(request, "index.html", context)


def category(request):
    """Tanlangan kategoriya bo'yicha chop etilgan yangiliklarni chiqaradi."""
    categories = Category.objects.order_by("name")
    category_slug = request.GET.get("slug")

    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
    else:
        # /category/ ochilganda avval Jamiyat, u bo'lmasa birinchi kategoriya olinadi.
        selected_category = (
            Category.objects.filter(slug="jamiyat").first()
            or categories.first()
        )

    if selected_category:
        category_news = (
            News.objects
            .filter(is_published=True, category=selected_category)
            .select_related("category", "author")
            .order_by("-created_at")
        )
    else:
        category_news = News.objects.none()

    paginator = Paginator(category_news, 8)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "categories": categories,
        "category": selected_category,
        "selected_category": selected_category,
        "news": page_obj.object_list,
        "page_obj": page_obj,
        "news_count": paginator.count,
    }

    return render(request, "category.html", context)
