from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class StudentTestimonial(models.Model):
    """Tələbə rəyləri modeli - 3 dilli"""

    # Ad (3 dil) - köhnə sahə adları
    student_name_az = models.CharField(
        max_length=200, verbose_name="Tələbənin adı (AZ)", blank=True
    )
    student_name_en = models.CharField(
        max_length=200, verbose_name="Tələbənin adı (EN)", blank=True
    )
    student_name_ru = models.CharField(
        max_length=200, verbose_name="Tələbənin adı (RU)", blank=True
    )

    # Universitet (3 dil)
    university_az = models.CharField(
        max_length=300, verbose_name="Universitet (AZ)", blank=True
    )
    university_en = models.CharField(
        max_length=300, verbose_name="Universitet (EN)", blank=True
    )
    university_ru = models.CharField(
        max_length=300, verbose_name="Universitet (RU)", blank=True
    )

    # Rəy (3 dil) - köhnə sahə adları
    review_az = models.TextField(
        verbose_name="Rəy (AZ)", blank=True, help_text="Tələbənin rəyi"
    )
    review_en = models.TextField(
        verbose_name="Rəy (EN)", blank=True, help_text="Student's review"
    )
    review_ru = models.TextField(
        verbose_name="Rəy (RU)", blank=True, help_text="Отзыв студента"
    )

    # Şəkil
    image = models.ImageField(
        upload_to="testimonials/", verbose_name="Şəkil", blank=True, null=True
    )

    # Reytinq (1-5)
    rating = models.IntegerField(
        default=5,
        verbose_name="Reytinq",
        help_text="Ulduzların sayı (1-5)",
        choices=[
            (1, "⭐"),
            (2, "⭐⭐"),
            (3, "⭐⭐⭐"),
            (4, "⭐⭐⭐⭐"),
            (5, "⭐⭐⭐⭐⭐"),
        ],
    )

    # Status və sıralama
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    order = models.IntegerField(default=0, verbose_name="Sıra", blank=True, null=True)

    # Tarix məlumatları
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Tələbə Rəyi"
        verbose_name_plural = "Tələbə Rəyləri"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.student_name_az or self.student_name_en or "Adsız"

    @property
    def rating_stars(self):
        """Reytinqi ulduzlarla qaytarır"""
        return "⭐" * self.rating


class SuccessStory(models.Model):
    """Uğur hekayələri modeli - 3 dilli"""

    # Ad (3 dil)
    name_az = models.CharField(max_length=200, verbose_name="Ad (AZ)", blank=True)
    name_en = models.CharField(max_length=200, verbose_name="Ad (EN)", blank=True)
    name_ru = models.CharField(max_length=200, verbose_name="Ad (RU)", blank=True)

    # Universitet (3 dil)
    university_az = models.CharField(
        max_length=300, verbose_name="Universitet (AZ)", blank=True
    )
    university_en = models.CharField(
        max_length=300, verbose_name="Universitet (EN)", blank=True
    )
    university_ru = models.CharField(
        max_length=300, verbose_name="Universitet (RU)", blank=True
    )

    # Təhsil illəri
    education_years = models.CharField(
        max_length=50,
        verbose_name="Təhsil illəri",
        blank=True,
        help_text="Məsələn: 2018-2022",
    )

    # Rəy/Hekayə (3 dil)
    review_az = models.TextField(
        verbose_name="Rəy (AZ)", blank=True, help_text="Uğur hekayəsi"
    )
    review_en = models.TextField(
        verbose_name="Rəy (EN)", blank=True, help_text="Success story"
    )
    review_ru = models.TextField(
        verbose_name="Rəy (RU)", blank=True, help_text="История успеха"
    )

    # Reytinq
    rating = models.IntegerField(
        default=5,
        verbose_name="Reytinq",
        help_text="Ulduzların sayı (1-5)",
        choices=[
            (1, "⭐"),
            (2, "⭐⭐"),
            (3, "⭐⭐⭐"),
            (4, "⭐⭐⭐⭐"),
            (5, "⭐⭐⭐⭐⭐"),
        ],
    )

    # Şəkil
    image = models.ImageField(
        upload_to="success_stories/", verbose_name="Şəkil", blank=True, null=True
    )

    # Status və sıralama
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    order = models.IntegerField(default=0, verbose_name="Sıra", blank=True, null=True)

    # Tarix məlumatları
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Uğur Hekayəsi"
        verbose_name_plural = "Uğur Hekayələri"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.name_az or self.name_en or "Adsız"

    @property
    def rating_stars(self):
        """Reytinqi ulduzlarla qaytarır"""
        return "⭐" * self.rating


