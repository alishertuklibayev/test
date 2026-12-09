from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import redirect, render

from core.models import Category, Contact, New, Subscribe


def search(request):
    query = request.GET.get("q", "").strip()
    news = New.objects.filter(is_published=True).select_related("category")
    if query:
        news = news.filter(
            Q(title__icontains=query)
            | Q(short_desc__icontains=query)
            | Q(description__icontains=query)
            | Q(tags__icontains=query)
            | Q(category__name__icontains=query)
        )
    paginator = Paginator(news.order_by("-created"), 10)
    page_obj = paginator.get_page(request.GET.get("page"))
    context = {
        "categories": Category.objects.filter(is_menu=True),
        "query": query,
        "news": page_obj.object_list,
        "page_obj": page_obj,
        "news_count": paginator.count,
    }
    return render(request, "search.html", context)


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()
        if not name or not email or not message:
            messages.error(request, "Ism, email va xabar maydonlarini to'ldiring.")
        else:
            Contact.objects.create(
                user=name[:56],
                email=email,
                subject=subject[:180],
                message=message,
            )
            messages.success(request, "Murojaatingiz qabul qilindi. Rahmat!")
            return redirect("contact")
    return render(request, "contact.html", {"categories": Category.objects.filter(is_menu=True)})


def subscribe(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip().lower()
        if email:
            subscription, created = Subscribe.objects.get_or_create(
                email=email,
                defaults={"is_active": True},
            )
            if not created and not subscription.is_active:
                subscription.is_active = True
                subscription.save(update_fields=["is_active"])
            messages.success(request, "Obunangiz muvaffaqiyatli saqlandi. Rahmat!")
        else:
            messages.error(request, "Email manzilini kiriting.")
    return redirect(request.META.get("HTTP_REFERER") or "home")
