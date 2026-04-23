from django.contrib import admin
from unfold.admin import ModelAdmin
from tinymce.widgets import TinyMCE
from django import forms
from django.utils.html import format_html
from apps.study_aze.models import News


class NewsAdminForm(forms.ModelForm):
    """News formu - TinyMCE ilə"""

    class Meta:
        model = News
        fields = "__all__"
        widgets = {
            "description_az": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "description_en": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "description_ru": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "content_az": TinyMCE(attrs={"cols": 80, "rows": 40}),
            "content_en": TinyMCE(attrs={"cols": 80, "rows": 40}),
            "content_ru": TinyMCE(attrs={"cols": 80, "rows": 40}),
            "published_date": forms.DateInput(attrs={"type": "date"}),
            "published_time": forms.TimeInput(attrs={"type": "time"}),
        }


@admin.register(News)
class NewsAdmin(ModelAdmin):
    form = NewsAdminForm
    list_display = [
        "title_az",
        "news_type",
        "published_date",
        "is_published",
        "is_featured",
        "view_count",
        "image_preview",
        "created_at",
    ]
    list_filter = [
        "news_type",
        "is_published",
        "is_featured",
        "published_date",
        "created_at",
    ]
    search_fields = [
        "title_az",
        "title_en",
        "title_ru",
        "description_az",
        "description_en",
        "description_ru",
    ]
    prepopulated_fields = {
        "slug_az": ("title_az",),
        "slug_en": ("title_en",),
        "slug_ru": ("title_ru",),
    }
    list_editable = ["is_published", "is_featured"]
    ordering = ["-published_date", "-created_at"]

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 4px;" />',
                obj.image.url,
            )
        return "Şəkil yoxdur"

    image_preview.short_description = "Şəkil"

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "news_type",
                    "is_published",
                    "is_featured",
                    "image",
                    "published_date",
                    "published_time",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "title_az",
                    "slug_az",
                    "description_az",
                    "content_az",
                    "author_az",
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
                    "slug_en",
                    "description_en",
                    "content_en",
                    "author_en",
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
                    "slug_ru",
                    "description_ru",
                    "content_ru",
                    "author_ru",
                    "meta_title_ru",
                    "meta_description_ru",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "SEO və Statistika",
            {
                "fields": ("meta_keywords", "view_count"),
                "classes": ["collapse"],
            },
        ),
    )
