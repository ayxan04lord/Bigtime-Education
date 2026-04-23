from django.contrib import admin
from django.contrib.auth.models import Group, User, Permission
from django.contrib.auth.admin import GroupAdmin, UserAdmin as BaseUserAdmin
from django.db import models
from django import forms
from unfold.admin import ModelAdmin
from tinymce.widgets import TinyMCE
from django.utils.html import format_html
from django.shortcuts import render, redirect
from django.contrib import messages
from django.urls import path, reverse
from django.http import JsonResponse
from django.contrib.contenttypes.models import ContentType

from .models import SiteSettings, SEOSettings, SocialNetwork, Translation
from .permissions import PermissionManager


@admin.register(Translation)
class TranslationAdmin(ModelAdmin):
    list_display = [
        "key",
        "category",
        "text_az_preview",
        "text_en_preview",
        "text_ru_preview",
        "is_active",
    ]
    list_filter = ["category", "is_active"]
    search_fields = ["key", "text_az", "text_en", "text_ru", "description"]
    list_editable = ["is_active"]
    ordering = ["category", "key"]
    list_per_page = 50  # Səhifə başına 50 qeyd göstər

    # Axtarış üçün əlavə konfiqurasiya
    search_help_text = "Açar, tərcümə mətnləri və ya təsvir üzrə axtarış edin"

    fieldsets = (
        (
            "Əsas Məlumatlar",
            {"fields": ("key", "category", "description", "is_active")},
        ),
        (
            "Tərcümələr",
            {
                "fields": ("text_az", "text_en", "text_ru"),
                "description": "Hər dil üçün tərcüməni daxil edin",
            },
        ),
    )

    def get_search_results(self, request, queryset, search_term):
        """Axtarış nəticələrini yaxşılaşdır"""
        queryset, may_have_duplicates = super().get_search_results(
            request, queryset, search_term
        )

        # Əgər axtarış nəticəsi yoxdursa və ya az nəticə varsa, daha geniş axtarış et
        if queryset.count() < 5 and search_term:
            # Hissəvi uyğunluq üçün icontains istifadə et
            from django.db.models import Q

            additional_results = self.model.objects.filter(
                Q(key__icontains=search_term)
                | Q(text_az__icontains=search_term)
                | Q(text_en__icontains=search_term)
                | Q(text_ru__icontains=search_term)
                | Q(description__icontains=search_term)
            ).exclude(
                id__in=(
                    queryset.values_list("id", flat=True) if queryset.exists() else []
                )
            )

            # Nəticələri birləşdir
            if queryset.exists():
                queryset = queryset.union(additional_results)
            else:
                queryset = additional_results

        return queryset, may_have_duplicates

    def changelist_view(self, request, extra_context=None):
        """Admin siyahı görünüşünü yaxşılaşdır"""
        extra_context = extra_context or {}
        extra_context["title"] = "Tərcümələr"

        # AJAX axtarış üçün
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            # AJAX sorğusu üçün sadə HTML qaytarır
            return super().changelist_view(request, extra_context=extra_context)

        return super().changelist_view(request, extra_context=extra_context)

    actions = ["activate_translations", "deactivate_translations"]

    def activate_translations(self, request, queryset):
        """Seçilmiş tərcümələri aktivləşdir"""
        updated = queryset.update(is_active=True)
        self.message_user(request, f"{updated} tərcümə aktivləşdirildi.")

    activate_translations.short_description = "Seçilmiş tərcümələri aktivləşdir"

    def deactivate_translations(self, request, queryset):
        """Seçilmiş tərcümələri deaktivləşdir"""
        updated = queryset.update(is_active=False)
        self.message_user(request, f"{updated} tərcümə deaktivləşdirildi.")

    deactivate_translations.short_description = "Seçilmiş tərcümələri deaktivləşdir"

    def text_az_preview(self, obj):
        """Azərbaycan dilindəki mətni qısaldılmış şəkildə göstər"""
        if not obj.text_az:
            return format_html('<span style="color: #999;">Boş</span>')
        if len(obj.text_az) > 50:
            return f"{obj.text_az[:47]}..."
        return obj.text_az

    text_az_preview.short_description = "Azərbaycan dili"

    def text_en_preview(self, obj):
        """İngilis dilindəki mətni qısaldılmış şəkildə göstər"""
        if not obj.text_en:
            return format_html('<span style="color: #999;">Boş</span>')
        if len(obj.text_en) > 50:
            return f"{obj.text_en[:47]}..."
        return obj.text_en

    text_en_preview.short_description = "İngilis dili"

    def text_ru_preview(self, obj):
        """Rus dilindəki mətni qısaldılmış şəkildə göstər"""
        if not obj.text_ru:
            return format_html('<span style="color: #999;">Boş</span>')
        if len(obj.text_ru) > 50:
            return f"{obj.text_ru[:47]}..."
        return obj.text_ru

    text_ru_preview.short_description = "Rus dili"


