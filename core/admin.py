from django.contrib import admin, messages
from django.utils.html import format_html

from .models import Category, New, NewImage, Comment, Subscribe, Contact, TelegramAccount


admin.site.site_header = "1news.uz — boshqaruv paneli"
admin.site.site_title = "1news.uz Admin"
admin.site.index_title = "Tahririyat boshqaruvi"

# Maqolaga rasm yuklanmaganda admin ro'yxatida va ko'rish oynasida
# shu bo'limga mos tayyor illyustratsiya ko'rsatiladi.
CATEGORY_COVERS = {
    "dunyo": "world.svg",
    "hodisalar": "incident.svg",
    "iqtisodiyot": "economy.svg",
    "jamiyat": "society.svg",
    "madaniyat": "culture-ikat.svg",
    "siyosat": "politics.svg",
    "sport": "sport-football.svg",
    "texnologiya": "tech.svg",
}


def cover_url(obj):
    if obj and getattr(obj, "image", None):
        try:
            if obj.image:
                return obj.image.url
        except (ValueError, OSError):
            pass
    category = getattr(obj, "category", None) if obj else None
    filename = CATEGORY_COVERS.get(getattr(category, "slug", ""), "bazaar.svg")
    return f"/static/img/news/{filename}"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "menu_status", "news_total")
    list_filter = ("is_menu",)
    search_fields = ("name", "slug")
    readonly_fields = ("slug",)
    ordering = ("name",)

    @admin.display(description="Menyuda", boolean=True, ordering="is_menu")
    def menu_status(self, obj):
        return obj.is_menu

    @admin.display(description="Maqolalar")
    def news_total(self, obj):
        return obj.news.count()


class NewImageInline(admin.TabularInline):
    model = NewImage
    extra = 1
    fields = ("image", "preview")
    readonly_fields = ("preview",)
    verbose_name = "Qo'shimcha rasm"
    verbose_name_plural = "Maqolaga qo'shimcha rasmlar"

    @admin.display(description="Yuklangan rasm")
    def preview(self, obj):
        if obj and obj.image:
            return format_html(
                '<img class="news-admin-inline-preview" src="{}" alt="Qo\'shimcha rasm" />',
                obj.image.url,
            )
        return "Rasm yuklanmagan"


@admin.action(description="Tanlangan yangiliklarni chop etish")
def publish_news(modeladmin, request, queryset):
    updated = queryset.update(is_published=True)
    modeladmin.message_user(
        request, f"{updated} ta yangilik chop etildi.", messages.SUCCESS
    )


@admin.action(description="Tanlangan yangiliklarni yashirish")
def unpublish_news(modeladmin, request, queryset):
    updated = queryset.update(is_published=False)
    modeladmin.message_user(
        request, f"{updated} ta yangilik yashirildi.", messages.WARNING
    )


@admin.register(New)
class NewAdmin(admin.ModelAdmin):
    list_display = (
        "thumbnail",
        "title",
        "category",
        "publication_status",
        "created",
        "view",
    )
    list_display_links = ("thumbnail", "title")
    list_filter = ("is_published", "category", "created")
    search_fields = (
        "title", "short_desc", "description", "tags",
        "source_name", "source_url",
    )
    readonly_fields = ("view", "created", "image_preview")
    list_select_related = ("category", "author")
    list_per_page = 20
    date_hierarchy = "created"
    ordering = ("-created",)
    actions = (publish_news, unpublish_news)
    inlines = (NewImageInline,)
    fieldsets = (
        ("Maqola ma'lumotlari", {
            "fields": ("title", "short_desc", "description", "category", "author", "tags")
        }),
        ("Muqova rasmi", {
            "fields": ("image", "image_preview"),
            "description": "Maqola uchun rasm yuklang. Yuklanmagan bo'lsa, bo'lim illyustratsiyasi ko'rsatiladi.",
        }),
        ("Manba", {"fields": ("source_name", "source_url")}),
        ("Chop etish", {"fields": ("is_published",)}),
        ("Statistika", {"fields": ("view", "created"), "classes": ("collapse",)}),
    )

    @admin.display(description="Muqova")
    def thumbnail(self, obj):
        image_url = cover_url(obj)
        label = "Yuklangan rasm" if obj.image else "Bo'lim illyustratsiyasi"
        return format_html(
            '<div class="news-admin-thumb-wrap">'
            '<img class="news-admin-thumb" src="{}" alt="{}" loading="lazy">'
            '<span class="news-admin-thumb-label">{}</span>'
            '</div>',
            image_url, obj.title, label,
        )

    @admin.display(description="Rasm ko'rinishi")
    def image_preview(self, obj):
        image_url = cover_url(obj)
        label = "Asl yuklangan rasm" if obj and obj.image else "Hozircha asl rasm yuklanmagan — bo'lim illyustratsiyasi"
        return format_html(
            '<div class="news-admin-preview-card">'
            '<img class="news-admin-preview" src="{}" alt="Maqola rasmi">'
            '<span>{}</span></div>',
            image_url, label,
        )

    @admin.display(description="Holati", boolean=True, ordering="is_published")
    def publication_status(self, obj):
        return obj.is_published


@admin.register(NewImage)
class NewImageAdmin(admin.ModelAdmin):
    list_display = ("image_thumb", "new", "image")
    search_fields = ("new__title",)

    @admin.display(description="Rasm")
    def image_thumb(self, obj):
        if not obj.image:
            return "Rasm yo'q"
        return format_html(
            '<img class="news-admin-thumb" src="{}" alt="Qo\'shimcha rasm" />',
            obj.image.url,
        )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("user", "author", "new", "message_preview", "created", "reply_status")
    list_filter = ("created",)
    search_fields = ("user", "author__username", "email", "message", "new__title")
    readonly_fields = ("created",)
    list_select_related = ("new", "author")
    list_per_page = 30
    date_hierarchy = "created"

    @admin.display(description="Izoh")
    def message_preview(self, obj):
        return obj.message[:75] + ("…" if len(obj.message) > 75 else "")

    @admin.display(description="Javob", boolean=True)
    def reply_status(self, obj):
        return obj.parent_id is not None


@admin.register(Subscribe)
class SubscribeAdmin(admin.ModelAdmin):
    list_display = ("email", "is_active", "created")
    list_filter = ("is_active", "created")
    search_fields = ("email",)
    list_editable = ("is_active",)
    readonly_fields = ("created",)
    date_hierarchy = "created"


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("user", "email", "subject", "is_contacted", "is_trash", "created")
    list_filter = ("is_contacted", "is_trash", "created")
    search_fields = ("user", "email", "subject", "message")
    list_editable = ("is_contacted", "is_trash")
    readonly_fields = ("created",)
    date_hierarchy = "created"
    actions = ("mark_contacted",)

    @admin.action(description="Tanlangan murojaatlarni ko'rib chiqildi deb belgilash")
    def mark_contacted(self, request, queryset):
        updated = queryset.update(is_contacted=True)
        self.message_user(
            request, f"{updated} ta murojaat ko'rib chiqildi deb belgilandi.",
            messages.SUCCESS,
        )



@admin.register(TelegramAccount)
class TelegramAccountAdmin(admin.ModelAdmin):
    list_display = ("user", "telegram_username", "chat_id", "linked_at")
    search_fields = ("user__username", "telegram_username", "chat_id")
    readonly_fields = ("user", "telegram_username", "chat_id", "first_name", "linked_at")
    fields = readonly_fields
