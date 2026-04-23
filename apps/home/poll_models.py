from django.db import models
from django.utils import timezone


class Poll(models.Model):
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


class PollOption(models.Model):
    """Sorğu variantları"""

    poll = models.ForeignKey(
        Poll, on_delete=models.CASCADE, related_name="options", verbose_name="Sorğu"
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


class PollVote(models.Model):
    """Səs vermə qeydi (IP əsasında)"""

    poll = models.ForeignKey(
        Poll, on_delete=models.CASCADE, related_name="votes", verbose_name="Sorğu"
    )
    option = models.ForeignKey(
        PollOption, on_delete=models.CASCADE, verbose_name="Variant"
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
