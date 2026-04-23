"""
Django base settings for config project.
"""

from pathlib import Path
from django.templatetags.static import static
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
import os

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent


# Application definition

INSTALLED_APPS = [
    "unfold",  # Unfold admin theme - mütləq birinci olmalıdır
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.sitemaps",  # Sitemap framework
    "tinymce",  # TinyMCE editor
    # Öz app-larımız (ardıcıllıqla)
    "apps.core",  # 1 - Əsas Parametrlər
    "apps.home",  # 2 - Ana səhifə
    "apps.about",  # 3 - Haqqımızda
    "apps.international_education",  # 4 - Beynəlxalq Təhsil
    "apps.contact",  # 5 - Əlaqə
    "apps.work_abroad",  # 6 - Xaricdə İş İmkanları
    "apps.study_aze",  # 7 - Azərbaycanda Təhsil
    "apps.visa_documents",  # 8 - Viza və Sənədləşmə
    "apps.news",  # 9 - Xəbərlər
    "apps.medical_tourism",  # 10 - Tibbi Turizm
    "ai_chat",  # 11 - AI Chat
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "apps.core.middleware.URLLanguageMiddleware",  # URL-dən dil çıxaran middleware
    "apps.core.middleware.LanguageMiddleware",  # Query parametrindən dil alan middleware
    "django.middleware.locale.LocaleMiddleware",  # Çoxdilli dəstək üçün
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "apps.core.middleware_404.Custom404Middleware",  # Custom 404 handler
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "django.template.context_processors.i18n",  # Çoxdilli dəstək
                "apps.core.context_processors.language_context",  # Öz context processor-ımız
                "apps.core.context_processors.translation_context",  # Tərcümələr context processor
                "apps.core.context_processors.seo_context",  # SEO context processor
                "apps.core.context_processors.navigation_context",  # Naviqasiya üçün
                "apps.core.context_processors_admin.admin_dashboard_stats",  # Admin dashboard statistikaları
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = "az"  # Default dil Azərbaycan dili

# Dəstəklənən dillər
LANGUAGES = [
    ("az", "Azərbaycan"),
    ("en", "English"),
    ("ru", "Русский"),
]

# Dil fayllarının yeri
LOCALE_PATHS = [
    BASE_DIR / "locale",
]

TIME_ZONE = "Asia/Baku"

USE_I18N = True
USE_L10N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = "/static/"
STATICFILES_DIRS = [
    BASE_DIR / "static",
]
STATIC_ROOT = BASE_DIR / "staticfiles"

# Media files (User uploaded files)
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# TinyMCE Configuration
TINYMCE_DEFAULT_CONFIG = {
    "height": 500,
    "width": "100%",
    "plugins": [
        "advlist",
        "autolink",
        "lists",
        "link",
        "image",
        "charmap",
        "preview",
        "anchor",
        "searchreplace",
        "visualblocks",
        "code",
        "fullscreen",
        "insertdatetime",
        "media",
        "table",
        "paste",
        "help",
        "wordcount",
    ],
    "toolbar": (
        "undo redo | bold italic underline strikethrough | "
        "fontselect fontsizeselect formatselect | alignleft aligncenter "
        "alignright alignjustify | outdent indent | numlist bullist | "
        "forecolor backcolor removeformat | pagebreak | charmap | "
        "fullscreen preview | image media link | code help"
    ),
    "menubar": "file edit view insert format tools table help",
    "branding": False,
    "images_upload_url": "/tinymce/upload/",
    "automatic_uploads": True,
    "file_picker_types": "image",
    "paste_data_images": True,
    "image_advtab": True,
    "image_caption": True,
    "image_title": True,
    "contextmenu": "link image table",
    "content_style": "body { font-family: Arial, sans-serif; font-size: 14px; line-height: 1.6; }",
    "relative_urls": False,
    "remove_script_host": False,
    "convert_urls": True,
}

# TinyMCE JS URL (lokal versiya istifadə edirik)
TINYMCE_JS_URL = "tinymce/tinymce.min.js"

# TinyMCE Compressor settings
TINYMCE_COMPRESSOR = False


def environment_callback(request):
    """Callback to show environment info"""
    return ["Development", "warning"]  # info, danger, warning, success


def dashboard_callback(request):
    """Callback to show dashboard info with charts"""
    from datetime import timedelta
    from django.utils import timezone
    from django.db.models import Count
    from django.db.models.functions import TruncDate

    try:
        from apps.contact.models import Application
        from apps.study_aze.models import News
        from apps.about.models import Announcement
        from apps.international_education.models import University

        # Son 7 günün müraciətlərini hesabla
        seven_days_ago = timezone.now() - timedelta(days=7)
        applications_by_day = (
            Application.objects.filter(created_at__gte=seven_days_ago)
            .annotate(date=TruncDate("created_at"))
            .values("date")
            .annotate(count=Count("id"))
            .order_by("date")
        )

        # Chart üçün data hazırla
        dates = []
        counts = []
        for i in range(7):
            date = (timezone.now() - timedelta(days=6 - i)).date()
            dates.append(date.strftime("%d.%m"))
            count = next(
                (item["count"] for item in applications_by_day if item["date"] == date),
                0,
            )
            counts.append(count)

        # Xəbər növləri üzrə statistika
        bigtime_news = News.objects.filter(
            news_type="bigtime", is_published=True
        ).count()
        maraqlı_news = News.objects.filter(
            news_type="maraqlı", is_published=True
        ).count()
        partners_news = News.objects.filter(
            news_type="partners", is_published=True
        ).count()
        azerbaijan_news = News.objects.filter(
            news_type="azerbaijan_education", is_published=True
        ).count()

        # Universitetlər üzrə statistika
        active_universities = University.objects.filter(is_active=True).count()
        inactive_universities = University.objects.filter(is_active=False).count()

        return [
            {
                "title": "Son 7 gündə Müraciətlər",
                "metric": sum(counts),
                "footer": f"Ümumi: {Application.objects.count()} müraciət",
                "chart": {
                    "type": "line",
                    "data": {
                        "labels": dates,
                        "datasets": [
                            {
                                "label": "Müraciətlər",
                                "data": counts,
                                "backgroundColor": "rgba(124, 58, 237, 0.1)",
                                "borderColor": "rgba(124, 58, 237, 1)",
                                "borderWidth": 2,
                                "fill": True,
                                "tension": 0.4,
                            }
                        ],
                    },
                    "options": {
                        "responsive": True,
                        "maintainAspectRatio": False,
                        "plugins": {
                            "legend": {
                                "display": False,
                            }
                        },
                        "scales": {
                            "y": {
                                "beginAtZero": True,
                                "ticks": {
                                    "stepSize": 1,
                                },
                            }
                        },
                    },
                },
            },
            {
                "title": "Xəbərlər Növləri",
                "metric": News.objects.filter(is_published=True).count(),
                "footer": f"Ümumi: {News.objects.count()} xəbər",
                "chart": {
                    "type": "doughnut",
                    "data": {
                        "labels": ["Big Time", "Maraqlı", "Partnyorlar", "AZ Təhsil"],
                        "datasets": [
                            {
                                "data": [
                                    bigtime_news,
                                    maraqlı_news,
                                    partners_news,
                                    azerbaijan_news,
                                ],
                                "backgroundColor": [
                                    "rgba(124, 58, 237, 0.8)",
                                    "rgba(59, 130, 246, 0.8)",
                                    "rgba(16, 185, 129, 0.8)",
                                    "rgba(245, 158, 11, 0.8)",
                                ],
                                "borderWidth": 0,
                            }
                        ],
                    },
                    "options": {
                        "responsive": True,
                        "maintainAspectRatio": False,
                        "plugins": {
                            "legend": {
                                "position": "bottom",
                            }
                        },
                    },
                },
            },
            {
                "title": "Universitetlər",
                "metric": University.objects.count(),
                "footer": f"Aktiv: {active_universities} | Deaktiv: {inactive_universities}",
                "chart": {
                    "type": "bar",
                    "data": {
                        "labels": ["Aktiv", "Deaktiv"],
                        "datasets": [
                            {
                                "label": "Universitetlər",
                                "data": [active_universities, inactive_universities],
                                "backgroundColor": [
                                    "rgba(16, 185, 129, 0.8)",
                                    "rgba(239, 68, 68, 0.8)",
                                ],
                                "borderWidth": 0,
                            }
                        ],
                    },
                    "options": {
                        "responsive": True,
                        "maintainAspectRatio": False,
                        "plugins": {
                            "legend": {
                                "display": False,
                            }
                        },
                        "scales": {
                            "y": {
                                "beginAtZero": True,
                                "ticks": {
                                    "stepSize": 1,
                                },
                            }
                        },
                    },
                },
            },
            {
                "title": "Anonslar",
                "metric": Announcement.objects.filter(is_published=True).count(),
                "footer": f"Ümumi: {Announcement.objects.count()} anons",
                "chart": {
                    "type": "polarArea",
                    "data": {
                        "labels": ["Nəşr edilmiş", "Gözləyən"],
                        "datasets": [
                            {
                                "data": [
                                    Announcement.objects.filter(
                                        is_published=True
                                    ).count(),
                                    Announcement.objects.filter(
                                        is_published=False
                                    ).count(),
                                ],
                                "backgroundColor": [
                                    "rgba(124, 58, 237, 0.6)",
                                    "rgba(156, 163, 175, 0.6)",
                                ],
                                "borderWidth": 0,
                            }
                        ],
                    },
                    "options": {
                        "responsive": True,
                        "maintainAspectRatio": False,
                        "plugins": {
                            "legend": {
                                "position": "bottom",
                            }
                        },
                    },
                },
            },
        ]
    except Exception as e:
        # Xəta baş verərsə boş list qaytarır
        return []


# Django Unfold Admin Configuration (v0.76.0)
UNFOLD = {
    "SITE_TITLE": "BIG TIME Education",
    "SITE_HEADER": "BIG TIME Education Admin",
    "SITE_URL": "/",
    "SITE_SYMBOL": "school",
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "ENABLE_THEME_SWITCHER": True,
    "DEFAULT_THEME": "light",
    "DASHBOARD_CALLBACK": dashboard_callback,
    "COLORS": {
        "primary": {
            "50": "250 245 255",
            "100": "243 232 255",
            "200": "233 213 255",
            "300": "196 181 253",
            "400": "147 51 234",
            "500": "124 58 237",
            "600": "109 40 217",
            "700": "91 33 182",
            "800": "76 29 149",
            "900": "59 7 100",
            "950": "35 25 74",
        }
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "title": "Dashboard",
                "separator": True,
                "items": [
                    {
                        "title": "Dashboard",
                        "icon": "dashboard",
                        "link": "/admin/",
                    },
                ],
            },
            {
                "title": "1 - Əsas Parametrlər",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Sayt Parametrləri",
                        "icon": "settings",
                        "link": "/admin/core/sitesettings/",
                    },
                    {
                        "title": "SEO Tənzimləmələri",
                        "icon": "search",
                        "link": "/admin/core/seosettings/",
                    },
                    {
                        "title": "Sosial Şəbəkələr",
                        "icon": "share",
                        "link": "/admin/core/socialnetwork/",
                    },
                    {
                        "title": "Tərcümələr",
                        "icon": "translate",
                        "link": "/admin/core/translation/",
                    },
                ],
            },
            {
                "title": "2 - Ana Səhifə",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Hero",
                        "icon": "image",
                        "link": "/admin/home/herosection/",
                    },
                    {
                        "title": "Sorğular",
                        "icon": "poll",
                        "link": "/admin/home/pollmodel/",
                    },
                    {
                        "title": "Qalereya Şəkilləri",
                        "icon": "photo_library",
                        "link": "/admin/home/galleryimage/",
                    },
                    {
                        "title": "Qalereya Videoları",
                        "icon": "video_library",
                        "link": "/admin/home/galleryvideo/",
                    },
                    {
                        "title": "Tez-tez Verilən Suallar",
                        "icon": "help",
                        "link": "/admin/home/faq/",
                    },
                ],
            },
            {
                "title": "3 - Haqqımızda",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Partnyorlar",
                        "icon": "handshake",
                        "link": "/admin/about/partner/",
                    },
                    {
                        "title": "Uğur Hekayələri",
                        "icon": "star",
                        "link": "/admin/about/successstory/",
                    },
                    {
                        "title": "Tələbə Rəyləri",
                        "icon": "rate_review",
                        "link": "/admin/about/studenttestimonial/",
                    },
                ],
            },
            {
                "title": "4 - Beynəlxalq Təhsil",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Ölkələr",
                        "icon": "public",
                        "link": "/admin/international_education/country/",
                    },
                    {
                        "title": "Universitet Növləri",
                        "icon": "category",
                        "link": "/admin/international_education/universitytype/",
                    },
                    {
                        "title": "Universitetlər",
                        "icon": "school",
                        "link": "/admin/international_education/university/",
                    },
                    {
                        "title": "Universitet Şəkilləri",
                        "icon": "photo_library",
                        "link": "/admin/international_education/universityimage/",
                    },
                ],
            },
            {
                "title": "5 - Ausbildung",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Ausbildung Kateqoriyaları",
                        "icon": "category",
                        "link": "/admin/international_education/ausbildungcategory/",
                    },
                    {
                        "title": "Ausbildung Proqramları",
                        "icon": "list",
                        "link": "/admin/international_education/ausbildungprogram/",
                    },
                ],
            },
            {
                "title": "6 - Xaricdə İş İmkanları",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "İş İmkanları",
                        "icon": "work",
                        "link": "/admin/work_abroad/workabroadinfo/",
                    },
                ],
            },
            {
                "title": "7 - Viza və Sənədləşmə",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Viza Məlumatları",
                        "icon": "description",
                        "link": "/admin/visa_documents/visainfo/",
                    },
                ],
            },
            {
                "title": "8 - Azərbaycanda Təhsil",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Universitet Növləri",
                        "icon": "category",
                        "link": "/admin/study_aze/universitytype/",
                    },
                    {
                        "title": "Universitetlər",
                        "icon": "school",
                        "link": "/admin/study_aze/university/",
                    },
                ],
            },
            {
                "title": "9 - Xəbərlər",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Big Time Xəbərləri",
                        "icon": "newspaper",
                        "link": "/admin/study_aze/news/?news_type=bigtime",
                    },
                    {
                        "title": "Partnyorlar Xəbərləri",
                        "icon": "handshake",
                        "link": "/admin/study_aze/news/?news_type=partners",
                    },
                    {
                        "title": "Azərbaycanda Təhsil Xəbərləri",
                        "icon": "school",
                        "link": "/admin/study_aze/news/?news_type=azerbaijan_education",
                    },
                    {
                        "title": "Maraqlı",
                        "icon": "lightbulb",
                        "link": "/admin/study_aze/news/?news_type=maraqlı",
                    },
                    {
                        "title": "Bütün Xəbərlər",
                        "icon": "article",
                        "link": "/admin/study_aze/news/",
                    },
                ],
            },
            {
                "title": "10 - Tibbi Turizm",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Əsas Məlumat",
                        "icon": "info",
                        "link": "/admin/medical_tourism/medicaltourisminfo/",
                    },
                    {
                        "title": "Ölkələr Məlumatları",
                        "icon": "public",
                        "link": "/admin/medical_tourism/medicaltourismcountryinfo/",
                    },
                    {
                        "title": "Tibbi Xidmətlər",
                        "icon": "medical_services",
                        "link": "/admin/medical_tourism/medicaltourismservice/",
                    },
                    {
                        "title": "Xəstəxanalar",
                        "icon": "local_hospital",
                        "link": "/admin/medical_tourism/medicaltourismhospital/",
                    },
                ],
            },
            {
                "title": "11 - Təsdiqləmə və Səlahiyyət",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "İstifadəçilər",
                        "icon": "person",
                        "link": "/admin/auth/user/",
                    },
                    {
                        "title": "Rollar",
                        "icon": "security",
                        "link": "/admin/core/role/",
                    },
                ],
            },
        ],
    },
}