@admin.register(SocialNetwork)
class SocialNetworkAdmin(ModelAdmin):
    list_display = ["icon_preview", "platform", "url_preview", "is_active", "order"]
    list_filter = ["is_active", "platform"]
    search_fields = ["platform", "url"]
    list_editable = ["is_active", "order"]
    ordering = ["order", "platform"]

    fieldsets = (
        (
            "Sosial Şəbəkə Məlumatları",
            {
                "fields": ("platform", "url", "is_active", "order"),
                "description": "Sosial şəbəkə platformunu seçin və linkini daxil edin",
            },
        ),
    )

    def icon_preview(self, obj):
        """İkonu admin paneldə göstər"""
        return format_html(
            '<i class="{}" style="font-size: 18px; color: {}; width: 20px;"></i>',
            obj.icon_class,
            obj.text_color_class.split()[0]
            .replace("text-", "#")
            .replace("blue-600", "2563eb")
            .replace("pink-600", "db2777")
            .replace("black", "000000")
            .replace("red-600", "dc2626")
            .replace("green-600", "16a34a")
            .replace("gray-800", "1f2937"),
        )

    icon_preview.short_description = "İkon"

    def url_preview(self, obj):
        """URL-i qısaldılmış şəkildə göstər"""
        if len(obj.url) > 50:
            return f"{obj.url[:47]}..."
        return obj.url

    url_preview.short_description = "Link"

    class Media:
        css = {
            "all": (
                "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css",
            )
        }


@admin.register(SiteSettings)
class SiteSettingsAdmin(ModelAdmin):
    def has_add_permission(self, request):
        # Yalnız bir SiteSettings obyekti ola bilər
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        # SiteSettings obyektini silmək olmaz
        return False

    formfield_overrides = {
        models.TextField: {"widget": TinyMCE()},
    }

    fieldsets = (
        (
            "Əlaqə məlumatları",
            {
                "fields": (
                    "phone_primary",
                    "phone_secondary",
                    "email_primary",
                    "email_secondary",
                )
            },
        ),
        ("Ünvan məlumatları", {"fields": ("address", "city", "country")}),
        (
            "İş saatları",
            {"fields": ("working_hours_weekdays", "working_hours_weekend")},
        ),
        (
            "Xəritə məlumatları",
            {"fields": ("map_embed_code",)},
        ),
        (
            "Sayt məlumatları",
            {
                "fields": (
                    "site_name",
                    "site_description",
                    "logo",
                    "logo_white",
                    "footer_description",
                    "favicon",
                )
            },
        ),
    )


class SEOSettingsAdminForm(forms.ModelForm):
    """SEO Settings formu - Seçici widget-lər"""

    class Meta:
        model = SEOSettings
        fields = "__all__"


@admin.register(SEOSettings)
class SEOSettingsAdmin(ModelAdmin):
    form = SEOSettingsAdminForm

    # TinyMCE yalnız description field-ləri üçün
    def formfield_for_dbfield(self, db_field, request, **kwargs):
        # Keywords və robots_txt üçün TinyMCE istifadə etmə

        # Description field-ləri üçün TinyMCE istifadə et
        if isinstance(db_field, models.TextField) and "description" in db_field.name:
            kwargs["widget"] = TinyMCE(attrs={"cols": 80, "rows": 6})

        return super().formfield_for_dbfield(db_field, request, **kwargs)

    list_display = [
        "page",
        "title",
        "is_active",
        "enable_sitemap",
        "updated_at",
    ]
    list_filter = ["is_active", "enable_sitemap", "og_type", "twitter_card"]
    search_fields = ["page", "title", "description", "keywords"]
    list_editable = ["is_active"]
    ordering = ["page"]

    fieldsets = (
        (
            "Səhifə Seçimi",
            {
                "fields": ("page", "is_active"),
            },
        ),
        (
            "Əsas SEO",
            {
                "fields": (
                    "title",
                    "description",
                    "keywords",
                ),
                "description": "Axtarış motorları üçün əsas məlumatlar",
            },
        ),
        (
            "Open Graph (Facebook, LinkedIn)",
            {
                "fields": (
                    "og_title",
                    "og_description",
                    "og_image",
                    "og_type",
                ),
                "classes": ["collapse"],
                "description": "Sosial şəbəkələrdə paylaşım üçün",
            },
        ),
        (
            "Twitter Card",
            {
                "fields": (
                    "twitter_card",
                    "twitter_site",
                    "twitter_creator",
                ),
                "classes": ["collapse"],
            },
        ),
        (
            "Google Xidmətləri",
            {
                "fields": (
                    "google_analytics_id",
                    "google_tag_manager_id",
                    "google_search_console_verification",
                ),
                "classes": ["collapse"],
            },
        ),
        (
            "Əlavə Tənzimləmələr",
            {
                "fields": (
                    "robots_txt",
                    "enable_canonical_urls",
                    "enable_sitemap",
                ),
                "classes": ["collapse"],
            },
        ),
    )


