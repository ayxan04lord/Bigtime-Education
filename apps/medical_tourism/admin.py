from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline
from .models import (
    MedicalTourismInfo,
    MedicalTourismInfoImage,
    MedicalTourismCountryInfo,
    MedicalTourismCountryImage,
    MedicalTourismService,
    MedicalTourismHospital,
)


class MedicalTourismInfoImageInline(TabularInline):
    model = MedicalTourismInfoImage
    extra = 1
    fields = ["image", "order"]


@admin.register(MedicalTourismInfo)
class MedicalTourismInfoAdmin(ModelAdmin):
    list_display = ["__str__", "is_active", "updated_at"]
    inlines = [MedicalTourismInfoImageInline]

    fieldsets = (
        ("Azərbaycan dili", {"fields": ("description_az",)}),
        ("English", {"fields": ("description_en",), "classes": ("collapse",)}),
        ("Русский", {"fields": ("description_ru",), "classes": ("collapse",)}),
        ("Parametrlər", {"fields": ("is_active",)}),
    )

    def has_add_permission(self, request):
        # Yalnız 1 record olmasına icazə ver
        if self.model.objects.count() >= 1:
            return False
        return super().has_add_permission(request)


class MedicalTourismCountryImageInline(TabularInline):
    model = MedicalTourismCountryImage
    extra = 1
    fields = ["image", "order"]


@admin.register(MedicalTourismCountryInfo)
class MedicalTourismCountryInfoAdmin(ModelAdmin):
    list_display = ["country", "is_active", "updated_at"]
    list_filter = ["is_active", "country"]
    search_fields = ["country__name_az", "country__name_en", "country__name_ru"]
    inlines = [MedicalTourismCountryImageInline]

    fieldsets = (
        ("Ölkə", {"fields": ("country",)}),
        ("Azərbaycan dili", {"fields": ("description_az",)}),
        ("English", {"fields": ("description_en",), "classes": ("collapse",)}),
        ("Русский", {"fields": ("description_ru",), "classes": ("collapse",)}),
        ("Parametrlər", {"fields": ("is_active",)}),
    )


@admin.register(MedicalTourismService)
class MedicalTourismServiceAdmin(ModelAdmin):
    list_display = [
        "title_az",
        "price_range",
        "duration",
        "is_published",
        "order",
        "created_at",
    ]
    list_filter = ["is_published", "created_at"]
    search_fields = ["title_az", "title_en", "title_ru", "short_description_az"]
    prepopulated_fields = {
        "slug_az": ("title_az",),
        "slug_en": ("title_en",),
        "slug_ru": ("title_ru",),
    }
    list_editable = ["order", "is_published"]

    fieldsets = (
        (
            "Azərbaycan dili",
            {
                "fields": (
                    "title_az",
                    "slug_az",
                    "short_description_az",
                    "description_az",
                )
            },
        ),
        (
            "English",
            {
                "fields": (
                    "title_en",
                    "slug_en",
                    "short_description_en",
                    "description_en",
                ),
                "classes": ("collapse",),
            },
        ),
        (
            "Русский",
            {
                "fields": (
                    "title_ru",
                    "slug_ru",
                    "short_description_ru",
                    "description_ru",
                ),
                "classes": ("collapse",),
            },
        ),
        (
            "Ümumi Məlumatlar",
            {
                "fields": (
                    "image",
                    "icon",
                    "price_range",
                    "duration",
                    "is_published",
                    "order",
                )
            },
        ),
    )


@admin.register(MedicalTourismHospital)
class MedicalTourismHospitalAdmin(ModelAdmin):
    list_display = [
        "name_az",
        "country",
        "phone",
        "is_published",
        "order",
        "created_at",
    ]
    list_filter = ["is_published", "country", "created_at"]
    search_fields = ["name_az", "name_en", "name_ru", "address"]
    prepopulated_fields = {
        "slug_az": ("name_az",),
        "slug_en": ("name_en",),
        "slug_ru": ("name_ru",),
    }
    list_editable = ["order", "is_published"]

    fieldsets = (
        ("Əsas Məlumat", {"fields": ("country",)}),
        ("Azərbaycan dili", {"fields": ("name_az", "slug_az", "description_az")}),
        (
            "English",
            {
                "fields": ("name_en", "slug_en", "description_en"),
                "classes": ("collapse",),
            },
        ),
        (
            "Русский",
            {
                "fields": ("name_ru", "slug_ru", "description_ru"),
                "classes": ("collapse",),
            },
        ),
        (
            "Əlaqə Məlumatları",
            {"fields": ("image", "address", "phone", "email", "website")},
        ),
        ("Parametrlər", {"fields": ("is_published", "order")}),
    )
