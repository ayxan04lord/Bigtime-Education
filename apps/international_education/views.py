from django.shortcuts import render, get_object_or_404
from .models import (
    Country,
    University,
    UniversityType,
    AusbildungCategory,
    AusbildungProgram,
)
from apps.core.templatetags.multilingual_tags import add_locative_suffix
from apps.core.utils import get_current_language_code
from apps.core.models import Translation


def country_detail(request, country_slug):
    """Ölkə səhifəsi - dövlət/özəl seçimi"""

    # Cari dili əldə et
    current_language = get_current_language_code()

    # Ölkəni tap
    country = get_object_or_404(Country, slug_az=country_slug, is_active=True)

    # Universitet növlərini tap
    state_type = UniversityType.objects.filter(name="state").first()
    private_type = UniversityType.objects.filter(name="private").first()

    # Bu ölkədəki universitetlərin sayını hesabla
    state_count = (
        University.objects.filter(
            country=country, university_type=state_type, is_active=True
        ).count()
        if state_type
        else 0
    )

    private_count = (
        University.objects.filter(
            country=country, university_type=private_type, is_active=True
        ).count()
        if private_type
        else 0
    )

    # Ölkə adına düzgün yerlik hal şəkilçisi əlavə et
    country_with_suffix = add_locative_suffix(country.name_az)

    # Ölkə adını cari dilə görə əldə et
    country_name = (
        country.name_az
        if current_language == "az"
        else (country.name_en if current_language == "en" else country.name_ru)
    )

    context = {
        "page_title": f"{country_name} {Translation.get_translation('breadcrumb_universities', current_language, 'Universitetləri')}",
        "country": country,
        "country_name": country.name_az,
        "country_flag_url": (
            f"https://flagcdn.com/w580/{country.flag_emoji}.png"
            if country.flag_emoji
            else "https://flagpedia.net/data/flags/w580/un.png"
        ),
        "country_flag_code": country.flag_emoji or "un",
        "country_description": country.description_az
        or f"{country_with_suffix} beynəlxalq təhsil imkanları",
        "country_slug": country_slug,
        "state_count": state_count,
        "private_count": private_count,
        "meta_description": country.get_meta_description()
        or f"{country_with_suffix} təhsil - dövlət və özəl universitetlər, qəbul şərtləri və təhsil imkanları haqqında ətraflı məlumat.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_international_education",
                    current_language,
                    "Beynəlxalq Təhsil",
                ),
                "url": None,
            },
            {
                "title": (
                    country.name_az
                    if current_language == "az"
                    else (
                        country.name_en if current_language == "en" else country.name_ru
                    )
                ),
                "url": None,
            },
        ],
    }
    return render(request, "pages/international_education/country_detail.html", context)


def university_list(request, country_slug, university_type):
    """Universitet siyahısı (dövlət və ya özəl)"""

    # Cari dili əldə et
    current_language = get_current_language_code()

    # Ölkəni tap
    country = get_object_or_404(Country, slug_az=country_slug, is_active=True)

    # Universitet növünü təyin et
    if university_type == "dovlet":
        type_key = "university_type_state"
        uni_type = get_object_or_404(UniversityType, name="state")
    elif university_type == "ozel":
        type_key = "university_type_private"
        uni_type = get_object_or_404(UniversityType, name="private")
    else:
        return render(request, "404.html", status=404)

    # Tərcümə edilmiş növ adını əldə et
    type_display = Translation.get_translation(
        type_key, current_language, "Dövlət" if university_type == "dovlet" else "Özəl"
    )

    # Bu ölkə və növdəki universitetləri tap
    universities = University.objects.filter(
        country=country, university_type=uni_type, is_active=True
    ).order_by("name_az")

    # Ölkə adına düzgün yerlik hal şəkilçisi əlavə et
    country_with_suffix = add_locative_suffix(country.name_az)

    # Ölkə adını cari dilə görə əldə et
    country_name = (
        country.name_az
        if current_language == "az"
        else (country.name_en if current_language == "en" else country.name_ru)
    )

    context = {
        "page_title": f"{country_name} {type_display} {Translation.get_translation('breadcrumb_universities', current_language, 'Universitetləri')}",
        "country": country,
        "country_name": country.name_az,
        "country_slug": country_slug,
        "universities": universities,
        "university_type": type_display,
        "university_type_slug": university_type,
        "meta_description": f"{country_with_suffix} {type_display.lower()} universitetlər siyahısı və ətraflı məlumatlar.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_international_education",
                    current_language,
                    "Beynəlxalq Təhsil",
                ),
                "url": None,
            },
            {
                "title": (
                    country.name_az
                    if current_language == "az"
                    else (
                        country.name_en if current_language == "en" else country.name_ru
                    )
                ),
                "url": f"/beynelxalq-tehsil/{country_slug}/",
            },
            {
                "title": f"{type_display} {Translation.get_translation('breadcrumb_universities', current_language, 'Universitetləri')}",
                "url": None,
            },
        ],
    }
    return render(
        request, "pages/international_education/university_list.html", context
    )


