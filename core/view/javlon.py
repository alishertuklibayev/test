from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render

from core.models import Comment, New


def view(request, pk):
    one_new = get_object_or_404(
        New.objects.select_related("category", "author"),
        pk=pk,
        is_published=True,
    )
    New.objects.filter(pk=one_new.pk).update(view=F("view") + 1)
    one_new.refresh_from_db(fields=["view"])

    if request.method == "POST":
        if not request.user.is_authenticated:
            messages.info(request, "Izoh yozish uchun avval ro'yxatdan o'ting yoki tizimga kiring.")
            return redirect_to_login(request.get_full_path(), login_url="login")

        message = request.POST.get("text", "").strip()
        parent_id = request.POST.get("parent_id")

        if not message:
            messages.error(request, "Izoh matnini kiriting.")
        else:
            parent = None
            if parent_id:
                parent = Comment.objects.filter(
                    pk=parent_id, new=one_new, parent__isnull=True
                ).first()
            Comment.objects.create(
                new=one_new,
                author=request.user,
                user=request.user.get_username()[:55],
                email="",
                message=message,
                parent=parent,
            )
            messages.success(request, "Izohingiz yuborildi.")
            return redirect(one_new.get_absolute_url())

    comments = (
        Comment.objects.filter(new=one_new, parent__isnull=True)
        .select_related("author")
        .prefetch_related("replies")
        .order_by("-created")
    )
    related_news = (
        New.objects.filter(is_published=True, category=one_new.category)
        .exclude(pk=one_new.pk)
        .order_by("-created")[:3]
    )
    context = {
        "categories": one_new.category.__class__.objects.filter(is_menu=True),
        "one_new": one_new,
        "comments": comments,
        "related_news": related_news,
        "popular_news": New.objects.filter(is_published=True).order_by("-view", "-created")[:5],
    }
    return render(request, "view.html", context)
