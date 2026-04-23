from django.contrib import admin
from django.db import models
from django import forms
from unfold.admin import ModelAdmin
from tinymce.widgets import TinyMCE
from django.utils.html import format_html
from django.utils.translation import gettext_lazy as _

from .models import (
    UniversityType,
    University,
)


@admin.register(UniversityType)
class UniversityTypeAdmin(ModelAdmin):
    list_display = ["get_type_display", "is_active", "created_at"]
    list_filter = ["type", "is_active", "created_at"]
    list_editable = ["is_active"]

    fieldsets = ((_("Əsas məlumatlar"), {"fields": ("type", "is_active")}),)


@admin.register(University)
class UniversityAdmin(ModelAdmin):
    list_display = [
        "name_az",
        "university_type",
        "is_active",
        "order",
    ]
    list_filter = ["university_type", "is_active"]
    search_fields = [
        "name_az",
        "name_en",
        "name_ru",
    ]
    list_editable = ["is_active", "order"]
    ordering = ["university_type", "order", "name_az"]

    # Sadələşdirilmiş fieldset-lər - Yalnız dillər üçün tablar
    fieldsets = (
        # Əsas məlumatlar (tab deyil, sadəcə fieldlər)
        (
            None,  # Başlıqsız - adi fieldlər kimi
            {
                "fields": ("university_type", "is_active", "order"),
            },
        ),
        # Yalnız dillər üçün tablar
        (
            _("🇦🇿 Azərbaycan dilində məlumatlar"),
            {
                "fields": ("name_az",),
                "classes": ("wide",),
            },
        ),
        # İngilis dili tab-ı
        (
            _("🇺🇸 İngilis dilində məlumatlar"),
            {
                "fields": ("name_en",),
                "classes": ("wide",),
            },
        ),
        # Rus dili tab-ı
        (
            _("🇷🇺 Rus dilində məlumatlar"),
            {
                "fields": ("name_ru",),
                "classes": ("wide",),
            },
        ),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("university_type")
