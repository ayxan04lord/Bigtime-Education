from django.contrib import admin
from django.db import models
from django import forms
from unfold.admin import ModelAdmin
from tinymce.widgets import TinyMCE

from .models import FAQ, HeroSection


class HeroSectionAdminForm(forms.ModelForm):
    """HeroSection formu - TinyMCE ilə"""

    class Meta:
        model = HeroSection
        fields = "__all__"
        widgets = {
            "description_az": TinyMCE(attrs={"cols": 80, "rows": 10}),
            "description_en": TinyMCE(attrs={"cols": 80, "rows": 10}),
            "description_ru": TinyMCE(attrs={"cols": 80, "rows": 10}),
        }


@admin.register(HeroSection)
class HeroSectionAdmin(ModelAdmin):
    form = HeroSectionAdminForm
    list_display = [
        "title_az",
        "is_active",
        "created_at",
    ]
    list_filter = ["is_active", "created_at"]
    search_fields = [
        "title_az",
        "title_en",
        "title_ru",
        "description_az",
        "description_en",
        "description_ru",
    ]
    list_editable = ["is_active"]
    ordering = ["-created_at"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "is_active",
                    "button_link",
                    "hero_image",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "title_az",
                    "description_az",
                    "button_text_az",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": (
                    "title_en",
                    "description_en",
                    "button_text_en",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": (
                    "title_ru",
                    "description_ru",
                    "button_text_ru",
                ),
                "classes": ["tab"],
            },
        ),
    )


class FAQAdminForm(forms.ModelForm):
    """FAQ formu - TinyMCE ilə"""

    class Meta:
        model = FAQ
        fields = "__all__"
        widgets = {
            "answer_az": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "answer_en": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "answer_ru": TinyMCE(attrs={"cols": 80, "rows": 20}),
        }


@admin.register(FAQ)
class FAQAdmin(ModelAdmin):
    form = FAQAdminForm
    list_display = [
        "question_az",
        "is_active",
        "order",
        "created_at",
    ]
    list_filter = ["is_active", "created_at"]
    search_fields = [
        "question_az",
        "question_en",
        "question_ru",
        "answer_az",
        "answer_en",
        "answer_ru",
    ]
    list_editable = ["is_active", "order"]
    ordering = ["order", "-created_at"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "is_active",
                    "order",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "question_az",
                    "answer_az",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": (
                    "question_en",
                    "answer_en",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": (
                    "question_ru",
                    "answer_ru",
                ),
                "classes": ["tab"],
            },
        ),
    )


from .gallery_models import GalleryImage, GalleryVideo
from django.utils.html import format_html


@admin.register(GalleryImage)
class GalleryImageAdmin(ModelAdmin):
    list_display = ["id", "image_preview", "order", "is_active", "created_at"]
    list_filter = ["is_active", "created_at"]
    list_editable = ["order", "is_active"]
    ordering = ["order", "-created_at"]

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 100px; height: 75px; object-fit: cover; border-radius: 4px;" />',
                obj.image.url,
            )
        return "Şəkil yoxdur"

    image_preview.short_description = "Önizləmə"

    fields = ("image", "order", "is_active")


@admin.register(GalleryVideo)
class GalleryVideoAdmin(ModelAdmin):
    list_display = [
        "id",
        "video_preview",
        "video_url",
        "order",
        "is_active",
        "created_at",
    ]
    list_filter = ["is_active", "created_at"]
    list_editable = ["order", "is_active"]
    ordering = ["order", "-created_at"]

    def video_preview(self, obj):
        if obj.thumbnail:
            return format_html(
                '<img src="{}" style="width: 100px; height: 75px; object-fit: cover; border-radius: 4px;" />',
                obj.thumbnail.url,
            )
        return "📹"

    video_preview.short_description = "Önizləmə"

    fields = ("video_url", "thumbnail", "order", "is_active")


from .models import PollModel, PollOptionModel, PollVoteModel


class PollOptionInline(admin.TabularInline):
    model = PollOptionModel
    extra = 3
    max_num = 3
    min_num = 3
    fields = ["text_az", "text_en", "text_ru", "order", "vote_count"]
    readonly_fields = ["vote_count"]


@admin.register(PollModel)
class PollAdmin(ModelAdmin):
    list_display = [
        "question_az",
        "is_active",
        "total_votes",
        "start_date",
        "end_date",
        "created_at",
    ]
    list_filter = ["is_active", "start_date", "end_date"]
    search_fields = ["question_az", "question_en", "question_ru"]
    list_editable = ["is_active"]
    inlines = [PollOptionInline]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "is_active",
                    "start_date",
                    "end_date",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": ("question_az",),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": ("question_en",),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": ("question_ru",),
                "classes": ["tab"],
            },
        ),
    )


@admin.register(PollVoteModel)
class PollVoteAdmin(ModelAdmin):
    list_display = ["poll", "option", "ip_address", "voted_at"]
    list_filter = ["poll", "voted_at"]
    search_fields = ["ip_address"]
    readonly_fields = ["poll", "option", "ip_address", "voted_at"]

    def has_add_permission(self, request):
        return False
