from django.db import models
from apps.international_education.models import Country


class WorkAbroadInfo(models.Model):
    """Ölkələrə görə xaricdə iş məlumatları"""

    country = models.OneToOneField(
        Country,
        on_delete=models.CASCADE,
        verbose_name="Ölkə",
        related_name="work_abroad_info",
    )

    # Məzmun (3 dil)
    title_az = models.CharField(max_length=200, verbose_name="Başlıq (AZ)", blank=True)
    title_en = models.CharField(max_length=200, verbose_name="Başlıq (EN)", blank=True)
    title_ru = models.CharField(max_length=200, verbose_name="Başlıq (RU)", blank=True)

    content_az = models.TextField(verbose_name="Məzmun (AZ)", blank=True)
    content_en = models.TextField(verbose_name="Məzmun (EN)", blank=True)
    content_ru = models.TextField(verbose_name="Məzmun (RU)", blank=True)

    # Şəkil
    image = models.ImageField(
        upload_to="work_abroad/", verbose_name="Şəkil", blank=True, null=True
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

    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Xaricdə İş Məlumatı"
        verbose_name_plural = "Xaricdə İş Məlumatları"
        ordering = ["country__name_az"]

    def __str__(self):
        return f"{self.country.name_az} - Xaricdə İş"

    # Dil əsasında məlumat qaytaran metodlar
    def get_title(self, language="az"):
        return getattr(self, f"title_{language}", self.title_az)

    def get_content(self, language="az"):
        return getattr(self, f"content_{language}", self.content_az)

    def get_meta_title(self, language="az"):
        return getattr(
            self, f"meta_title_{language}", self.meta_title_az
        ) or self.get_title(language)

    def get_meta_description(self, language="az"):
        return getattr(self, f"meta_description_{language}", self.meta_description_az)
