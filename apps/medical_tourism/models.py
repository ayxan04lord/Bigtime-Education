from django.db import models
from django.urls import reverse
from tinymce.models import HTMLField
from apps.international_education.models import Country


class MedicalTourismInfo(models.Model):
    """Tibbi Turizm ana səhifə məlumatları"""

    # Azərbaycan dili
    description_az = HTMLField(verbose_name="Təsvir (AZ)")

    # İngilis dili
    description_en = HTMLField(verbose_name="Description (EN)", blank=True)

    # Rus dili
    description_ru = HTMLField(verbose_name="Описание (RU)", blank=True)

    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Yaradılma Tarixi"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə Tarixi")

    class Meta:
        verbose_name = "Tibbi Turizm Əsas Məlumat"
        verbose_name_plural = "Tibbi Turizm Əsas Məlumatları"

    def __str__(self):
        return "Tibbi Turizm Əsas Məlumat"


class MedicalTourismInfoImage(models.Model):
    """Tibbi Turizm ana səhifə şəkilləri"""

    info = models.ForeignKey(
        MedicalTourismInfo,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Məlumat",
    )
    image = models.ImageField(upload_to="medical_tourism/main/", verbose_name="Şəkil")
    order = models.IntegerField(default=0, verbose_name="Sıra")

    class Meta:
        verbose_name = "Tibbi Turizm Şəkli"
        verbose_name_plural = "Tibbi Turizm Şəkilləri"
        ordering = ["order"]

    def __str__(self):
        return f"Şəkil {self.order}"


class MedicalTourismCountryInfo(models.Model):
    """Ölkələr üçün Tibbi Turizm məlumatları"""

    country = models.OneToOneField(
        Country,
        on_delete=models.CASCADE,
        related_name="medical_tourism_info",
        verbose_name="Ölkə",
    )

    # Azərbaycan dili
    description_az = HTMLField(verbose_name="Təsvir (AZ)")

    # İngilis dili
    description_en = HTMLField(verbose_name="Description (EN)", blank=True)

    # Rus dili
    description_ru = HTMLField(verbose_name="Описание (RU)", blank=True)

    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Yaradılma Tarixi"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə Tarixi")

    class Meta:
        verbose_name = "Ölkə Tibbi Turizm Məlumatı"
        verbose_name_plural = "Ölkələr Tibbi Turizm Məlumatları"

    def __str__(self):
        return f"{self.country.name_az} - Tibbi Turizm"


class MedicalTourismCountryImage(models.Model):
    """Ölkələr üçün Tibbi Turizm şəkilləri"""

    country_info = models.ForeignKey(
        MedicalTourismCountryInfo,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Ölkə Məlumatı",
    )
    image = models.ImageField(
        upload_to="medical_tourism/countries/", verbose_name="Şəkil"
    )
    order = models.IntegerField(default=0, verbose_name="Sıra")

    class Meta:
        verbose_name = "Ölkə Tibbi Turizm Şəkli"
        verbose_name_plural = "Ölkə Tibbi Turizm Şəkilləri"
        ordering = ["order"]

    def __str__(self):
        return f"{self.country_info.country.name_az} - Şəkil {self.order}"


