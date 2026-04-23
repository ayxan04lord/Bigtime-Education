from django.contrib import admin
from django.utils import timezone
from unfold.admin import ModelAdmin
from .models import Application


@admin.register(Application)
class ApplicationAdmin(ModelAdmin):
    list_display = [
        "full_name",
        "phone",
        "email",
        "status",
        "formatted_created_at",
        "is_recent",
    ]
    list_filter = ["status", "created_at"]
    search_fields = ["full_name", "phone", "email"]
    readonly_fields = ["created_at", "updated_at"]
    list_editable = ["status"]

    fieldsets = (
        ("Əsas Məlumatlar", {"fields": ("full_name", "phone", "email")}),
        ("Status və Tarix", {"fields": ("status", "created_at", "updated_at")}),
        ("Əlavə Məlumatlar", {"fields": ("notes",), "classes": ("collapse",)}),
    )

    def is_recent(self, obj):
        return obj.is_recent

    is_recent.boolean = True
    is_recent.short_description = "Son 24 saat"

    def formatted_created_at(self, obj):
        # Azərbaycan vaxtında göstər
        local_time = timezone.localtime(obj.created_at)
        return local_time.strftime("%d.%m.%Y %H:%M")

    formatted_created_at.short_description = "Yaradılma tarixi"
    formatted_created_at.admin_order_field = "created_at"
