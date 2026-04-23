from django.db import models
from apps.international_education.models import Country


class VisaInfo(models.Model):
    """Ölkələrə görə viza məlumatları - 3 dilli"""

    # Ölkə əlaqəsi
    country = models.OneToOneField(
        Country, on_delete=models.CASCADE, verbose_name="Ölkə", related_name="visa_info"
    )

    # Başlıq (3 dil)
    title_az = models.CharField(max_length=200, verbose_name="Başlıq (AZ)", blank=True)
    title_en = models.CharField(max_length=200, verbose_name="Başlıq (EN)", blank=True)
    title_ru = models.CharField(max_length=200, verbose_name="Başlıq (RU)", blank=True)

    # Məzmun (3 dil) - TinyMCE
    content_az = models.TextField(
        verbose_name="Məzmun (AZ)",
        blank=True,
        help_text="Viza məlumatları və prosedurlar",
    )
    content_en = models.TextField(
        verbose_name="Məzmun (EN)",
        blank=True,
        help_text="Visa information and procedures",
    )
    content_ru = models.TextField(
        verbose_name="Məzmun (RU)",
        blank=True,
        help_text="Визовая информация и процедуры",
    )

    # Viza şəkli
    visa_image = models.ImageField(
        upload_to="visa_images/",
        verbose_name="Viza şəkli",
        blank=True,
        null=True,
        help_text="Ölkənin vizası və ya pasport şəkli",
    )

    # SEO Meta (3 dil)
    meta_title_az = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (AZ)", blank=True
    )
    meta_title_en = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (EN)", blank=True
    )
    meta_title_ru = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (RU)", blank=True
    )

    meta_description_az = models.TextField(verbose_name="Meta Təsvir (AZ)", blank=True)
    meta_description_en = models.TextField(verbose_name="Meta Təsvir (EN)", blank=True)
    meta_description_ru = models.TextField(verbose_name="Meta Təsvir (RU)", blank=True)

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Viza Məlumatı"
        verbose_name_plural = "Viza Məlumatları"
        ordering = ["country__name_az"]

    def __str__(self):
        return f"{self.country.name_az} - Viza Məlumatları"

    def get_title(self, language="az"):
        """Dil əsasında başlığı qaytarır"""
        title = getattr(self, f"title_{language}", self.title_az)
        return title or f"{self.country.get_name(language)} Vizası"

    def get_content(self, language="az"):
        """Dil əsasında məzmunu qaytarır"""
        return getattr(self, f"content_{language}", self.content_az)

    def get_meta_title(self, language="az"):
        """Dil əsasında meta başlığı qaytarır"""
        return getattr(
            self, f"meta_title_{language}", self.meta_title_az
        ) or self.get_title(language)

    def get_meta_description(self, language="az"):
        """Dil əsasında meta təsviri qaytarır"""
        return getattr(self, f"meta_description_{language}", self.meta_description_az)
