"""
Utility functions for international education app
"""

from django.utils.text import slugify


# Azərbaycan hərflərinin transliterasiyası
AZ_TO_LATIN = {
    "ə": "e",
    "Ə": "E",
    "ı": "i",
    "I": "I",
    "İ": "I",
    "ö": "o",
    "Ö": "O",
    "ü": "u",
    "Ü": "U",
    "ğ": "g",
    "Ğ": "G",
    "ş": "s",
    "Ş": "S",
    "ç": "c",
    "Ç": "C",
}

# Rus hərflərinin transliterasiyası
RU_TO_LATIN = {
    "а": "a",
    "А": "A",
    "б": "b",
    "Б": "B",
    "в": "v",
    "В": "V",
    "г": "g",
    "Г": "G",
    "д": "d",
    "Д": "D",
    "е": "e",
    "Е": "E",
    "ё": "yo",
    "Ё": "Yo",
    "ж": "zh",
    "Ж": "Zh",
    "з": "z",
    "З": "Z",
    "и": "i",
    "И": "I",
    "й": "y",
    "Й": "Y",
    "к": "k",
    "К": "K",
    "л": "l",
    "Л": "L",
    "м": "m",
    "М": "M",
    "н": "n",
    "Н": "N",
    "о": "o",
    "О": "O",
    "п": "p",
    "П": "P",
    "р": "r",
    "Р": "R",
    "с": "s",
    "С": "S",
    "т": "t",
    "Т": "T",
    "у": "u",
    "У": "U",
    "ф": "f",
    "Ф": "F",
    "х": "h",
    "Х": "H",
    "ц": "ts",
    "Ц": "Ts",
    "ч": "ch",
    "Ч": "Ch",
    "ш": "sh",
    "Ш": "Sh",
    "щ": "sch",
    "Щ": "Sch",
    "ъ": "",
    "Ъ": "",
    "ы": "y",
    "Ы": "Y",
    "ь": "",
    "Ь": "",
    "э": "e",
    "Э": "E",
    "ю": "yu",
    "Ю": "Yu",
    "я": "ya",
    "Я": "Ya",
}


def transliterate_az(text):
    """Azərbaycan hərflərini latın hərflərinə çevirir"""
    if not text:
        return ""

    result = text
    for az_char, latin_char in AZ_TO_LATIN.items():
        result = result.replace(az_char, latin_char)

    return result


def transliterate_ru(text):
    """Rus hərflərini latın hərflərinə çevirir"""
    if not text:
        return ""

    result = text
    for ru_char, latin_char in RU_TO_LATIN.items():
        result = result.replace(ru_char, latin_char)

    return result


def create_slug_az(text):
    """Azərbaycan dilindən slug yaradır"""
    if not text:
        return ""

    # Əvvəlcə transliterasiya et
    transliterated = transliterate_az(text)
    # Sonra slugify et
    slug = slugify(transliterated)

    # Əgər slug boşdursa, sadəcə rəqəm və hərfləri saxla
    if not slug:
        import re

        slug = re.sub(r"[^a-zA-Z0-9\s-]", "", transliterated)
        slug = re.sub(r"\s+", "-", slug.strip())
        slug = slug.lower()

    return slug or "news-item"


def create_slug_ru(text):
    """Rus dilindən slug yaradır"""
    if not text:
        return ""

    # Əvvəlcə transliterasiya et
    transliterated = transliterate_ru(text)
    # Sonra slugify et
    slug = slugify(transliterated)

    # Əgər slug boşdursa, sadəcə rəqəm və hərfləri saxla
    if not slug:
        import re

        slug = re.sub(r"[^a-zA-Z0-9\s-]", "", transliterated)
        slug = re.sub(r"\s+", "-", slug.strip())
        slug = slug.lower()

    return slug or "news-item"


def create_slug_en(text):
    """İngilis dilindən slug yaradır"""
    if not text:
        return ""

    # İngilis üçün sadəcə slugify
    slug = slugify(text)

    # Əgər slug boşdursa, sadəcə rəqəm və hərfləri saxla
    if not slug:
        import re

        slug = re.sub(r"[^a-zA-Z0-9\s-]", "", text)
        slug = re.sub(r"\s+", "-", slug.strip())
        slug = slug.lower()

    return slug or "news-item"
