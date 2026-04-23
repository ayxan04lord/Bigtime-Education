from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from .models import Partner, SuccessStory, StudentTestimonial, Announcement


@admin.register(Partner)
class PartnerAdmin(ModelAdmin):
    list_display = [
        "name_az",
        "logo_preview",
        "website",
        "is_active",
        "order",
        "created_at",
    ]
    list_filter = ["is_active", "created_at"]
    search_fields = ["name_az", "name_en", "name_ru", "website"]
    list_editable = ["is_active", "order"]
    ordering = ["order", "name_az"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "logo",
                    "website",
                    "is_active",
                    "order",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": ("name_az",),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": ("name_en",),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": ("name_ru",),
                "classes": ["tab"],
            },
        ),
    )

    def logo_preview(self, obj):
        """Logo önizləməsi"""
        if obj.logo:
            return format_html(
                '<img src="{}" width="60" height="30" style="object-fit: contain; border-radius: 4px; border: 1px solid #e5e7eb;" />',
                obj.logo.url,
            )
        return "Logo yoxdur"

    logo_preview.short_description = "Logo"


@admin.register(SuccessStory)
class SuccessStoryAdmin(ModelAdmin):
    list_display = [
        "name_az",
        "university_az",
        "education_years",
        "rating_display",
        "is_active",
        "order",
        "image_preview",
    ]
    list_filter = ["is_active", "rating", "created_at"]
    search_fields = [
        "name_az",
        "name_en",
        "name_ru",
        "university_az",
        "university_en",
        "university_ru",
        "review_az",
        "review_en",
        "review_ru",
    ]
    list_editable = ["is_active", "order"]
    ordering = ["order", "-created_at"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "image",
                    "education_years",
                    "rating",
                    "is_active",
                    "order",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "name_az",
                    "university_az",
                    "review_az",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": (
                    "name_en",
                    "university_en",
                    "review_en",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": (
                    "name_ru",
                    "university_ru",
                    "review_ru",
                ),
                "classes": ["tab"],
            },
        ),
    )

    def rating_display(self, obj):
        """Reytinqi ulduzlarla göstər"""
        return format_html(
            '<span style="font-size: 18px;">{}</span>',
            obj.rating_stars,
        )

    rating_display.short_description = "Reytinq"

    def image_preview(self, obj):
        """Şəkil önizləməsi"""
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 50%;" />',
                obj.image.url,
            )
        return "Şəkil yoxdur"

    image_preview.short_description = "Şəkil"


@admin.register(StudentTestimonial)
class StudentTestimonialAdmin(ModelAdmin):
    list_display = [
        "student_name_az",
        "university_az",
        "rating_display",
        "is_active",
        "order",
        "image_preview",
    ]
    list_filter = ["is_active", "rating", "created_at"]
    search_fields = [
        "student_name_az",
        "student_name_en",
        "student_name_ru",
        "university_az",
        "university_en",
        "university_ru",
        "review_az",
        "review_en",
        "review_ru",
    ]
    list_editable = ["is_active", "order"]
    ordering = ["order", "-created_at"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "image",
                    "rating",
                    "is_active",
                    "order",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "student_name_az",
                    "university_az",
                    "review_az",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": (
                    "student_name_en",
                    "university_en",
                    "review_en",
                ),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": (
                    "student_name_ru",
                    "university_ru",
                    "review_ru",
                ),
                "classes": ["tab"],
            },
        ),
    )

    def rating_display(self, obj):
        """Reytinqi ulduzlarla göstər"""
        return format_html(
            '<span style="font-size: 18px;">{}</span>',
            obj.rating_stars,
        )

    rating_display.short_description = "Reytinq"

    def image_preview(self, obj):
        """Şəkil önizləməsi"""
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 50%;" />',
                obj.image.url,
            )
        return "Şəkil yoxdur"

    image_preview.short_description = "Şəkil"


@admin.register(Announcement)
class AnnouncementAdmin(ModelAdmin):
    list_display = [
        "title_az",
        "published_date",
        "is_published",
        "image_preview",
        "created_at",
    ]
    list_filter = ["is_published", "published_date", "created_at"]
    search_fields = [
        "title_az",
        "title_en",
        "title_ru",
        "description_az",
        "description_en",
        "description_ru",
    ]
    list_editable = ["is_published"]
    ordering = ["-published_date", "-created_at"]
    date_hierarchy = "published_date"

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "image",
                    "published_date",
                    "published_time",
                    "is_published",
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
                ),
                "classes": ["tab"],
            },
        ),
    )

    def image_preview(self, obj):
        """Şəkil önizləməsi"""
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="50" style="object-fit: cover; border-radius: 4px;" />',
                obj.image.url,
            )
        return "Şəkil yoxdur"

    image_preview.short_description = "Şəkil"
