"""
Çoxdilli dəstək üçün utility funksiyaları
"""

from django.utils.translation import get_language


def get_localized_field(obj, field_name, language=None):
    """
    Müəyyən dildə field-in dəyərini qaytarır.
    Əgər həmin dildə məlumat yoxdursa, default dil (az) istifadə edir.

    Args:
        obj: Model obyekti
        field_name: Field adı (məs: 'name', 'description')
        language: Dil kodu (az, en, ru). None olarsa cari dil istifadə olunur.

    Returns:
        str: Müəyyən dildə field dəyəri
    """
    if language is None:
        language = get_language() or "az"

    # Dil kodunu təmizlə (məs: 'az-az' -> 'az')
    language = language.split("-")[0].lower()

    # Əvvəlcə tələb olunan dildə yoxla
    localized_field = f"{field_name}_{language}"
    if hasattr(obj, localized_field):
        value = getattr(obj, localized_field, "")
        if value:
            return value

    # Əgər tələb olunan dildə yoxdursa, default dil (az) istifadə et
    default_field = f"{field_name}_az"
    if hasattr(obj, default_field):
        return getattr(obj, default_field, "")

    # Əgər heç nə tapılmasa, boş string qaytarır
    return ""


def get_current_language_code():
    """
    Cari dil kodunu qaytarır (az, en, ru)
    """
    language = get_language() or "az"
    return language.split("-")[0].lower()


def get_language_choices():
    """
    Dil seçimləri üçün tuple qaytarır
    """
    return [
        ("az", "Azərbaycan"),
        ("en", "English"),
        ("ru", "Русский"),
    ]


def get_language_name(language_code):
    """
    Dil koduna görə dil adını qaytarır
    """
    language_map = {
        "az": "Azərbaycan",
        "en": "English",
        "ru": "Русский",
    }
    return language_map.get(language_code, "Azərbaycan")
