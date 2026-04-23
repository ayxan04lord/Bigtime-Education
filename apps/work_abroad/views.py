from django.shortcuts import render, get_object_or_404
from apps.international_education.models import Country
from .models import WorkAbroadInfo
from apps.core.templatetags.multilingual_tags import add_locative_suffix
from apps.core.utils import get_current_language_code
from apps.core.models import Translation


def index(request):
    """Xaricdə İş İmkanları əsas səhifəsi"""
    current_language = get_current_language_code()

    context = {
        "page_title": Translation.get_translation(
            "page_title_work_abroad", current_language, "Xaricdə İş İmkanları"
        ),
        "meta_description": "Təhsildən sonra xaricdə iş imkanları və karyera perspektivləri. Mühendislik, tibb, IT və digər sahələrdə iş imkanları.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_work_abroad", current_language, "Xaricdə İş İmkanları"
                ),
                "url": None,
            }
        ],
    }
    return render(request, "pages/work_abroad/index.html", context)


def country_detail(request, country_slug):
    """Ölkəyə görə xaricdə iş məlumatları"""

    # Cari dili əldə et
    current_language = get_current_language_code()

    # Ölkəni tap
    country = get_object_or_404(Country, slug_az=country_slug, is_active=True)

    # Bu ölkəyə aid iş məlumatını tap
    work_info = get_object_or_404(WorkAbroadInfo, country=country, is_active=True)

    # Ölkə adını cari dilə görə əldə et
    country_name = (
        country.name_az
        if current_language == "az"
        else (country.name_en if current_language == "en" else country.name_ru)
    )

    # Ölkə adına düzgün yerlik hal şəkilçisi əlavə et (yalnız Azərbaycan dili üçün)
    if current_language == "az":
        country_with_suffix = add_locative_suffix(country.name_az)
        page_title = f"{country_with_suffix} İş İmkanları"
        breadcrumb_title = f"{country_with_suffix} İş"
    else:
        work_word = Translation.get_translation("word_work", current_language, "İş")
        page_title = f"{country_name} {Translation.get_translation('breadcrumb_work_abroad', current_language, 'İş İmkanları')}"
        breadcrumb_title = f"{country_name} {work_word}"

    context = {
        "page_title": page_title,
        "country": country,
        "work_info": work_info,
        "meta_title": work_info.get_meta_title(),
        "meta_description": work_info.get_meta_description()
        or f"{country_name} iş imkanları və karyera perspektivləri.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_work_abroad", current_language, "Xaricdə İş İmkanları"
                ),
                "url": "/xaricde-is/",
            },
            {"title": breadcrumb_title, "url": None},
        ],
    }
    return render(request, "pages/work_abroad/country_detail.html", context)
