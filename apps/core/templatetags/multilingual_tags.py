"""
Çoxdilli dəstək üçün template tag-ları
"""

from django import template
from django.urls import reverse
from django.utils.translation import get_language
from apps.core.utils import get_localized_field, get_current_language_code

register = template.Library()


@register.filter
def get_field_by_language(obj, field_name):
    """
    Obyektin müəyyən field-ini cari dildə qaytarır

    Istifadə: {{ university|get_field_by_language:"name" }}
    """
    current_language = get_current_language_code()
    return get_localized_field(obj, field_name, current_language)


@register.filter
def get_field_by_specific_language(obj, field_and_language):
    """
    Obyektin müəyyən field-ini müəyyən dildə qaytarır

    Istifadə: {{ university|get_field_by_specific_language:"name,en" }}
    """
    try:
        field_name, language = field_and_language.split(",")
        return get_localized_field(obj, field_name.strip(), language.strip())
    except (ValueError, AttributeError):
        return ""


@register.filter
def localize(obj, field_name):
    """
    Qısa filter - cari dilə görə field qaytarır

    Istifadə: {{ object|localize:"name" }}
    """
    current_language = get_current_language_code()
    return get_localized_field(obj, field_name, current_language)


@register.filter
def add_locative_suffix(word):
    """
    Azərbaycan dilində yerlik halı şəkilçisi (-da/-də) əlavə edir

    Qaydalar:
    - Sözün son səsi a, ı, o, u olarsa -> -da
    - Sözün son səsi ə, e, i, ö, ü olarsa -> -də

    Istifadə: {{ country.name_az|add_locative_suffix }}
    """
    if not word:
        return word

    word = str(word).strip()
    if not word:
        return word

    # Son hərfi al
    last_char = word[-1].lower()

    # Qalın saitlər (a, ı, o, u) -> -da
    if last_char in ["a", "ı", "o", "u"]:
        return f"{word}da"
    # İncə saitlər (ə, e, i, ö, ü) -> -də
    elif last_char in ["ə", "e", "i", "ö", "ü"]:
        return f"{word}də"
    # Samit hərflə bitərsə, sözün içindəki saitlərə bax
    else:
        # Sözün içindəki saitləri tap
        vowels_in_word = []
        for char in word.lower():
            if char in ["a", "ı", "o", "u", "ə", "e", "i", "ö", "ü"]:
                vowels_in_word.append(char)

        if vowels_in_word:
            # Son saitə bax
            last_vowel = vowels_in_word[-1]
            if last_vowel in ["a", "ı", "o", "u"]:
                return f"{word}da"
            else:
                return f"{word}də"
        else:
            # Sait yoxdursa default -da
            return f"{word}da"


@register.simple_tag
def get_current_language():
    """
    Cari dil kodunu qaytarır

    Istifadə: {% get_current_language as current_lang %}
    """
    return get_current_language_code()


@register.simple_tag(takes_context=True)
def language_url(context, language_code):
    """
    Cari səhifənin müəyyən dildəki URL-ini qaytarır

    Istifadə: {% language_url "en" %}
    """
    request = context.get("request")
    if not request:
        return "#"

    # Cari URL-i əldə et
    current_url = request.get_full_path()

    # Query parametrlərini ayır
    if "?" in current_url:
        path, query = current_url.split("?", 1)
        # Lang parametrini yenilə və ya əlavə et
        query_params = []
        for param in query.split("&"):
            if not param.startswith("lang="):
                query_params.append(param)
        query_params.append(f"lang={language_code}")
        return f"{path}?{'&'.join(query_params)}"
    else:
        return f"{current_url}?lang={language_code}"


@register.simple_tag
def country_url(country):
    """
    Ölkə üçün cari dilə uyğun URL yaradır

    Istifadə: {% country_url country %}
    """
    current_lang = get_current_language_code()

    if current_lang == "en" and country.slug_en:
        slug = country.slug_en
    elif current_lang == "ru" and country.slug_ru:
        slug = country.slug_ru
    else:
        slug = country.slug_az

    return reverse(
        "international_education:country_detail", kwargs={"country_slug": slug}
    )


@register.inclusion_tag("includes/language_switcher.html", takes_context=True)
def language_switcher(context):
    """
    Dil dəyişdirmə komponenti

    Istifadə: {% language_switcher %}
    """
    request = context.get("request")
    current_language = get_current_language_code()

    languages = [
        {"code": "az", "name": "AZ", "full_name": "Azərbaycan"},
        {"code": "en", "name": "EN", "full_name": "English"},
        {"code": "ru", "name": "RU", "full_name": "Русский"},
    ]

    return {
        "languages": languages,
        "current_language": current_language,
        "request": request,
    }
