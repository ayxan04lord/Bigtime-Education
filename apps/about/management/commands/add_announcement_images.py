from django.core.management.base import BaseCommand
from apps.about.models import Announcement
from django.core.files.base import ContentFile
import requests
from io import BytesIO


class Command(BaseCommand):
    help = "Anonslar üçün şəkillər əlavə edir"

    def handle(self, *args, **kwargs):
        # Anonsları və onların şəkil ID-lərini təyin et (picsum.photos)
        announcements_images = {
            "Tələbəmiz Moskva Dövlət Universitetinə qəbul alıb!": "https://picsum.photos/seed/announcement1/800/600",
            "Yeni Ausbildung proqramları açıldı": "https://picsum.photos/seed/announcement2/800/600",
            "Türkiyə universitetləri ilə əməkdaşlıq": "https://picsum.photos/seed/announcement3/800/600",
            "5 tələbəmiz Polşa universitetlərinə qəbul alıb": "https://picsum.photos/seed/announcement4/800/600",
            "Pulsuz konsultasiya günləri başlayır": "https://picsum.photos/seed/announcement5/800/600",
        }

        updated_count = 0
        for title, image_url in announcements_images.items():
            try:
                announcement = Announcement.objects.get(title_az=title)

                if announcement.image:
                    self.stdout.write(
                        self.style.WARNING(f"- Şəkil artıq mövcuddur: {title}")
                    )
                    continue

                # Şəkli yüklə
                self.stdout.write(f"Şəkil yüklənir: {title}...")
                response = requests.get(image_url, timeout=10)

                if response.status_code == 200:
                    # Şəkli saxla
                    image_content = ContentFile(response.content)
                    filename = f"announcement_{announcement.id}.jpg"
                    announcement.image.save(filename, image_content, save=True)

                    updated_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(f"✓ Şəkil əlavə edildi: {title}")
                    )
                else:
                    self.stdout.write(
                        self.style.ERROR(f"✗ Şəkil yüklənə bilmədi: {title}")
                    )

            except Announcement.DoesNotExist:
                self.stdout.write(self.style.ERROR(f"✗ Anons tapılmadı: {title}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"✗ Xəta: {title} - {str(e)}"))

        self.stdout.write(
            self.style.SUCCESS(f"\n✓ Toplam {updated_count} şəkil əlavə edildi!")
        )