class MedicalTourismService(models.Model):
    """Tibbi Turizm Xidmətləri"""

    # Azərbaycan dili
    title_az = models.CharField(max_length=255, verbose_name="Başlıq (AZ)")
    slug_az = models.SlugField(max_length=255, unique=True, verbose_name="Slug (AZ)")
    short_description_az = models.TextField(verbose_name="Qısa Təsvir (AZ)")
    description_az = HTMLField(verbose_name="Təsvir (AZ)")

    # İngilis dili
    title_en = models.CharField(max_length=255, verbose_name="Title (EN)", blank=True)
    slug_en = models.SlugField(
        max_length=255, verbose_name="Slug (EN)", blank=True, null=True
    )
    short_description_en = models.TextField(
        verbose_name="Short Description (EN)", blank=True
    )
    description_en = HTMLField(verbose_name="Description (EN)", blank=True)

    # Rus dili
    title_ru = models.CharField(
        max_length=255, verbose_name="Заголовок (RU)", blank=True
    )
    slug_ru = models.SlugField(
        max_length=255, verbose_name="Slug (RU)", blank=True, null=True
    )
    short_description_ru = models.TextField(
        verbose_name="Краткое описание (RU)", blank=True
    )
    description_ru = HTMLField(verbose_name="Описание (RU)", blank=True)

    # Ümumi sahələr
    image = models.ImageField(upload_to="medical_tourism/", verbose_name="Şəkil")
    icon = models.CharField(
        max_length=50,
        verbose_name="İkon (FontAwesome)",
        default="fa-heartbeat",
        help_text="Məsələn: fa-heartbeat, fa-tooth, fa-eye",
    )
    price_range = models.CharField(
        max_length=100,
        verbose_name="Qiymət Aralığı",
        blank=True,
        help_text="Məsələn: 1000-5000 USD",
    )
    duration = models.CharField(
        max_length=100, verbose_name="Müddət", blank=True, help_text="Məsələn: 3-7 gün"
    )

    is_published = models.BooleanField(default=True, verbose_name="Yayımlanıb")
    order = models.IntegerField(default=0, verbose_name="Sıra")
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Yaradılma Tarixi"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə Tarixi")

    class Meta:
        verbose_name = "Tibbi Turizm Xidməti"
        verbose_name_plural = "Tibbi Turizm Xidmətləri"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.title_az

    def get_absolute_url(self):
        return reverse("medical_tourism:service_detail", kwargs={"slug": self.slug_az})


class MedicalTourismHospital(models.Model):
    """Tibbi Turizm üçün Xəstəxanalar"""

    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        related_name="medical_hospitals",
        verbose_name="Ölkə",
    )

    # Azərbaycan dili
    name_az = models.CharField(max_length=255, verbose_name="Xəstəxana Adı (AZ)")
    slug_az = models.SlugField(max_length=255, unique=True, verbose_name="Slug (AZ)")
    description_az = HTMLField(verbose_name="Təsvir (AZ)")

    # İngilis dili
    name_en = models.CharField(
        max_length=255, verbose_name="Hospital Name (EN)", blank=True
    )
    slug_en = models.SlugField(
        max_length=255, verbose_name="Slug (EN)", blank=True, null=True
    )
    description_en = HTMLField(verbose_name="Description (EN)", blank=True)

    # Rus dili
    name_ru = models.CharField(
        max_length=255, verbose_name="Название больницы (RU)", blank=True
    )
    slug_ru = models.SlugField(
        max_length=255, verbose_name="Slug (RU)", blank=True, null=True
    )
    description_ru = HTMLField(verbose_name="Описание (RU)", blank=True)

    # Ümumi sahələr
    image = models.ImageField(
        upload_to="medical_tourism/hospitals/", verbose_name="Şəkil"
    )
    address = models.CharField(max_length=255, verbose_name="Ünvan", blank=True)
    phone = models.CharField(max_length=50, verbose_name="Telefon", blank=True)
    email = models.EmailField(verbose_name="Email", blank=True)
    website = models.URLField(verbose_name="Vebsayt", blank=True)

    is_published = models.BooleanField(default=True, verbose_name="Yayımlanıb")
    order = models.IntegerField(default=0, verbose_name="Sıra")
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Yaradılma Tarixi"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə Tarixi")

    class Meta:
        verbose_name = "Tibbi Turizm Xəstəxanası"
        verbose_name_plural = "Tibbi Turizm Xəstəxanaları"
        ordering = ["order", "name_az"]

    def __str__(self):
        return f"{self.name_az} - {self.country.name_az}"

    def get_absolute_url(self):
        return reverse("medical_tourism:hospital_detail", kwargs={"slug": self.slug_az})
