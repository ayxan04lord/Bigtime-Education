from django.core.management.base import BaseCommand
from apps.medical_tourism.models import (
    MedicalTourismInfo,
    MedicalTourismInfoImage,
    MedicalTourismCountryInfo,
    MedicalTourismCountryImage,
)
from apps.international_education.models import Country
from django.core.files.base import ContentFile
import requests


class Command(BaseCommand):
    help = "Tibbi Turizm məlumatlarını və şəkilləri bazaya əlavə edir"

    def download_image(self, url):
        """Download image from URL"""
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return ContentFile(response.content)
        except Exception as e:
            self.stdout.write(self.style.WARNING(f"Şəkil yüklənmədi: {e}"))
        return None

    def handle(self, *args, **kwargs):
        self.stdout.write(
            self.style.SUCCESS("Tibbi Turizm məlumatları əlavə edilir...")
        )

        # 1. Əsas məlumat (ana səhifə üçün)
        main_info, created = MedicalTourismInfo.objects.get_or_create(
            id=1,
            defaults={
                "description_az": """
                    <h2>Yüksək Keyfiyyətli Tibbi Xidmətlər</h2>
                    <p>Tibbi turizm, müalicə və ya cərrahiyyə əməliyyatı üçün başqa ölkəyə səyahət etməkdir. 
                    Bu, daha əlverişli qiymətlər, yüksək keyfiyyətli xidmətlər və ya öz ölkənizdə mövcud 
                    olmayan müalicə üsullarına çatmaq üçün edilir.</p>
                    
                    <p>Biz sizə dünya standartlarına uyğun tibbi xidmətlər təklif edən ölkələr və xəstəxanalar 
                    haqqında məlumat veririk. Plastik cərrahiyyədən tutmuş ürək əməliyyatlarına qədər geniş 
                    spektrli tibbi xidmətlər üzrə sizə kömək edirik.</p>
                    
                    <h3>Niyə Tibbi Turizm?</h3>
                    <ul>
                        <li>Əlverişli qiymətlər - Qərb ölkələrinə nisbətən 40-70% daha ucuz</li>
                        <li>Yüksək keyfiyyətli xidmətlər - Beynəlxalq akkreditasiyalı xəstəxanalar</li>
                        <li>Qısa gözləmə müddəti - Tez təyin və əməliyyat imkanı</li>
                        <li>Müasir texnologiyalar - Ən son tibbi avadanlıqlar</li>
                        <li>Peşəkar həkimlər - Beynəlxalq təcrübəli mütəxəssislər</li>
                    </ul>
                """,
                "is_active": True,
            },
        )

        if created:
            self.stdout.write(self.style.SUCCESS("✓ Əsas məlumat əlavə edildi"))

        # Ana səhifə üçün şəkillər
        main_images = [
            "https://images.unsplash.com/photo-1519494026892-80bbd2d6fd0d?w=800",
            "https://images.unsplash.com/photo-1538108149393-fbbd81895907?w=800",
            "https://images.unsplash.com/photo-1516549655169-df83a0774514?w=800",
        ]

        for idx, image_url in enumerate(main_images, 1):
            image_obj, img_created = MedicalTourismInfoImage.objects.get_or_create(
                info=main_info, order=idx, defaults={}
            )

            if img_created:
                image_content = self.download_image(image_url)
                if image_content:
                    image_obj.image.save(f"main-{idx}.jpg", image_content, save=True)
                    self.stdout.write(
                        self.style.SUCCESS(f"  ✓ Ana səhifə şəkil {idx} əlavə edildi")
                    )

        # 2. Ölkələr üçün tibbi turizm məlumatları
        countries_data = [
            {
                "slug": "turkiye",
                "description": """
                    <h3>Türkiyədə Tibbi Turizm</h3>
                    <p>Türkiyə tibbi turizm sahəsində dünyada lider ölkələrdən biridir. Hər il milyonlarla xarici 
                    xəstə Türkiyəyə müalicə üçün gəlir.</p>
                    
                    <h4>Üstünlükləri:</h4>
                    <ul>
                        <li><strong>Saç əkimi:</strong> Dünyada ən məşhur saç əkimi mərkəzləri</li>
                        <li><strong>Plastik cərrahiyyə:</strong> Yüksək keyfiyyətli estetik əməliyyatlar</li>
                        <li><strong>Diş müalicəsi:</strong> Müasir diş klinikalar</li>
                        <li><strong>Göz cərrahiyyəsi:</strong> Lazer əməliyyatları</li>
                        <li><strong>Ürək cərrahiyyəsi:</strong> Beynəlxalq səviyyəli kardioloji mərkəzlər</li>
                    </ul>
                    
                    <p><strong>Qiymət:</strong> Avropa ölkələrinə nisbətən 50-70% daha ucuz</p>
                    <p><strong>Dil:</strong> Çox sayda Azərbaycan dilli həkim və tərcüməçi</p>
                """,
                "images": [
                    "https://images.unsplash.com/photo-1524231757912-21f4fe3a7200?w=800",
                    "https://images.unsplash.com/photo-1541480601022-2308c0f02487?w=800",
                    "https://images.unsplash.com/photo-1527838832700-5059252407fa?w=800",
                ],
            },
            {
                "slug": "almaniya",
                "description": """
                    <h3>Almaniyada Tibbi Turizm</h3>
                    <p>Almaniya Avropada tibbi turizmin ən inkişaf etmiş ölkələrindən biridir. Yüksək texnologiya 
                    və peşəkar həkimləri ilə tanınır.</p>
                    
                    <h4>Üstünlükləri:</h4>
                    <ul>
                        <li><strong>Onkologiya:</strong> Xərçəng müalicəsində dünya lideri</li>
                        <li><strong>Ürək cərrahiyyəsi:</strong> Ən mürəkkəb əməliyyatlar</li>
                        <li><strong>Ortopediya:</strong> Oynaq əvəzləmə əməliyyatları</li>
                        <li><strong>Neyrocərrahiyyə:</strong> Beyin və onurğa əməliyyatları</li>
                        <li><strong>Diaqnostika:</strong> Ən müasir diaqnostik mərkəzlər</li>
                    </ul>
                    
                    <p><strong>Keyfiyyət:</strong> Dünya səviyyəsində tibbi standartlar</p>
                    <p><strong>Texnologiya:</strong> Ən son tibbi avadanlıqlar</p>
                """,
                "images": [
                    "https://images.unsplash.com/photo-1467269204594-9661b134dd2b?w=800",
                    "https://images.unsplash.com/photo-1568605114967-8130f3a36994?w=800",
                    "https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=800",
                ],
            },
        ]

        for country_data in countries_data:
            try:
                country = Country.objects.get(slug_az=country_data["slug"])

                country_info, created = MedicalTourismCountryInfo.objects.get_or_create(
                    country=country,
                    defaults={
                        "description_az": country_data["description"],
                        "is_active": True,
                    },
                )

                if created:
                    self.stdout.write(
                        self.style.SUCCESS(
                            f"✓ {country.name_az} üçün tibbi turizm məlumatı əlavə edildi"
                        )
                    )

                # Ölkə üçün şəkillər
                for idx, image_url in enumerate(country_data["images"], 1):
                    image_obj, img_created = (
                        MedicalTourismCountryImage.objects.get_or_create(
                            country_info=country_info, order=idx, defaults={}
                        )
                    )

                    if img_created:
                        image_content = self.download_image(image_url)
                        if image_content:
                            image_obj.image.save(
                                f'{country_data["slug"]}-{idx}.jpg',
                                image_content,
                                save=True,
                            )
                            self.stdout.write(
                                self.style.SUCCESS(
                                    f"  ✓ {country.name_az} şəkil {idx} əlavə edildi"
                                )
                            )

            except Country.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(f'✗ {country_data["slug"]} ölkəsi tapılmadı')
                )

        self.stdout.write(
            self.style.SUCCESS("\n✅ Bütün məlumatlar və şəkillər uğurla əlavə edildi!")
        )
