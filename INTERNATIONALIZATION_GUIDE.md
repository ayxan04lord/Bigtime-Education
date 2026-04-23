# Django i18n (Çoxdilli Dəstək) Təlimatı

## Nədir?

Django-nun i18n (internationalization) sistemi müəyyən yazıları müxtəlif dillərdə göstərmək üçün istifadə olunur. Bu sistem `locale` qovluğundakı `.po` və `.mo` faylları istifadə edir.

## Qovluq Strukturu

```
locale/
├── az/
│   └── LC_MESSAGES/
│       ├── django.po  (Azərbaycan tərcümələri)
│       └── django.mo  (Kompil edilmiş fayl)
├── en/
│   └── LC_MESSAGES/
│       ├── django.po  (İngiliscə tərcümələri)
│       └── django.mo  (Kompil edilmiş fayl)
└── ru/
    └── LC_MESSAGES/
        ├── django.po  (Rusca tərcümələri)
        └── django.mo  (Kompil edilmiş fayl)
```

## .po Faylının Formatı

```po
#: templates/pages/home/includes/about.html
msgid "Xaricdə Təhsil Üçün Ən Yaxşı Seçim"
msgstr "Best Choice for Education Abroad"
```

- `msgid` - Orijinal mətn (adətən Azərbaycan dilində)
- `msgstr` - Tərcümə edilmiş mətn

## Template-də İstifadə

```django
{% load i18n %}

<h1>{% trans "Xaricdə Təhsil Üçün Ən Yaxşı Seçim" %}</h1>
```

## Yeni Tərcümə Əlavə Etmək

### 1. .po fayllarına əlavə edin:

**locale/az/LC_MESSAGES/django.po:**

```po
msgid "Yeni mətn"
msgstr "Yeni mətn"
```

**locale/en/LC_MESSAGES/django.po:**

```po
msgid "Yeni mətn"
msgstr "New text"
```

**locale/ru/LC_MESSAGES/django.po:**

```po
msgid "Yeni mətn"
msgstr "Новый текст"
```

### 2. .mo faylları yaradın:

```bash
python manage.py compilemessages
```

### 3. Template-də istifadə edin:

```django
{% load i18n %}
<p>{% trans "Yeni mətn" %}</p>
```

## Mövcud Konfiqurasiya

### Settings.py-də:

```python
LANGUAGE_CODE = "az"  # Default dil

LANGUAGES = [
    ("az", "Azərbaycan"),
    ("en", "English"),
    ("ru", "Русский"),
]

LOCALE_PATHS = [
    BASE_DIR / "locale",
]

USE_I18N = True
```

### Middleware:

```python
MIDDLEWARE = [
    # ...
    "django.middleware.locale.LocaleMiddleware",
    # ...
]
```

## Nümunə

Ana səhifənin about hissəsində nümunə göstərilmişdir. Orada göstərilir ki:

1. Müxtəlif dillərdə eyni mətn necə görünür
2. Konfiqurasiya necə edilir
3. Template-də necə istifadə olunur

## Əlavə Məlumat

- Dil dəyişdirmə URL-ləri: `/az/`, `/en/`, `/ru/`
- Cari dil: `{{ CURRENT_LANGUAGE_CODE }}` template variable-ı ilə əldə edilir
- Dil seçimi: Language switcher komponenti istifadə olunur

## Faydalı Əmrlər

```bash
# Yeni tərcümələr tapın
python manage.py makemessages -l az
python manage.py makemessages -l en
python manage.py makemessages -l ru

# Tərcümələri kompil edin
python manage.py compilemessages

# Serveri yenidən başladın (tərcümələr yüklənsin)
python manage.py runserver
```

## Qeyd

Windows sistemlərində `gettext` tools yüklənməlidir ki, `makemessages` və `compilemessages` əmrləri işləsin. Alternativ olaraq, .po faylları manual olaraq redaktə edilə bilər.