# Permission İdarəetmə Sistemi
class PermissionManagementForm(forms.Form):
    """Permission idarəetmə formu"""

    group = forms.ModelChoiceField(
        queryset=Group.objects.all(),
        label="İstifadəçi Qrupu",
        help_text="Permissionları təyin etmək istədiyiniz qrupu seçin",
    )


# Permission Management Functions
def create_content_manager_view(request):
    """Kontent Menecer yaradır"""
    if request.method == "POST":
        try:
            # Kontent Menecer qrupunu yarat
            group = PermissionManager.create_content_manager_group()

            # Default permissionları təyin et
            PermissionManager.setup_default_content_manager_permissions()

            # Kontent Menecer istifadəçisini yarat
            user = PermissionManager.create_content_manager_user()

            messages.success(
                request,
                f"✅ Kontent Menecer sistemi uğurla quruldu!\n"
                f"İstifadəçi adı: {user.username}\n"
                f"Şifrə: content123\n"
                f"Email: {user.email}",
            )

        except Exception as e:
            messages.error(request, f"Xəta baş verdi: {str(e)}")

    return redirect("admin:auth_group_changelist")


# URL patterns for additional functionality
from django.urls import path


def get_admin_urls():
    """Additional admin URLs"""
    return [
        path(
            "create-content-manager/",
            create_content_manager_view,
            name="core_create_content_manager",
        ),
    ]


# Custom Group Admin
class CustomGroupAdmin(GroupAdmin):
    """Genişləndirilmiş Group Admin"""

    list_display = ["name", "user_count", "permission_count"]
    search_fields = ["name"]

    def user_count(self, obj):
        """Qrupdakı istifadəçi sayı"""
        return obj.user_set.count()

    user_count.short_description = "İstifadəçi sayı"

    def permission_count(self, obj):
        """Qrupdakı permission sayı"""
        return obj.permissions.count()

    permission_count.short_description = "Permission sayı"

    def change_view(self, request, object_id, form_url="", extra_context=None):
        """Group change view-ə permission data əlavə edir"""
        extra_context = extra_context or {}

        if object_id:
            try:
                group = Group.objects.get(pk=object_id)

                # Bütün permissionları al
                all_permissions = PermissionManager.get_all_permissions()

                # Qrupun mövcud permissionlarını al
                group_permission_ids = list(
                    group.permissions.values_list("id", flat=True)
                )

                # JavaScript üçün JSON format
                import json

                extra_context["permission_data"] = json.dumps(all_permissions)
                extra_context["group_permissions"] = json.dumps(group_permission_ids)

            except Group.DoesNotExist:
                pass

        return super().change_view(request, object_id, form_url, extra_context)


# Custom User Admin
class CustomUserAdmin(BaseUserAdmin):
    """Genişləndirilmiş User Admin"""

    list_display = [
        "username",
        "email",
        "first_name",
        "last_name",
        "is_staff",
        "is_active",
        "group_list",
    ]
    list_filter = ["is_staff", "is_superuser", "is_active", "groups"]

    def group_list(self, obj):
        """İstifadəçinin qrupları"""
        groups = obj.groups.all()
        if groups:
            return ", ".join([group.name for group in groups])
        return "Qrup yoxdur"

    group_list.short_description = "Qruplar"


# Role Admin
from .models import Role


class RoleAdmin(CustomGroupAdmin):
    """Role Admin - Group-un proxy modeli üçün"""

    change_form_template = "admin/core/role/change_form.html"

    # Default permissions field-ini gizlə
    exclude = ("permissions",)

    # Yalnız name field-ini göstər
    fields = ("name",)

    def change_view(self, request, object_id, form_url="", extra_context=None):
        """Role change view-ə permission data əlavə edir"""
        extra_context = extra_context or {}

        if object_id:
            try:
                role = Role.objects.get(pk=object_id)

                # Bütün permissionları al
                all_permissions = PermissionManager.get_all_permissions()

                # Rolun mövcud permissionlarını al
                role_permission_ids = list(
                    role.permissions.values_list("id", flat=True)
                )

                # JavaScript üçün JSON format
                import json

                extra_context["permission_data"] = json.dumps(all_permissions)
                extra_context["group_permissions"] = json.dumps(role_permission_ids)

            except Role.DoesNotExist:
                pass

        return super().change_view(request, object_id, form_url, extra_context)

    def save_model(self, request, obj, form, change):
        """Model saxlanarkən permission-ları da saxla"""
        super().save_model(request, obj, form, change)

        # POST data-dan permission-ları al
        if "permissions" in request.POST:
            permission_ids = request.POST.getlist("permissions")
            obj.permissions.set(permission_ids)


# Django-nun default Group və User admin-lərini əvəz et
admin.site.unregister(Group)
admin.site.unregister(User)
admin.site.register(Group, CustomGroupAdmin)
admin.site.register(User, CustomUserAdmin)
admin.site.register(Role, RoleAdmin)
