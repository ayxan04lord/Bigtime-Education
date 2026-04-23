from django import template
from django.utils.translation import get_language
from apps.core.models import Translation

register = template.Library()


@register.simple_tag
def trans(key, default=""):
    """
    Tərcümə açarına görə mətni qaytarır

    Istifadə:
    {% trans 'home_title' %}
    {% trans 'contact_phone' 'Telefon' %}
    """
    current_language = get_language()

    # Dil kodunu düzəlt (django 'az' əvəzinə 'az-az' qaytara bilər)
    if current_language:
        language_code = current_language.split("-")[0]
    else:
        language_code = "az"

    return Translation.get_translation(key, language_code, default)


@register.simple_tag
def trans_az(key, default=""):
    """Azərbaycan dilində tərcümə"""
    return Translation.get_translation(key, "az", default)


@register.simple_tag
def trans_en(key, default=""):
    """İngilis dilində tərcümə"""
    return Translation.get_translation(key, "en", default)


@register.simple_tag
def trans_ru(key, default=""):
    """Rus dilində tərcümə"""
    return Translation.get_translation(key, "ru", default)


@register.inclusion_tag("core/translation_debug.html")
def translation_debug():
    """Debug üçün - bütün tərcümələri göstərir"""
    translations = Translation.objects.filter(is_active=True).order_by(
        "category", "key"
    )
    return {"translations": translations}


@register.filter
def get_translation(key, language="az"):
    """Filter olaraq istifadə üçün"""
    return Translation.get_translation(key, language, key)
