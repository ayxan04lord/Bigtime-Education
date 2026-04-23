from django.core.management.base import BaseCommand
from apps.study_aze.models import News
from django.core.files.base import ContentFile
import requests
import os


class Command(BaseCommand):
    help = "Update news images for the newly added articles"

    def handle(self, *args, **options):
        # QS 2026 xəbərini tap və şəkil əlavə et
        try:
            qs_news = News.objects.get(
                title_az__icontains="QS 2026", news_type="azerbaijan_education"
            )

            # Mövcud şəkillərdən birini istifadə edək
            # QS reytinqi üçün news_1.jpg istifadə edəcəyik
            if not qs_news.image:
                qs_news.image = "news/news_1.jpg"
                qs_news.save()
                self.stdout.write(f"Updated QS news image: {qs_news.title_az}")

        except News.DoesNotExist:
            self.stdout.write("QS news not found")

        # UNEC İnkluziv Təhsil xəbərini tap və şəkil əlavə et
        try:
            unec_news = News.objects.get(
                title_az__icontains="İnkluziv Təhsil", news_type="azerbaijan_education"
            )

            # İnkluziv təhsil üçün news_2.jpg istifadə edəcəyik
            if not unec_news.image:
                unec_news.image = "news/news_2.jpg"
                unec_news.save()
                self.stdout.write(f"Updated UNEC news image: {unec_news.title_az}")

        except News.DoesNotExist:
            self.stdout.write("UNEC news not found")

        # Bütün xəbərləri siyahıya al
        all_news = News.objects.filter(news_type="azerbaijan_education").order_by(
            "-created_at"
        )
        self.stdout.write(
            f"\nAll Azerbaijan education news ({all_news.count()} total):"
        )
        for i, news in enumerate(all_news, 1):
            image_status = "✓ Has image" if news.image else "✗ No image"
            self.stdout.write(f"{i}. {news.title_az} - {image_status}")
