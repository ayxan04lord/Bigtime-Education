from django.contrib import admin
from django.db import models
from django import forms
from unfold.admin import ModelAdmin
from tinymce.widgets import TinyMCE
from django.utils.html import format_html

from .models import VisaInfo


class VisaInfoAdminForm(forms.ModelForm):
    """VisaInfo formu - TinyMCE ilə"""

    class Meta:
        model = VisaInfo
        fields = "__all__"
        widgets = {
            "content_az": TinyMCE(attrs={"cols": 80, "rows": 30}),
            "content_en": TinyMCE(attrs={"cols": 80, "rows": 30}),
            "content_ru": TinyMCE(attrs={"cols": 80, "rows": 30}),
        }


@admin.register(VisaInfo)
class VisaInfoAdmin(ModelAdmin):
    form = VisaInfoAdminForm
    list_display = [
        "country",
        "title_az",
        "visa_image_preview",
        "is_active",
        "updated_at",
    ]
    list_filter = ["is_active", "country", "created_at"]
    search_fields = [
        "title_az",
        "title_en",
        "title_ru",
        "content_az",
        "content_en",
        "content_ru",
        "country__name_az",
        "country__name_en",
        "country__name_ru",
    ]
    list_editable = ["is_active"]
    ordering = ["country__name_az"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "country",
                    "visa_image",
                    "is_active",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "title_az",
                    "content_az",
                    "meta_title_az",
                    "meta_description_az",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": (
                    "title_en",
                    "content_en",
                    "meta_title_en",
                    "meta_description_en",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": (
                    "title_ru",
                    "content_ru",
                    "meta_title_ru",
                    "meta_description_ru",
                ),
                "classes": ["tab"],
            },
        ),
    )

    def visa_image_preview(self, obj):
        """Viza şəkli önizləməsi"""
        if obj.visa_image:
            return format_html(
                '<img src="{}" width="60" height="40" style="object-fit: cover; border-radius: 4px; border: 1px solid #e5e7eb;" />',
                obj.visa_image.url,
            )
        return "Şəkil yoxdur"

    visa_image_preview.short_description = "Viza Şəkli"
