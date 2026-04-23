# Dinamik Məzmun üçün Dil Dəstəyi

## Hazırda İşləyən Sistem

### 1. URL Parametri ilə Dil Dəyişmə

```
http://127.0.0.1:8000/?lang=az    # Azərbaycan dili (default)
http://127.0.0.1:8000/?lang=en    # İngilis dili
http://127.0.0.1:8000/?lang=ru    # Rus dili
```

### 2. Middleware İşləyir

- `apps.core.middleware.LanguageMiddleware` URL-dən `lang` parametrini qəbul edir
- Session-da `django_language` açarı ilə saxlayır
- Django-nun dil sistemini aktivləşdirir

### 3. Context Processor İşləyir

- `apps.core.context_processors.translation_context` cari dili təyin edir
- Bütün tərcümələri cari dildə qaytarır
- `CURRENT_LANGUAGE_CODE` dəyişənini template-lərə göndərir

### 4. Template Tags İşləyir

- `{{ country|localize:"name" }}` - Ölkə adını cari dildə göstərir
- `{{ translations.nav_home }}` - Statik tərcümələri cari dildə göstərir

## Test Etmək üçün

### Navbar-da Ölkələr

Navbar-da beynəlxalq təhsil bölməsində ölkələr dinamik olaraq göstərilir:

```django
{{ country|localize:"name" }}
```

Bu kod cari dilə görə ölkə adını göstərir:

- `?lang=az` → "Almaniya"
- `?lang=en` → "Germany"
- `?lang=ru` → "Германия"

### Footer-da Ölkələr

Footer-da da eyni sistem işləyir:

```django
{{ country|localize:"name" }}
```

## Gələcək Genişləndirmə

### 1. URL Path-də Dil Prefiksi

```
/en/about/    # İngilis dili
/ru/news/     # Rus dili
/about/       # Default (Azərbaycan)
```

### 2. Dil Dəyişdirici Komponenti

Navbar-a dil dəyişdirici əlavə etmək:

```django
{% language_switcher %}
```

### 3. SEO üçün Hreflang

```html
<link rel="alternate" hreflang="az" href="https://example.com/" />
<link rel="alternate" hreflang="en" href="https://example.com/?lang=en" />
<link rel="alternate" hreflang="ru" href="https://example.com/?lang=ru" />
```

## Hazırda Test Edilə Bilən Səhifələr

1. **Ana səhifə**: `http://127.0.0.1:8000/?lang=en`
2. **Partnyorlar**: `http://127.0.0.1:8000/partnyorlar/?lang=ru`
3. **Xəbərlər**: `http://127.0.0.1:8000/xeberler/?lang=en`

Bu səhifələrdə dinamik məzmun (ölkə adları, universitet adları) cari dildə göstəriləcək.
