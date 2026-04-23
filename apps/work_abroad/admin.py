from django.contrib import admin
from unfold.admin import ModelAdmin
from tinymce.widgets import TinyMCE
from django import forms
from .models import WorkAbroadInfo


class WorkAbroadInfoAdminForm(forms.ModelForm):
    """WorkAbroadInfo formu - TinyMCE ilə"""

    class Meta:
        model = WorkAbroadInfo
        fields = "__all__"
        widgets = {
            "content_az": TinyMCE(attrs={"cols": 80, "rows": 40}),
            "content_en": TinyMCE(attrs={"cols": 80, "rows": 40}),
            "content_ru": TinyMCE(attrs={"cols": 80, "rows": 40}),
        }


@admin.register(WorkAbroadInfo)
class WorkAbroadInfoAdmin(ModelAdmin):
    form = WorkAbroadInfoAdminForm
    list_display = [
        "country",
        "title_az",
        "is_active",
        "created_at",
    ]
    list_filter = ["is_active", "created_at", "country"]
    search_fields = ["title_az", "title_en", "title_ru", "country__name_az"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "country",
                    "image",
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
