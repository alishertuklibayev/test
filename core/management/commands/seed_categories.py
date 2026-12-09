from django.core.management.base import BaseCommand

from core.models import Category


class Command(BaseCommand):
    help = "1news.uz uchun asosiy yangilik bo'limlarini yaratadi."

    def handle(self, *args, **options):
        names = (
            "Iqtisodiyot",
            "Siyosat",
            "Jamiyat",
            "Madaniyat",
            "Sport",
            "Dunyo",
            "Texnologiya",
            "Hodisalar",
        )
        created_count = 0
        for name in names:
            _, created = Category.objects.get_or_create(name=name)
            created_count += int(created)

        self.stdout.write(
            self.style.SUCCESS(
                f"Bo'limlar tayyor. Yangi yaratilgan bo'limlar: {created_count}."
            )
        )