def university_detail(request, country_slug, university_slug):
    """Universitet detay səhifəsi"""

    # Cari dili əldə et
    current_language = get_current_language_code()

    # Ölkəni tap
    country = get_object_or_404(Country, slug_az=country_slug, is_active=True)

    # Universiteti tap
    university = get_object_or_404(
        University, country=country, slug_az=university_slug, is_active=True
    )

    # Ölkə adına düzgün yerlik hal şəkilçisi əlavə et
    country_with_suffix = add_locative_suffix(country.name_az)

    # Universitet adını cari dilə görə əldə et
    university_name = (
        university.name_az
        if current_language == "az"
        else (university.name_en if current_language == "en" else university.name_ru)
    )

    context = {
        "page_title": university_name,
        "country": country,
        "country_name": country.name_az,
        "country_slug": country_slug,
        "university": university,
        "university_name": university.name_az,
        "university_slug": university_slug,
        "university_type": (
            str(university.university_type) if university.university_type else "—"
        ),
        "meta_title": university.get_meta_title(),
        "meta_description": university.get_meta_description()
        or f"{university.name_az} - {country_with_suffix} təhsil.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_international_education",
                    current_language,
                    "Beynəlxalq Təhsil",
                ),
                "url": None,
            },
            {
                "title": (
                    country.name_az
                    if current_language == "az"
                    else (
                        country.name_en if current_language == "en" else country.name_ru
                    )
                ),
                "url": f"/beynelxalq-tehsil/{country_slug}/",
            },
            {
                "title": (
                    university.name_az
                    if current_language == "az"
                    else (
                        university.name_en
                        if current_language == "en"
                        else university.name_ru
                    )
                ),
                "url": None,
            },
        ],
    }
    return render(
        request, "pages/international_education/university_detail.html", context
    )


"""
def ausbildung_germany(request):
    # Almaniyada Ausbildung səhifəsi - Dinamik

    # Əsas məlumat
    germany_info = AusbildungGermanyInfo.objects.filter(is_active=True).first()

    # Üstünlüklər
    advantages = AusbildungAdvantage.objects.filter(is_active=True).order_by(
        "order", "title_az"
    )

    # Tələblər
    requirements = AusbildungRequirement.objects.filter(is_active=True).order_by(
        "order", "title_az"
    )

    # Sənədlər
    documents = AusbildungDocument.objects.filter(is_active=True).order_by(
        "order", "title_az"
    )

    context = {
        "page_title": "Almaniyada Ausbildung",
        "meta_description": "Almaniyada Ausbildung proqramları haqqında ətraflı məlumat. Dual təhsil sistemi, qəbul şərtləri və tələb olunan sənədlər.",
        "breadcrumb_items": [
            {"title": "Beynəlxalq Təhsil", "url": None},
            {"title": "Almaniyada Ausbildung", "url": None},
        ],
        "germany_info": germany_info,
        "advantages": advantages,
        "requirements": requirements,
        "documents": documents,
    }
    return render(
        request, "pages/international_education/ausbildung_germany.html", context
    )
"""


def ausbildung_programs(request):
    """Ausbildung Proqramları səhifəsi - Dinamik"""

    # Cari dili əldə et
    current_language = get_current_language_code()

    # Aktiv kateqoriyaları əldə et
    categories = AusbildungCategory.objects.filter(is_active=True).order_by(
        "order", "name_az"
    )

    # Aktiv proqramları əldə et
    programs = (
        AusbildungProgram.objects.filter(is_active=True)
        .select_related("category")
        .order_by("category__order", "order", "title_az")
    )

    context = {
        "page_title": Translation.get_translation(
            "page_title_ausbildung_programs", current_language, "Ausbildung Proqramları"
        ),
        "meta_description": "Almaniyada mövcud olan Ausbildung proqramları. Müxtəlif sahələrdə peşəkar təhsil imkanları və aylıq gəlir məlumatları.",
        "breadcrumb_items": [
            {
                "title": Translation.get_translation(
                    "breadcrumb_international_education",
                    current_language,
                    "Beynəlxalq Təhsil",
                ),
                "url": None,
            },
            {
                "title": Translation.get_translation(
                    "breadcrumb_ausbildung", current_language, "Ausbildung Proqramları"
                ),
                "url": None,
            },
        ],
        "categories": categories,
        "programs": programs,
        "current_language": current_language,
    }
    return render(
        request, "pages/international_education/ausbildung_programs.html", context
    )
