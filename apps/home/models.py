from django.db import models


class HeroSection(models.Model):
    """Ana səhifə hero section - 3 dilli"""

    # Başlıq (3 dil)
    title_az = models.CharField(max_length=200, verbose_name="Başlıq (AZ)", blank=True)
    title_en = models.CharField(max_length=200, verbose_name="Başlıq (EN)", blank=True)
    title_ru = models.CharField(max_length=200, verbose_name="Başlıq (RU)", blank=True)

    # Təsvir (3 dil)
    description_az = models.TextField(verbose_name="Təsvir (AZ)", blank=True)
    description_en = models.TextField(verbose_name="Təsvir (EN)", blank=True)
    description_ru = models.TextField(verbose_name="Təsvir (RU)", blank=True)

    # Düymə mətn (3 dil)
    button_text_az = models.CharField(
        max_length=100, verbose_name="Düymə mətni (AZ)", blank=True, default="Ətraflı"
    )
    button_text_en = models.CharField(
        max_length=100,
        verbose_name="Düymə mətni (EN)",
        blank=True,
        default="Learn More",
    )
    button_text_ru = models.CharField(
        max_length=100, verbose_name="Düymə mətni (RU)", blank=True, default="Подробнее"
    )

    # Düymə linki
    button_link = models.CharField(
        max_length=500,
        verbose_name="Düymə linki",
        blank=True,
        help_text="Məsələn: /haqqimizda/ və ya https://example.com",
    )

    # Hero şəkli
    hero_image = models.ImageField(
        upload_to="hero_images/", verbose_name="Hero şəkli", blank=True, null=True
    )

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Hero"
        verbose_name_plural = "Hero"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title_az or self.title_en or "Hero Section"

    def get_title(self, language="az"):
        """Dil əsasında başlığı qaytarır"""
        return getattr(self, f"title_{language}", self.title_az)

    def get_description(self, language="az"):
        """Dil əsasında təsviri qaytarır"""
        return getattr(self, f"description_{language}", self.description_az)

    def get_button_text(self, language="az"):
        """Dil əsasında düymə mətnini qaytarır"""
        return getattr(self, f"button_text_{language}", self.button_text_az)


class FAQ(models.Model):
    """Tez-tez verilən suallar - 3 dilli"""

    # Sual (3 dil)
    question_az = models.CharField(max_length=500, verbose_name="Sual (AZ)", blank=True)
    question_en = models.CharField(max_length=500, verbose_name="Sual (EN)", blank=True)
    question_ru = models.CharField(max_length=500, verbose_name="Sual (RU)", blank=True)

    # Cavab (3 dil)
    answer_az = models.TextField(verbose_name="Cavab (AZ)", blank=True)
    answer_en = models.TextField(verbose_name="Cavab (EN)", blank=True)
    answer_ru = models.TextField(verbose_name="Cavab (RU)", blank=True)

    # Status və sıralama
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    order = models.IntegerField(
        default=None, verbose_name="Sıra", blank=True, null=True
    )

    # Tarix məlumatları
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Tez-tez verilən sual"
        verbose_name_plural = "Tez-tez verilən suallar"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.question_az or self.question_en or "Sualsız"

    def save(self, *args, **kwargs):
        # Əgər order təyin edilməyibsə, avtomatik ən böyük order + 1 ver
        if self.order is None or self.order == 0:
            max_order = FAQ.objects.aggregate(models.Max("order"))["order__max"]
            self.order = (max_order or 0) + 1
        super().save(*args, **kwargs)

    def get_question(self, language="az"):
        """Dil əsasında sualı qaytarır"""
        return getattr(self, f"question_{language}", self.question_az)

    def get_answer(self, language="az"):
        """Dil əsasında cavabı qaytarır"""
        return getattr(self, f"answer_{language}", self.answer_az)


# Qalereya modelləri
from apps.home.gallery_models import GalleryImage, GalleryVideo


# Sorğu modelləri
from apps.home.poll_models import Poll, PollOption, PollVote


# Sorğu modelləri (Poll)
from django.utils import timezone


class PollModel(models.Model):
    """Sorğu modeli"""

    # Sual (3 dil)
    question_az = models.CharField(max_length=500, verbose_name="Sual (AZ)")
    question_en = models.CharField(max_length=500, verbose_name="Sual (EN)", blank=True)
    question_ru = models.CharField(max_length=500, verbose_name="Sual (RU)", blank=True)

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")

    # Tarix
    start_date = models.DateTimeField(
        default=timezone.now, verbose_name="Başlama tarixi"
    )
    end_date = models.DateTimeField(null=True, blank=True, verbose_name="Bitmə tarixi")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sorğu"
        verbose_name_plural = "Sorğular"
        ordering = ["-created_at"]

    def __str__(self):
        return self.question_az

    def get_question(self, language="az"):
        return getattr(self, f"question_{language}", self.question_az)

    def total_votes(self):
        """Ümumi səs sayı"""
        return sum(option.vote_count for option in self.options.all())

    def is_expired(self):
        """Sorğu bitibmi?"""
        if self.end_date:
            return timezone.now() > self.end_date
        return False


class PollOptionModel(models.Model):
    """Sorğu variantları"""

    poll = models.ForeignKey(
        PollModel,
        on_delete=models.CASCADE,
        related_name="options",
        verbose_name="Sorğu",
    )

    # Variant mətni (3 dil)
    text_az = models.CharField(max_length=200, verbose_name="Variant (AZ)")
    text_en = models.CharField(max_length=200, verbose_name="Variant (EN)", blank=True)
    text_ru = models.CharField(max_length=200, verbose_name="Variant (RU)", blank=True)

    # Səs sayı
    vote_count = models.PositiveIntegerField(default=0, verbose_name="Səs sayı")

    # Sıralama
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Sorğu Variantı"
        verbose_name_plural = "Sorğu Variantları"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.poll.question_az} - {self.text_az}"

    def get_text(self, language="az"):
        return getattr(self, f"text_{language}", self.text_az)

    def get_percentage(self):
        """Faiz hesabla"""
        total = self.poll.total_votes()
        if total == 0:
            return 0
        return round((self.vote_count / total) * 100, 1)


class PollVoteModel(models.Model):
    """Səs vermə qeydi (IP əsasında)"""

    poll = models.ForeignKey(
        PollModel, on_delete=models.CASCADE, related_name="votes", verbose_name="Sorğu"
    )
    option = models.ForeignKey(
        PollOptionModel, on_delete=models.CASCADE, verbose_name="Variant"
    )
    ip_address = models.GenericIPAddressField(verbose_name="IP ünvanı")
    voted_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Səs verilmə tarixi"
    )

    class Meta:
        verbose_name = "Səs"
        verbose_name_plural = "Səslər"
        unique_together = ["poll", "ip_address"]  # Hər IP yalnız 1 dəfə səs verə bilər

    def __str__(self):
        return f"{self.ip_address} - {self.poll.question_az}"
