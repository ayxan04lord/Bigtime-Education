# BIG TIME Education Website

Azərbaycanda xaricdə təhsil sahəsində fəaliyyət göstərən BIG TIME Education şirkətinin rəsmi veb saytı.

## Xüsusiyyətlər

- 🎓 Xaricdə təhsil məlumatları
- 🏛️ Universitetlər kataloqu
- 📰 Təhsil xəbərləri
- 💼 Xaricdə iş imkanları
- 📋 Viza sənədləri məlumatları
- 📞 Əlaqə formu

## Texnologiyalar

- **Backend**: Django 5.2
- **Database**: MySQL
- **Admin Panel**: Django Unfold
- **Frontend**: HTML, CSS, JavaScript, Tailwind CSS
- **Image Processing**: Pillow

## Quraşdırma

### 1. Repository-ni klonlayın

```bash
git clone <repository-url>
cd study_abroad
```

### 2. Virtual environment yaradın

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# və ya
venv\Scripts\activate  # Windows
```

### 3. Paketləri quraşdırın

```bash
pip install -r requirements.txt
```

### 4. Environment variables təyin edin

Development üçün:

```bash
cp .env.example .env
# .env faylını redaktə edin
```

Production üçün:

```bash
cp .env.prod .env
# Production məlumatlarını daxil edin
```

### Settings Strukturu

Layihədə 3 fərqli settings faylı var:

- `config/settings/base.py` - Ümumi parametrlər
- `config/settings/dev.py` - Development parametrləri (DEBUG=True)
- `config/settings/prod.py` - Production parametrləri (DEBUG=False)

Environment variable ilə settings seçmək:

```bash
# Development
export DJANGO_SETTINGS_MODULE=config.settings.dev

# Production
export DJANGO_SETTINGS_MODULE=config.settings.prod
```

### 5. Database yaradın

MySQL-də `bigtime_education` adında database yaradın:

```sql
CREATE DATABASE bigtime_education CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 6. Migration-ları tətbiq edin

```bash
python manage.py migrate
```

### 7. Superuser yaradın

```bash
python manage.py createsuperuser
```

### 8. Serveri başladın

```bash
python manage.py runserver
```

## Admin Panel

Admin panelə daxil olmaq üçün: https://bigtime-education.mindsoft.az/admin/

## Layihə Strukturu

```
study_abroad/
├── apps/
│   ├── core/           # Sayt parametrləri
│   ├── home/           # Ana səhifə və haqqımızda
│   ├── contact/        # Əlaqə
│   ├── study_aze/      # Azərbaycanda təhsil
│   ├── international_education/  # Beynəlxalq təhsil
│   ├── work_abroad/    # Xaricdə iş
│   └── visa_documents/ # Viza sənədləri
├── config/             # Django konfiqurasiyası
│   └── settings/       # Settings faylları
│       ├── base.py     # Ümumi parametrlər
│       ├── dev.py      # Development
│       └── prod.py     # Production
├── templates/          # HTML şablonları
├── static/            # CSS, JS, şəkillər
└── media/             # Yüklənmiş fayllar
```

## SEO və Axtarış Mühərrikləri

### Sitemap

Saytın bütün səhifələri avtomatik olaraq sitemap.xml-də toplanır:

```
https://yourdomain.com/sitemap.xml
```

### Robots.txt

Axtarış mühərrikləri üçün təlimatlar:

```
https://yourdomain.com/robots.txt
```

### SEO Yoxlama

SEO statusunu yoxlamaq üçün:

```bash
python manage.py check_seo
python manage.py check_seo --verbose  # Ətraflı məlumat
```

### Meta Tags

Hər səhifədə aşağıdakı SEO elementləri var:

- Title tag
- Meta description
- Meta keywords
- Open Graph tags
- Twitter Card tags
- Canonical URL
- Structured data (JSON-LD)

## Development

Development üçün əlavə paketlər:

```bash
pip install -r requirements-dev.txt
```

## Deployment

Production üçün:

1. `DEBUG=False` təyin edin
2. `ALLOWED_HOSTS` konfiqurasiya edin
3. Static faylları toplayın: `python manage.py collectstatic`
4. Güvenlik parametrlərini aktiv edin

## Lisenziya

Bu layihə BIG TIME Education şirkətinə məxsusdur.
