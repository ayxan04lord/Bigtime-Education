from django.shortcuts import render, get_object_or_404
from apps.international_education.models import Country
from .models import VisaInfo
from apps.core.utils import get_current_language_code
from apps.core.models import Translation


def visa_list(request):
    """Viza ölkələrinin siyahısı"""
    current_language = get_current_language_code()

    # Viza məlumatı olan ölkələri gətir
    countries_with_visa = Country.objects.filter(
        visa_info__is_active=True, is_active=True
    ).select_related("visa_info")

    context = {
        "page_title": Translation.get_translation(
            "page_title_visa_documents", current_language, "Viza və Sənədləşmə"
        ),
        "meta_description": "Müxtəlif ölkələr üçün viza məlumatları və sənədləşmə prosedurları. Viza almaq üçün lazımi sənədlər və addımlar.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_visa_documents", current_language, "Viza və Sənədləşmə"
                ),
                "url": None,
            }
        ],
        "countries": countries_with_visa,
    }
    return render(request, "pages/visa_documents/index.html", context)


def visa_detail(request, country_slug):
    """Müəyyən ölkənin viza məlumatları"""
    current_language = get_current_language_code()

    # Ölkəni tap
    country = get_object_or_404(Country, slug_az=country_slug, is_active=True)

    # Viza məlumatını tap
    visa_info = get_object_or_404(VisaInfo, country=country, is_active=True)

    # Ölkə adını cari dilə görə əldə et
    country_name = (
        country.name_az
        if current_language == "az"
        else (country.name_en if current_language == "en" else country.name_ru)
    )

    # Viza sözünü tərcümə et
    visa_word = Translation.get_translation("word_visa", current_language, "Vizası")

    context = {
        "page_title": f"{country_name} {visa_word}",
        "meta_description": visa_info.get_meta_description()
        or f"{country_name} üçün viza məlumatları və sənədləşmə prosedurları.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_visa_documents", current_language, "Viza və Sənədləşmə"
                ),
                "url": "/viza/",
            },
            {"title": f"{country_name} {visa_word}", "url": None},
        ],
        "country": country,
        "visa_info": visa_info,
    }
    return render(request, "pages/visa_documents/detail.html", context)
