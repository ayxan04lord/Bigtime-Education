from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.contrib.sitemaps.views import sitemap
from django.views.generic import TemplateView
from config.sitemap import sitemaps
from apps.core.admin import create_content_manager_view

# Dildən asılı olmayan URL-lər
urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "admin/create-content-manager/",
        create_content_manager_view,
        name="create_content_manager",
    ),
    path("tinymce/", include("tinymce.urls")),  # TinyMCE URLs
    path("api/", include("ai_chat.urls")),  # API URL-ləri
    path("i18n/", include("django.conf.urls.i18n")),  # Dil dəyişdirmə URL-i
    # SEO URLs
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
    path(
        "robots.txt",
        TemplateView.as_view(template_name="robots.txt", content_type="text/plain"),
    ),
]

# Çoxdilli URL-lər (dil prefiksi ilə)
urlpatterns += i18n_patterns(
    path("", include("apps.home.urls")),
    path("haqqimizda/", include("apps.about.urls")),
    path("xaricde-is/", include("apps.work_abroad.urls")),
    path("viza/", include("apps.visa_documents.urls")),
    path("elaqe/", include("apps.contact.urls")),
    path("azerb-tehsil/", include("apps.study_aze.urls")),
    path("beynelxalq-tehsil/", include("apps.international_education.urls")),
    path("xeberler/", include("apps.news.urls")),
    path("alətlər/", include("apps.core.urls")),
    path("tibbi-turizm/", include("apps.medical_tourism.urls")),
    prefix_default_language=False,  # Default dil üçün prefiks istifadə etmə
)

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Custom error handlers
handler404 = "apps.core.views.custom_404"
handler500 = "apps.core.views.custom_500"