class Partner(models.Model):
    """Partnyorlar modeli - 3 dilli"""

    # Ad (3 dil)
    name_az = models.CharField(
        max_length=200, verbose_name="Partnyorun adı (AZ)", blank=True
    )
    name_en = models.CharField(
        max_length=200, verbose_name="Partnyorun adı (EN)", blank=True
    )
    name_ru = models.CharField(
        max_length=200, verbose_name="Partnyorun adı (RU)", blank=True
    )

    logo = models.ImageField(
        upload_to="partners/",
        verbose_name="Logo",
        help_text="Partnyorun loqosu (tövsiyə olunan ölçü: 200x100px)",
    )
    website = models.URLField(
        verbose_name="Veb sayt", blank=True, help_text="Partnyorun rəsmi veb saytı"
    )

    # Status və sıralama
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    order = models.IntegerField(default=0, verbose_name="Sıra")

    # Tarix məlumatları
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Partnyor"
        verbose_name_plural = "Partnyorlar"
        ordering = ["order", "name_az"]

    def __str__(self):
        return self.name_az or self.name_en or "Adsız"

    def get_name(self, language="az"):
        """Dil əsasında adı qaytarır"""
        return getattr(self, f"name_{language}", self.name_az)


class Announcement(models.Model):
    """Anonslar modeli - 3 dilli"""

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
        upload_to="announcements/", verbose_name="Şəkil", blank=True, null=True
    )

    # Qısa təsvir (3 dil)
    description_az = models.TextField(
        verbose_name="Qısa təsvir (AZ)", help_text="Anonsun qısa təsviri", blank=True
    )
    description_en = models.TextField(
        verbose_name="Qısa təsvir (EN)", help_text="Short description", blank=True
    )
    description_ru = models.TextField(
        verbose_name="Qısa təsvir (RU)", help_text="Краткое описание", blank=True
    )

    # Məzmun (3 dil)
    content_az = models.TextField(
        verbose_name="Məzmun (AZ)", help_text="Anonsun tam məzmunu", blank=True
    )
    content_en = models.TextField(
        verbose_name="Məzmun (EN)", help_text="Full content", blank=True
    )
    content_ru = models.TextField(
        verbose_name="Məzmun (RU)", help_text="Полное содержание", blank=True
    )

    # Tarix məlumatları
    published_date = models.DateField(verbose_name="Nəşr tarixi", blank=True, null=True)
    published_time = models.TimeField(verbose_name="Nəşr vaxtı", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Status
    is_published = models.BooleanField(default=True, verbose_name="Nəşr edilib")

    class Meta:
        verbose_name = "Anons"
        verbose_name_plural = "Anonslar"
        ordering = ["-published_date", "-published_time", "-created_at"]

    def __str__(self):
        return self.title_az or self.title_en or "Başlıqsız"

    def save(self, *args, **kwargs):
        # Slug-ları avtomatik yarat
        if not self.slug_az and self.title_az:
            self.slug_az = slugify(self.title_az, allow_unicode=True)
        if not self.slug_en and self.title_en:
            self.slug_en = slugify(self.title_en)
        if not self.slug_ru and self.title_ru:
            self.slug_ru = slugify(self.title_ru, allow_unicode=True)

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        """Anonsun URL-ini qaytarır"""
        return reverse("about:announcement_detail", kwargs={"slug": self.slug_az})

    def get_title(self, language="az"):
        """Dil əsasında başlığı qaytarır"""
        return getattr(self, f"title_{language}", self.title_az)

    def get_description(self, language="az"):
        """Dil əsasında təsviri qaytarır"""
        return getattr(self, f"description_{language}", self.description_az)

    def get_content(self, language="az"):
        """Dil əsasında məzmunu qaytarır"""
        return getattr(self, f"content_{language}", self.content_az)

    def get_slug(self, language="az"):
        """Dil əsasında slug qaytarır"""
        return getattr(self, f"slug_{language}", self.slug_az)
