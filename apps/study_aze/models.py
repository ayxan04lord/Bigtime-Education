from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _
from apps.international_education.utils import (
    create_slug_az,
    create_slug_en,
    create_slug_ru,
)


class News(models.Model):
    """Təhsil xəbərləri modeli - 3 dilli"""

    # Xəbər növü seçimləri
    NEWS_TYPE_CHOICES = [
        ("bigtime", "Big Time Xəbərləri"),
        ("partners", "Partnyorlar Xəbərləri"),
        ("azerbaijan_education", "Azərbaycanda Təhsil Xəbərləri"),
        ("maraqlı", "Maraqlı"),
    ]

    # Xəbər növü (məcburi sahə)
    news_type = models.CharField(
        max_length=20,
        choices=NEWS_TYPE_CHOICES,
        verbose_name="Xəbər növü",
        help_text="Xəbərin hansı kateqoriyaya aid olduğunu seçin",
        default="azerbaijan_education",  # Mövcud xəbərlər üçün default
    )

    # Başlıq (3 dil)
    title_az = models.CharField(max_length=300, verbose_name="Başlıq (AZ)", blank=True)
    title_en = models.CharField(max_length=300, verbose_name="Başlıq (EN)", blank=True)
    title_ru = models.CharField(max_length=300, verbose_name="Başlıq (RU)", blank=True)

    # Slug (3 dil)
    slug_az = models.SlugField(
        max_length=255, verbose_name="URL slug (AZ)", blank=True, default=""
    )
    slug_en = models.SlugField(
        max_length=255, verbose_name="URL slug (EN)", blank=True, default=""
    )
    slug_ru = models.SlugField(
        max_length=255, verbose_name="URL slug (RU)", blank=True, default=""
    )

    image = models.ImageField(
        upload_to="news/", verbose_name="Şəkil", blank=True, null=True
    )

    # Qısa təsvir (3 dil)
    description_az = models.TextField(
        verbose_name="Qısa təsvir (AZ)", help_text="Xəbərin qısa təsviri", blank=True
    )
    description_en = models.TextField(
        verbose_name="Qısa təsvir (EN)", help_text="Short description", blank=True
    )
    description_ru = models.TextField(
        verbose_name="Qısa təsvir (RU)", help_text="Краткое описание", blank=True
    )

    # Məzmun (3 dil)
    content_az = models.TextField(
        verbose_name="Məzmun (AZ)", help_text="Xəbərin tam məzmunu", blank=True
    )
    content_en = models.TextField(
        verbose_name="Məzmun (EN)", help_text="Full content", blank=True
    )
    content_ru = models.TextField(
        verbose_name="Məzmun (RU)", help_text="Полное содержание", blank=True
    )

    # Müəllif (3 dil)
    author_az = models.CharField(
        max_length=100,
        verbose_name="Müəllif (AZ)",
        default="BIG TIME Education",
        blank=True,
    )
    author_en = models.CharField(
        max_length=100,
        verbose_name="Müəllif (EN)",
        default="BIG TIME Education",
        blank=True,
    )
    author_ru = models.CharField(
        max_length=100,
        verbose_name="Müəllif (RU)",
        default="BIG TIME Education",
        blank=True,
    )

    # Tarix məlumatları
    published_date = models.DateField(verbose_name="Nəşr tarixi", blank=True, null=True)
    published_time = models.TimeField(verbose_name="Nəşr vaxtı", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Status
    is_published = models.BooleanField(default=True, verbose_name="Nəşr edilib")
    is_featured = models.BooleanField(default=False, verbose_name="Seçilmiş xəbər")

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

    meta_description_az = models.TextField(
        max_length=160, verbose_name="Meta təsvir (AZ)", blank=True
    )
    meta_description_en = models.TextField(
        max_length=160, verbose_name="Meta təsvir (EN)", blank=True
    )
    meta_description_ru = models.TextField(
        max_length=160, verbose_name="Meta təsvir (RU)", blank=True
    )

    meta_keywords = models.CharField(
        max_length=255, verbose_name="Meta açar sözlər", blank=True
    )

    # Statistika
    view_count = models.PositiveIntegerField(default=0, verbose_name="Baxış sayı")

    class Meta:
        verbose_name = "Xəbər"
        verbose_name_plural = "Xəbərlər"
        ordering = ["-published_date", "-published_time"]

    def __str__(self):
        return f"[{self.get_news_type_display()}] {self.title_az or self.title_en or 'Başlıqsız xəbər'}"

    def save(self, *args, **kwargs):
        # Slugları avtomatik yarat - yalnız boş olduqda
        if self.title_az and not self.slug_az:
            self.slug_az = create_slug_az(self.title_az)
        if self.title_en and not self.slug_en:
            self.slug_en = create_slug_en(self.title_en)
        if self.title_ru and not self.slug_ru:
            self.slug_ru = create_slug_ru(self.title_ru)

        # Əgər hələ də slug yoxdursa və title varsa, yenidən cəhd et
        if self.title_az and (not self.slug_az or self.slug_az == ""):
            self.slug_az = create_slug_az(self.title_az)
        if self.title_en and (not self.slug_en or self.slug_en == ""):
            self.slug_en = create_slug_en(self.title_en)
        if self.title_ru and (not self.slug_ru or self.slug_ru == ""):
            self.slug_ru = create_slug_ru(self.title_ru)

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        """Xəbər növünə görə müxtəlif URL-lər"""
        if self.news_type == "bigtime":
            return reverse("news:bigtime_detail", kwargs={"slug": self.slug_az})
        elif self.news_type == "partners":
            return reverse("news:partners_detail", kwargs={"slug": self.slug_az})
        elif self.news_type == "maraqlı":
            return reverse("news:maraqlı_detail", kwargs={"slug": self.slug_az})
        else:  # azerbaijan_education
            return reverse("study_aze:blog_detail", kwargs={"slug": self.slug_az})

    def get_title(self, language="az"):
        return getattr(self, f"title_{language}", self.title_az)

    def get_description(self, language="az"):
        return getattr(self, f"description_{language}", self.description_az)

    def get_content(self, language="az"):
        return getattr(self, f"content_{language}", self.content_az)

    def get_meta_title(self, language="az"):
        return getattr(
            self, f"meta_title_{language}", self.meta_title_az
        ) or self.get_title(language)

    def get_meta_description(self, language="az"):
        return getattr(self, f"meta_description_{language}", self.meta_description_az)

    def get_author(self, language="az"):
        return getattr(self, f"author_{language}", self.author_az)

    @property
    def reading_time(self):
        """Oxuma müddətini hesabla (təxminən)"""
        if not self.content_az:
            return 1
        word_count = len(self.content_az.split())
        reading_time = word_count // 200  # dəqiqədə 200 söz
        return max(1, reading_time)  # minimum 1 dəqiqə


class UniversityType(models.Model):
    """Universitet növü (Dövlət/Özəl)"""

    GOVERNMENT = "government"
    PRIVATE = "private"

    TYPE_CHOICES = [
        (GOVERNMENT, _("Dövlət")),
        (PRIVATE, _("Özəl")),
    ]

    type = models.CharField(
        max_length=20, choices=TYPE_CHOICES, unique=True, verbose_name=_("Növ")
    )
    is_active = models.BooleanField(default=True, verbose_name=_("Aktiv"))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Universitet Növü")
        verbose_name_plural = _("Universitet Növləri")

    def __str__(self):
        return self.get_type_display()


class University(models.Model):
    """Çoxdilli Universitet modeli - Sadələşdirilmiş versiya"""

    # Əsas məlumatlar
    university_type = models.ForeignKey(
        UniversityType, on_delete=models.CASCADE, verbose_name=_("Universitet Növü")
    )

    # Yalnız 3 dildə ad
    name_az = models.CharField(max_length=300, verbose_name=_("Universitet adı (AZ)"))
    name_en = models.CharField(
        max_length=300, verbose_name=_("Universitet adı (EN)"), blank=True
    )
    name_ru = models.CharField(
        max_length=300, verbose_name=_("Universitet adı (RU)"), blank=True
    )

    # Status və sıralama
    is_active = models.BooleanField(default=True, verbose_name=_("Aktiv"))
    order = models.PositiveIntegerField(
        default=None, verbose_name=_("Sıralama"), blank=True, null=True
    )

    # Tarix məlumatları
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("Universitet")
        verbose_name_plural = _("Universitetlər")
        ordering = ["university_type", "order", "name_az"]

    def __str__(self):
        return self.name_az or "Adı qeyd edilməyib"

    def save(self, *args, **kwargs):
        # Əgər order təyin edilməyibsə, avtomatik ən böyük order + 1 ver
        if self.order is None or self.order == 0:
            max_order = University.objects.aggregate(models.Max("order"))["order__max"]
            self.order = (max_order or 0) + 1
        super().save(*args, **kwargs)

    def get_name(self, language="az"):
        """Müəyyən dildə universitet adını qaytarır"""
        if language == "en" and self.name_en:
            return self.name_en
        elif language == "ru" and self.name_ru:
            return self.name_ru
        return self.name_az
