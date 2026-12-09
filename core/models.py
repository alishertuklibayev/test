import datetime

from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=55, unique=True)
    slug = models.SlugField(max_length=55, unique=True, null=True, blank=True, editable=False)
    is_menu = models.BooleanField(default=True, verbose_name="Menuda ko'rinishi")

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name) or "kategoriya"
            slug = base_slug
            number = 2
            while Category.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                suffix = f"-{number}"
                slug = f"{base_slug[:55-len(suffix)]}{suffix}"
                number += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_menu(self):
        return "✔ Menuda ko'rinadi" if self.is_menu else "❌ Menuda ko'rinmaydi"

    def get_absolute_url(self):
        return reverse("category_detail", args=[self.slug])

    def __str__(self):
        return self.name

    class Meta:
        ordering = ("name",)
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"


class New(models.Model):
    title = models.CharField(max_length=255)
    short_desc = models.TextField()
    description = models.TextField()
    image = models.ImageField(upload_to="news/", null=True, blank=True)
    tags = models.CharField(max_length=255, blank=True, default="")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="news")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="news_articles",
    )
    is_published = models.BooleanField(default=True, verbose_name="Chop etilgan")
    source_name = models.CharField(max_length=100, blank=True, default="", verbose_name="Manba nomi")
    source_url = models.URLField(blank=True, default="", verbose_name="Asl maqola havolasi")
    view = models.PositiveIntegerField(default=0, editable=False)
    created = models.DateTimeField(auto_now_add=True)

    def increase_view(self):
        self.view += 1
        self.save(update_fields=["view"])

    def get_desc(self):
        return self.description.splitlines()

    def get_short_desc(self):
        return self.short_desc.splitlines()

    def get_tags(self):
        return [tag.strip() for tag in self.tags.split("#") if tag.strip()]

    def get_created(self):
        minutes = int((datetime.datetime.now() - self.created).total_seconds() // 60)
        if minutes < 2:
            return "Hozirgina"
        if minutes < 60:
            return f"{minutes} min oldin"
        if minutes < 24 * 60:
            return self.created.strftime("%H:%M")
        return self.created.strftime("%H:%M / %d.%m.%Y")

    def get_absolute_url(self):
        return reverse("view", args=[self.pk])

    def save(self, *args, **kwargs):
        cleaned_tags = self.tags.strip()
        if cleaned_tags and not cleaned_tags.startswith("#"):
            cleaned_tags = "#" + " #".join(
                part.strip().lstrip("#") for part in cleaned_tags.split() if part.strip()
            )
        self.tags = cleaned_tags
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ("-created",)
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"


class NewImage(models.Model):
    new = models.ForeignKey(New, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="news/")

    def __str__(self):
        return f"{self.new.title} — qo'shimcha rasm"


class Comment(models.Model):
    new = models.ForeignKey(New, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="user_comments",
    )
    user = models.CharField(max_length=55)
    email = models.EmailField(blank=True)
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    parent = models.ForeignKey(
        "self",
        related_name="replies",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )

    def get_created(self):
        return self.created.strftime("%H:%M / %d.%m.%Y")

    def __str__(self):
        return f"{self.user}: {self.message[:40]}"

    class Meta:
        ordering = ("created",)
        verbose_name = "Izoh"
        verbose_name_plural = "Izohlar"


class Subscribe(models.Model):
    email = models.EmailField()
    is_active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

    class Meta:
        ordering = ("-created",)
        verbose_name = "Obunachi"
        verbose_name_plural = "Obunachilar"


class Contact(models.Model):
    user = models.CharField(max_length=56, verbose_name="Ism")
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, default="")
    subject = models.CharField(max_length=180, blank=True, default="")
    message = models.TextField()
    is_contacted = models.BooleanField(default=False)
    is_trash = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} — {self.subject or 'Aloqa xabari'}"

    class Meta:
        ordering = ("-created",)
        verbose_name = "Murojaat"
        verbose_name_plural = "Murojaatlar"



class TelegramAccount(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="telegram_account",
    )
    chat_id = models.BigIntegerField(unique=True)
    telegram_username = models.CharField(max_length=64, blank=True, default="")
    first_name = models.CharField(max_length=128, blank=True, default="")
    linked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        handle = f"@{self.telegram_username}" if self.telegram_username else str(self.chat_id)
        return f"{self.user.username} — {handle}"

    class Meta:
        verbose_name = "Telegram hisobi"
        verbose_name_plural = "Telegram hisoblari"


class TelegramLinkToken(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="telegram_link_tokens",
    )
    token_hash = models.CharField(max_length=64, unique=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} — Telegram ulash tokeni"

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "Telegram ulash tokeni"
        verbose_name_plural = "Telegram ulash tokenlari"
