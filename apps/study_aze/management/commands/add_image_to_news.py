from django.core.management.base import BaseCommand
from apps.study_aze.models import News
from django.core.files.base import ContentFile
import requests


class Command(BaseCommand):
    help = "Xəbərə şəkil əlavə edir"

    def download_image(self, url):
        """Download image from URL"""
        try:
            self.stdout.write(f"Şəkil yüklənir: {url}")
            response = requests.get(
                url, timeout=15, headers={"User-Agent": "Mozilla/5.0"}
            )
            self.stdout.write(f"Status code: {response.status_code}")
            if response.status_code == 200:
                return ContentFile(response.content)
        except Exception as e:
            self.stdout.write(self.style.WARNING(f"Şəkil yüklənmədi: {e}"))
        return None

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.SUCCESS("Xəbərə şəkil əlavə edilir..."))

        try:
            news = News.objects.get(id=15)

            if not news.image:
                # Xaricdə təhsil mövzusunda şəkil - daha sadə URL
                image_urls = [
                    "https://picsum.photos/800/600?random=1",
                    "https://source.unsplash.com/800x600/?university,education",
                ]

                for image_url in image_urls:
                    image_content = self.download_image(image_url)
                    if image_content:
                        news.image.save(
                            "xaricde-tehsil-ustunlukler.jpg", image_content, save=True
                        )
                        self.stdout.write(
                            self.style.SUCCESS(
                                f'✓ "{news.title_az}" xəbərinə şəkil əlavə edildi'
                            )
                        )
                        break
                else:
                    self.stdout.write(
                        self.style.ERROR("✗ Heç bir şəkil yüklənə bilmədi")
                    )
            else:
                self.stdout.write(self.style.WARNING("○ Xəbərdə artıq şəkil var"))

        except News.DoesNotExist:
            self.stdout.write(self.style.ERROR("✗ Xəbər tapılmadı"))

        self.stdout.write(self.style.SUCCESS("\n✅ Əməliyyat tamamlandı!"))
