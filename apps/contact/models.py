from django.db import models
from django.utils import timezone


class Application(models.Model):
    """Müraciət formu modeli"""

    STATUS_CHOICES = [
        ("pending", "Gözləyir"),
        ("contacted", "Əlaqə saxlanıldı"),
        ("completed", "Tamamlandı"),
        ("cancelled", "Ləğv edildi"),
    ]

    # Əsas məlumatlar
    full_name = models.CharField(max_length=100, verbose_name="Ad və Soyad")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    email = models.EmailField(verbose_name="Email")

    # Status və tarix məlumatları
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="pending", verbose_name="Status"
    )
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Yaradılma tarixi"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə tarixi")

    # Əlavə məlumatlar
    notes = models.TextField(
        blank=True, verbose_name="Qeydlər", help_text="Admin qeydləri"
    )

    class Meta:
        verbose_name = "Müraciət"
        verbose_name_plural = "Müraciətlər"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.phone}"

    @property
    def is_recent(self):
        """Son 24 saat ərzində yaradılıbsa True qaytarır"""
        return (timezone.now() - self.created_at).days < 1
