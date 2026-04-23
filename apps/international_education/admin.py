from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import action
from tinymce.widgets import TinyMCE
from django import forms
from django.utils.html import format_html
from .models import (
    Country,
    UniversityType,
    University,
    UniversityImage,
    AusbildungCategory,
    AusbildungProgram,
)


class CountryAdminForm(forms.ModelForm):
    """Country formu - TinyMCE ilə"""

    class Meta:
        model = Country
        fields = "__all__"
        widgets = {
            "description_az": TinyMCE(attrs={"cols": 80, "rows": 30}),
            "description_en": TinyMCE(attrs={"cols": 80, "rows": 30}),
            "description_ru": TinyMCE(attrs={"cols": 80, "rows": 30}),
            "flag_emoji": forms.Select(
                attrs={"class": "flag-select", "style": "font-size: 24px;"}
            ),
        }


class UniversityAdminForm(forms.ModelForm):
    """University formu - TinyMCE ilə"""

    class Meta:
        model = University
        fields = "__all__"
        widgets = {
            "description_az": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "description_en": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "description_ru": TinyMCE(attrs={"cols": 80, "rows": 20}),
            "content_az": TinyMCE(attrs={"cols": 80, "rows": 40}),
            "content_en": TinyMCE(attrs={"cols": 80, "rows": 40}),
            "content_ru": TinyMCE(attrs={"cols": 80, "rows": 40}),
        }


@admin.register(Country)
class CountryAdmin(ModelAdmin):
    form = CountryAdminForm
    list_display = [
        "flag_display",
        "name_az",
        "name_en",
        "name_ru",
        "is_active",
        "created_at",
    ]
    list_filter = ["is_active", "created_at"]
    search_fields = ["name_az", "name_en", "name_ru"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {"fields": ("flag_emoji", "is_active")},
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "name_az",
                    "slug_az",
                    "title_az",
                    "description_az",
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
                    "name_en",
                    "slug_en",
                    "title_en",
                    "description_en",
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
                    "name_ru",
                    "slug_ru",
                    "title_ru",
                    "description_ru",
                    "meta_title_ru",
                    "meta_description_ru",
                ),
                "classes": ["tab"],
            },
        ),
    )

    def get_prepopulated_fields(self, request, obj=None):
        return {
            "slug_az": ("name_az",),
            "slug_en": ("name_en",),
            "slug_ru": ("name_ru",),
        }

    def flag_display(self, obj):
        """Bayrağı şəkil kimi göstər"""
        if obj.flag_emoji:
            return format_html(
                '<img src="https://flagcdn.com/48x36/{}.png" alt="{}" style="border-radius: 4px; box-shadow: 0 2px 4px rgba(0,0,0,0.1);">',
                obj.flag_emoji.lower(),
                obj.name_az or obj.name_en,
            )
        return "-"

    flag_display.short_description = "Bayraqlara"

    class Media:
        js = ("admin/js/flag-preview.js",)


@admin.register(UniversityType)
class UniversityTypeAdmin(ModelAdmin):
    list_display = ["name", "get_name_display"]

    def get_name_display(self, obj):
        return obj.get_name_display()

    get_name_display.short_description = "Növ Adı"


class UniversityImageInline(TabularInline):
    model = UniversityImage
    extra = 1
    fields = ["image", "is_main", "order"]


@admin.register(University)
class UniversityAdmin(ModelAdmin):
    form = UniversityAdminForm
    list_display = [
        "name_az",
        "country",
        "university_type",
        "city_az",
        "is_active",
        "is_featured",
    ]
    list_filter = [
        "country",
        "university_type",
        "is_active",
        "is_featured",
        "created_at",
    ]
    search_fields = ["name_az", "name_en", "name_ru", "city_az", "city_en", "city_ru"]
    inlines = [UniversityImageInline]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "country",
                    "university_type",
                    "founded_year",
                    "official_website",
                    "logo",
                    "is_active",
                    "is_featured",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": (
                    "name_az",
                    "slug_az",
                    "city_az",
                    "description_az",
                    "content_az",
                    "meta_title_az",
                    "meta_description_az",
                ),
                "classes": ["tab"],
                "description": "Universitet adı, şəhər, qısa təsvir və əsas məzmun",
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": (
                    "name_en",
                    "slug_en",
                    "city_en",
                    "description_en",
                    "content_en",
                    "meta_title_en",
                    "meta_description_en",
                ),
                "classes": ["tab"],
                "description": "University name, city, short description and main content",
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": (
                    "name_ru",
                    "slug_ru",
                    "city_ru",
                    "description_ru",
                    "content_ru",
                    "meta_title_ru",
                    "meta_description_ru",
                ),
                "classes": ["tab"],
                "description": "Название университета, город, краткое описание и основной контент",
            },
        ),
    )

    def get_prepopulated_fields(self, request, obj=None):
        return {
            "slug_az": ("name_az",),
            "slug_en": ("name_en",),
            "slug_ru": ("name_ru",),
        }


@admin.register(UniversityImage)
class UniversityImageAdmin(ModelAdmin):
    list_display = ["university", "order", "is_main"]
    list_filter = ["university__country", "is_main"]
    search_fields = [
        "university__name_az",
        "university__name_en",
        "university__name_ru",
    ]


@admin.register(AusbildungCategory)
class AusbildungCategoryAdmin(ModelAdmin):
    list_display = ["name_az", "slug", "color", "order", "is_active"]
    list_filter = ["is_active", "color"]
    search_fields = ["name_az", "name_en", "name_ru"]
    list_editable = ["order", "is_active"]
    prepopulated_fields = {"slug": ("name_az",)}

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {"fields": ("slug", "color", "order", "is_active")},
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


@admin.register(AusbildungProgram)
class AusbildungProgramAdmin(ModelAdmin):
    list_display = ["title_az", "category", "salary_range", "order", "is_active"]
    list_filter = ["category", "is_active"]
    search_fields = ["title_az", "title_en", "title_ru", "description_az"]
    list_editable = ["order", "is_active"]

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {
                "fields": (
                    "category",
                    "monthly_salary_min",
                    "monthly_salary_max",
                    "order",
                    "is_active",
                )
            },
        ),
        (
            "🇦🇿 Azərbaycan",
            {
                "fields": ("title_az", "description_az"),
                "classes": ["tab"],
            },
        ),
        (
            "🇬🇧 English",
            {
                "fields": ("title_en", "description_en"),
                "classes": ["tab"],
            },
        ),
        (
            "🇷🇺 Русский",
            {
                "fields": ("title_ru", "description_ru"),
                "classes": ["tab"],
            },
        ),
    )
