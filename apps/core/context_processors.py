"""
Template context processor-ları
"""

from django.conf import settings
from django.utils.translation import get_language
from .utils import get_current_language_code, get_language_choices
from .models import SEOSettings, Translation


def language_context(request):
    """
    Bütün template-lərə dil məlumatlarını əlavə edir
    """
    # Cari dil - session-dan, URL-dən və ya default
    current_language = (
        getattr(request, "LANGUAGE_CODE", None)
        or request.session.get("django_language", None)
        or get_current_language_code()
    )

    return {
        "LANGUAGES": settings.LANGUAGES,
        "LANGUAGE_CHOICES": get_language_choices(),
        "CURRENT_LANGUAGE": current_language,
        "CURRENT_LANGUAGE_CODE": current_language,
    }


def translation_context(request):
    """
    Tərcümələr konteksti - bütün template-lər üçün
    """
    # Cari dil - session-dan, URL-dən və ya default
    current_language = (
        getattr(request, "LANGUAGE_CODE", None)
        or request.session.get("django_language", None)
        or get_current_language_code()
    )

    # Bütün aktiv tərcümələri əldə et
    translations = Translation.objects.filter(is_active=True)

    # Tərcümələri dict formatında hazırla
    trans_dict = {}
    for translation in translations:
        trans_dict[translation.key] = translation.get_text(current_language)

    return {
        "translations": trans_dict,
        "CURRENT_LANGUAGE_CODE": current_language,
    }


def seo_context(request):
    """
    SEO məlumatlarını template-lərə əlavə edir
    """
    # URL path-ə əsasən səhifə növünü təyin et
    path = request.path.strip("/")

    # Səhifə mapping-i
    page_mapping = {
        "": "home",
        "haqqimizda": "about",
        "elaqe": "contact",
        "azerb-tehsil": "study_aze",
        "azerb-tehsil/universitetler": "study_aze_universities",
        "beynelxalq-tehsil": "international_education",
        "beynelxalq-tehsil/olkeler": "international_education_countries",
        "beynelxalq-tehsil/universitetler": "international_education_universities",
        "xaricde-is": "work_abroad",
        "viza": "visa_documents",
        "tez-tez-verilen-suallar": "faq",
    }

    # Dil prefiksini çıxar
    path_parts = path.split("/")
    if len(path_parts) > 0 and path_parts[0] in ["en", "ru"]:
        path = "/".join(path_parts[1:])

    # Səhifə növünü təyin et
    page_type = page_mapping.get(path, "default")

    # Əgər dəqiq uyğunluq tapılmasa, path-in əvvəlini yoxla
    if page_type == "default":
        for key in page_mapping:
            if key and path.startswith(key):
                page_type = page_mapping[key]
                break

    # SEO settings-i əldə et
    try:
        seo_settings = SEOSettings.objects.filter(
            page=page_type, is_active=True
        ).first()
        if not seo_settings:
            # Default SEO settings-i yoxla
            seo_settings = SEOSettings.objects.filter(
                page="default", is_active=True
            ).first()

        # Əgər cari səhifədə Google xidmətləri yoxdursa, default-dan götür
        if seo_settings and page_type != "default":
            default_seo = SEOSettings.objects.filter(
                page="default", is_active=True
            ).first()
            if default_seo:
                # Google xidmətlərini default-dan götür
                if (
                    not seo_settings.google_analytics_id
                    and default_seo.google_analytics_id
                ):
                    seo_settings.google_analytics_id = default_seo.google_analytics_id
                if (
                    not seo_settings.google_tag_manager_id
                    and default_seo.google_tag_manager_id
                ):
                    seo_settings.google_tag_manager_id = (
                        default_seo.google_tag_manager_id
                    )
                if (
                    not seo_settings.google_search_console_verification
                    and default_seo.google_search_console_verification
                ):
                    seo_settings.google_search_console_verification = (
                        default_seo.google_search_console_verification
                    )
                if not seo_settings.twitter_site and default_seo.twitter_site:
                    seo_settings.twitter_site = default_seo.twitter_site
                if not seo_settings.twitter_creator and default_seo.twitter_creator:
                    seo_settings.twitter_creator = default_seo.twitter_creator

    except SEOSettings.DoesNotExist:
        seo_settings = None

    return {
        "seo_settings": seo_settings,
        "current_page_type": page_type,
    }


def navigation_context(request):
    """
    Naviqasiya üçün lazım olan məlumatları əlavə edir
    """
    from apps.international_education.models import Country
    from apps.core.models import SiteSettings, SocialNetwork

    # Aktiv ölkələri əldə et - visa_info əlaqəsi ilə
    countries = (
        Country.objects.filter(is_active=True)
        .select_related("visa_info")
        .order_by("name_az")
    )

    # Site settings-i əldə et
    try:
        site_settings = SiteSettings.objects.first()
    except SiteSettings.DoesNotExist:
        site_settings = None

    # Aktiv sosial şəbəkələri əldə et
    social_networks = SocialNetwork.objects.filter(is_active=True).order_by(
        "order", "platform"
    )

    return {
        "nav_countries": countries,
        "site_settings": site_settings,
        "social_networks": social_networks,
    }
