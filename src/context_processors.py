from core.models import Category, New


def global_site_data(request):
    """Har bir ommaviy sahifa uchun menyu, ticker va footer yangiliklari."""
    if request.path.startswith("/admin/"):
        return {}

    latest = (
        New.objects.filter(is_published=True)
        .select_related("category")
        .order_by("-created")
    )
    return {
        "categories": Category.objects.filter(is_menu=True).order_by("name"),
        "footer_categories": Category.objects.filter(is_menu=True).order_by("name"),
        "breaking_news": latest[:5],
        "global_latest_news": latest[:8],
    }
