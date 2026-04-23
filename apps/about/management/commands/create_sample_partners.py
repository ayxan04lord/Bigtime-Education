from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from apps.about.models import Partner
import requests
from io import BytesIO


class Command(BaseCommand):
    help = "Nümunə partnyorlar yaradır (real şəkillərlə)"

    def download_image(self, url, filename):
        """Şəkli yükləyir və ContentFile qaytarır"""
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return ContentFile(response.content, name=filename)
        except Exception as e:
            self.stdout.write(self.style.WARNING(f"Şəkil yüklənmədi: {url} - {str(e)}"))
        return None

    def create_placeholder_image(self, name, bg_color, text_color, short_name):
        """Placeholder şəkil yaradır"""
        svg_content = f"""<svg width="400" height="300" viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:{bg_color};stop-opacity:1" />
      <stop offset="100%" style="stop-color:{bg_color}dd;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect width="400" height="300" fill="url(#grad)" rx="12"/>
  <circle cx="200" cy="120" r="40" fill="{text_color}" opacity="0.9"/>
  <text x="200" y="130" text-anchor="middle" fill="{bg_color}" font-family="Arial, sans-serif" font-size="24" font-weight="bold">{short_name[0]}</text>
  <text x="200" y="180" text-anchor="middle" fill="{text_color}" font-family="Arial, sans-serif" font-size="18" font-weight="bold">{short_name}</text>
  <text x="200" y="210" text-anchor="middle" fill="{text_color}" font-family="Arial, sans-serif" font-size="14" opacity="0.8">{name[:25]}</text>
  <text x="200" y="230" text-anchor="middle" fill="{text_color}" font-family="Arial, sans-serif" font-size="14" opacity="0.8">University</text>
  <rect x="50" y="250" width="300" height="2" fill="{text_color}" opacity="0.3"/>
</svg>"""
        return ContentFile(svg_content.encode("utf-8"))

    def handle(self, *args, **options):
        # Mövcud partnyorları sil
        Partner.objects.all().delete()

        # Nümunə partnyorlar məlumatları (yenilənmiş şəkil URL-ləri ilə)
        partners_data = [
            {
                "name_az": "Moskva Dövlət Universiteti",
                "name_en": "Moscow State University",
                "name_ru": "Московский государственный университет",
                "website": "https://www.msu.ru",
                "short_name": "МГУ",
                "bg_color": "#8B1538",
                "text_color": "#FFD700",
                "image_url": "https://images.unsplash.com/photo-1607237138185-eedd9c632b0b?w=400&h=300&fit=crop&crop=center",
                "order": 1,
            },
            {
                "name_az": "Sankt-Peterburq Dövlət Universiteti",
                "name_en": "Saint Petersburg State University",
                "name_ru": "Санкт-Петербургский государственный университет",
                "website": "https://spbu.ru",
                "short_name": "СПбГУ",
                "bg_color": "#003366",
                "text_color": "#87CEEB",
                "image_url": "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=400&h=300&fit=crop&crop=center",
                "order": 2,
            },
            {
                "name_az": "RUDN Universiteti",
                "name_en": "RUDN University",
                "name_ru": "Российский университет дружбы народов",
                "website": "https://www.rudn.ru",
                "short_name": "RUDN",
                "bg_color": "#1E40AF",
                "text_color": "#FCD34D",
                "image_url": "https://images.unsplash.com/photo-1562774053-701939374585?w=400&h=300&fit=crop&crop=center",
                "order": 3,
            },
            {
                "name_az": "Bauman Texniki Universiteti",
                "name_en": "Bauman Moscow State Technical University",
                "name_ru": "МГТУ им. Н.Э. Баумана",
                "website": "https://bmstu.ru",
                "short_name": "МГТУ",
                "bg_color": "#DC2626",
                "text_color": "#FEF3C7",
                "image_url": "https://images.unsplash.com/photo-1498243691581-b145c3f54a5a?w=400&h=300&fit=crop&crop=center",
                "order": 4,
            },
            {
                "name_az": "Plekhanov Rus İqtisadiyyat Universiteti",
                "name_en": "Plekhanov Russian University of Economics",
                "name_ru": "РЭУ им. Г.В. Плеханова",
                "website": "https://www.rea.ru",
                "short_name": "РЭУ",
                "bg_color": "#059669",
                "text_color": "#D1FAE5",
                "image_url": "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=400&h=300&fit=crop&crop=center",
                "order": 5,
            },
            {
                "name_az": "Sechenov Tibb Universiteti",
                "name_en": "Sechenov First Moscow State Medical University",
                "name_ru": "Первый МГМУ им. И.М. Сеченова",
                "website": "https://www.sechenov.ru",
                "short_name": "Сеченов",
                "bg_color": "#7C3AED",
                "text_color": "#E9D5FF",
                "image_url": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400&h=300&fit=crop&crop=center",
                "order": 6,
            },
        ]

        created_count = 0
        for partner_data in partners_data:
            # Şəkil və rəng məlumatlarını ayır
            image_url = partner_data.pop("image_url")
            short_name = partner_data.pop("short_name")
            bg_color = partner_data.pop("bg_color")
            text_color = partner_data.pop("text_color")

            # Partner yarat
            partner, created = Partner.objects.get_or_create(
                name_az=partner_data["name_az"], defaults=partner_data
            )

            if created:
                # Real şəkli yükləməyə çalış
                image_file = self.download_image(
                    image_url,
                    f"{partner_data['name_en'].lower().replace(' ', '_')}.jpg",
                )

                # Əgər real şəkil yüklənməzsə, placeholder yarat
                if not image_file:
                    image_file = self.create_placeholder_image(
                        partner_data["name_en"], bg_color, text_color, short_name
                    )
                    filename = f"{partner_data['name_en'].lower().replace(' ', '_')}_placeholder.svg"
                else:
                    filename = (
                        f"{partner_data['name_en'].lower().replace(' ', '_')}.jpg"
                    )

                # Şəkli saxla
                partner.logo.save(filename, image_file, save=True)

                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f"✓ {partner.name_az} yaradıldı (şəkil ilə)")
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f"- {partner.name_az} artıq mövcuddur")
                )

        self.stdout.write(
            self.style.SUCCESS(f"\n🎉 {created_count} partnyorun yaradıldı!")
        )
        self.stdout.write(
            self.style.SUCCESS("🖼️ Yenilənmiş real universitet şəkilləri əlavə edildi!")
        )
        self.stdout.write(self.style.SUCCESS("📱 İndi /haqqimizda/ səhifəsinə baxın!"))
