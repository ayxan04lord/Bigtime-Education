from django.db import models
from django.core.validators import MaxLengthValidator
from django.contrib.auth.models import Group


class Translation(models.Model):
    """Tərcümələr modeli - Statik sözlərin 3 dildə idarə edilməsi"""

    # Tərcümə açarı (unique identifier)
    key = models.CharField(
        max_length=255,
        unique=True,
        verbose_name="Açar",
        help_text="Tərcümə açarı (məs: 'home_title', 'contact_phone')",
    )

    # Tərcümələr (3 dil)
    text_az = models.TextField(verbose_name="Azərbaycan dili", blank=True)
    text_en = models.TextField(verbose_name="İngilis dili", blank=True)
    text_ru = models.TextField(verbose_name="Rus dili", blank=True)

    # Kateqoriya (təşkilat üçün)
    CATEGORY_CHOICES = [
        ("general", "Ümumi"),
        ("navigation", "Naviqasiya"),
        ("forms", "Formlar"),
        ("buttons", "Düymələr"),
        ("messages", "Mesajlar"),
        ("titles", "Başlıqlar"),
        ("descriptions", "Təsvirlər"),
        ("footer", "Footer"),
        ("header", "Header"),
        ("contact", "Əlaqə"),
        ("about", "Haqqımızda"),
        ("services", "Xidmətlər"),
        ("news", "Xəbərlər"),
        ("education", "Təhsil"),
        ("other", "Digər"),
    ]

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default="general",
        verbose_name="Kateqoriya",
    )

    # Təsvir (admin üçün)
    description = models.CharField(
        max_length=500,
        blank=True,
        verbose_name="Təsvir",
        help_text="Bu tərcümənin nə üçün istifadə olunduğunu qeyd edin",
    )

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")

    # Tarix məlumatları
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Tərcümə"
        verbose_name_plural = "Tərcümələr"
        ordering = ["category", "key"]

    def __str__(self):
        return f"{self.key} ({self.get_category_display()})"

    def get_text(self, language="az"):
        """Müəyyən dildə mətni qaytarır"""
        text = getattr(self, f"text_{language}", "")
        if not text and language != "az":
            # Əgər həmin dildə mətn yoxdursa, Azərbaycan dilini qaytarır
            return self.text_az
        return text

    @classmethod
    def get_translation(cls, key, language="az", default=""):
        """Açara görə tərcüməni qaytarır"""
        try:
            translation = cls.objects.get(key=key, is_active=True)
            return translation.get_text(language) or default
        except cls.DoesNotExist:
            return default


class Role(Group):
    """Rol modeli - Group-un proxy modeli permission idarəetməsi üçün"""

    class Meta:
        proxy = True
        verbose_name = "Rol"
        verbose_name_plural = "Rollar"

    def __str__(self):
        return f"🔐 {self.name}"

    @property
    def user_count(self):
        """Bu roldakı istifadəçi sayı"""
        return self.user_set.count()

    @property
    def permission_count(self):
        """Bu roldakı permission sayı"""
        return self.permissions.count()

    @property
    def role_type(self):
        """Rol növünü təyin edir"""
        if "admin" in self.name.lower() or "superuser" in self.name.lower():
            return "Admin"
        elif "menecer" in self.name.lower() or "manager" in self.name.lower():
            return "Menecer"
        elif "editor" in self.name.lower() or "redaktor" in self.name.lower():
            return "Redaktor"
        else:
            return "İstifadəçi"


class SocialNetwork(models.Model):
    """Sosial Şəbəkələr modeli - Dinamik"""

    # Sosial şəbəkə seçimləri
    SOCIAL_CHOICES = [
        ("facebook", "Facebook"),
        ("instagram", "Instagram"),
        ("twitter", "X (Twitter)"),
        ("linkedin", "LinkedIn"),
        ("youtube", "YouTube"),
        ("whatsapp", "WhatsApp"),
        ("telegram", "Telegram"),
        ("tiktok", "TikTok"),
        ("snapchat", "Snapchat"),
        ("pinterest", "Pinterest"),
        ("reddit", "Reddit"),
        ("discord", "Discord"),
        ("twitch", "Twitch"),
        ("github", "GitHub"),
        ("behance", "Behance"),
        ("dribbble", "Dribbble"),
        ("medium", "Medium"),
        ("vimeo", "Vimeo"),
        ("skype", "Skype"),
        ("viber", "Viber"),
    ]

    # İkon mapping-i
    ICON_MAPPING = {
        "facebook": "fab fa-facebook-f",
        "instagram": "fab fa-instagram",
        "twitter": "fab fa-x-twitter",
        "linkedin": "fab fa-linkedin-in",
        "youtube": "fab fa-youtube",
        "whatsapp": "fab fa-whatsapp",
        "telegram": "fab fa-telegram",
        "tiktok": "fab fa-tiktok",
        "snapchat": "fab fa-snapchat",
        "pinterest": "fab fa-pinterest",
        "reddit": "fab fa-reddit",
        "discord": "fab fa-discord",
        "twitch": "fab fa-twitch",
        "github": "fab fa-github",
        "behance": "fab fa-behance",
        "dribbble": "fab fa-dribbble",
        "medium": "fab fa-medium",
        "vimeo": "fab fa-vimeo",
        "skype": "fab fa-skype",
        "viber": "fab fa-viber",
    }

    # Rəng mapping-i
    COLOR_MAPPING = {
        "facebook": "text-blue-600 hover:text-blue-800",
        "instagram": "text-pink-600 hover:text-pink-800",
        "twitter": "text-black hover:text-gray-800",
        "linkedin": "text-blue-700 hover:text-blue-900",
        "youtube": "text-red-600 hover:text-red-800",
        "whatsapp": "text-green-600 hover:text-green-800",
        "telegram": "text-blue-500 hover:text-blue-700",
        "tiktok": "text-black hover:text-gray-800",
        "snapchat": "text-yellow-500 hover:text-yellow-700",
        "pinterest": "text-red-500 hover:text-red-700",
        "reddit": "text-orange-600 hover:text-orange-800",
        "discord": "text-indigo-600 hover:text-indigo-800",
        "twitch": "text-purple-600 hover:text-purple-800",
        "github": "text-gray-800 hover:text-black",
        "behance": "text-blue-600 hover:text-blue-800",
        "dribbble": "text-pink-500 hover:text-pink-700",
        "medium": "text-black hover:text-gray-800",
        "vimeo": "text-blue-500 hover:text-blue-700",
        "skype": "text-blue-500 hover:text-blue-700",
        "viber": "text-purple-500 hover:text-purple-700",
    }

    # Background rəng mapping-i (dairəvi buttonlar üçün)
    BG_COLOR_MAPPING = {
        "facebook": "bg-blue-600 hover:bg-blue-700",
        "instagram": "bg-pink-600 hover:bg-pink-700",
        "twitter": "bg-black hover:bg-gray-800",
        "linkedin": "bg-blue-800 hover:bg-blue-900",
        "youtube": "bg-red-600 hover:bg-red-700",
        "whatsapp": "bg-green-600 hover:bg-green-700",
        "telegram": "bg-blue-500 hover:bg-blue-600",
        "tiktok": "bg-black hover:bg-gray-800",
        "snapchat": "bg-yellow-500 hover:bg-yellow-600",
        "pinterest": "bg-red-500 hover:bg-red-600",
        "reddit": "bg-orange-600 hover:bg-orange-700",
        "discord": "bg-indigo-600 hover:bg-indigo-700",
        "twitch": "bg-purple-600 hover:bg-purple-700",
        "github": "bg-gray-800 hover:bg-black",
        "behance": "bg-blue-600 hover:bg-blue-700",
        "dribbble": "bg-pink-500 hover:bg-pink-600",
        "medium": "bg-black hover:bg-gray-800",
        "vimeo": "bg-blue-500 hover:bg-blue-600",
        "skype": "bg-blue-500 hover:bg-blue-600",
        "viber": "bg-purple-500 hover:bg-purple-600",
    }

    platform = models.CharField(
        max_length=50,
        choices=SOCIAL_CHOICES,
        verbose_name="Sosial Şəbəkə",
        unique=True,
        blank=True,
    )
    url = models.URLField(
        verbose_name="Link",
        help_text="Tam URL daxil edin (https://... ilə başlayan)",
        blank=True,
    )
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    order = models.PositiveIntegerField(
        default=0, verbose_name="Sıralama", help_text="Kiçik rəqəm əvvəl göstərilir"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sosial Şəbəkə"
        verbose_name_plural = "Sosial Şəbəkələr"
        ordering = ["order", "platform"]

    def __str__(self):
        return f"{self.get_platform_display()}"

    @property
    def icon_class(self):
        """İkon class-ını qaytarır"""
        return self.ICON_MAPPING.get(self.platform, "fas fa-link")

    @property
    def text_color_class(self):
        """Mətn rəng class-ını qaytarır"""
        return self.COLOR_MAPPING.get(
            self.platform, "text-gray-600 hover:text-gray-800"
        )

    @property
    def bg_color_class(self):
        """Background rəng class-ını qaytarır"""
        return self.BG_COLOR_MAPPING.get(self.platform, "bg-gray-600 hover:bg-gray-700")

    def get_formatted_url(self):
        """WhatsApp üçün xüsusi format"""
        if self.platform == "whatsapp":
            # WhatsApp nömrəsini wa.me formatına çevir
            if "wa.me" not in self.url:
                # Əgər telefon nömrəsidirsə
                clean_number = (
                    self.url.replace("+", "").replace(" ", "").replace("-", "")
                )
                return f"https://wa.me/{clean_number}"
        return self.url


class SiteSettings(models.Model):
    # Əlaqə məlumatları
    phone_primary = models.CharField(
        max_length=20, verbose_name="Əsas telefon", blank=True
    )
    phone_secondary = models.CharField(
        max_length=20, verbose_name="Əlavə telefon", blank=True
    )
    email_primary = models.EmailField(verbose_name="Əsas email", blank=True)
    email_secondary = models.EmailField(verbose_name="Əlavə email", blank=True)

    # Ünvan məlumatları
    address = models.TextField(verbose_name="Ünvan", blank=True)
    city = models.CharField(max_length=100, verbose_name="Şəhər", blank=True)
    country = models.CharField(max_length=100, verbose_name="Ölkə", blank=True)

    # İş saatları
    working_hours_weekdays = models.CharField(
        max_length=100, verbose_name="Həftə içi iş saatları", blank=True
    )
    working_hours_weekend = models.CharField(
        max_length=100, verbose_name="Həftə sonu iş saatları", blank=True
    )

    # Xəritə məlumatları

    map_embed_code = models.TextField(
        verbose_name="Xəritə embed kodu", blank=True, help_text="Google Maps embed kodu"
    )

    # Digər məlumatlar
    site_name = models.CharField(max_length=200, verbose_name="Sayt adı", blank=True)
    site_description = models.TextField(verbose_name="Sayt təsviri", blank=True)
    logo = models.ImageField(
        upload_to="site/",
        verbose_name="Logo",
        blank=True,
        help_text="Default logo - header və digər yerlərdə istifadə olunur",
    )
    logo_white = models.ImageField(
        upload_to="site/",
        verbose_name="Ağ Logo (Footer üçün)",
        blank=True,
        help_text="Footer-də istifadə olunacaq ağ rəngli logo",
    )
    footer_description = models.TextField(
        verbose_name="Footer Təsviri", blank=True, help_text="Footer üçün description"
    )
    favicon = models.ImageField(upload_to="site/", verbose_name="Favicon", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Sayt Parametrləri"
        verbose_name_plural = "Sayt Parametrləri"

    def __str__(self):
        return "Sayt Parametrləri"

    def save(self, *args, **kwargs):
        # Yalnız bir SiteSettings obyekti olsun
        if not self.pk and SiteSettings.objects.exists():
            raise ValueError("Yalnız bir SiteSettings obyekti ola bilər")
        return super().save(*args, **kwargs)


class SEOSettings(models.Model):
    """SEO Tənzimləmələri - Səhifə əsaslı"""

    PAGE_CHOICES = [
        ("default", "Default"),
        ("home", "Ana səhifə"),
        ("about", "Haqqımızda"),
        ("contact", "Əlaqə"),
        ("study_aze", "Azərbaycanda Təhsil"),
        ("study_aze_universities", "Azərbaycanda Təhsil - Universitetlər"),
        ("international_education", "Beynəlxalq Təhsil"),
        ("international_education_countries", "Beynəlxalq Təhsil - Ölkələr"),
        ("international_education_universities", "Beynəlxalq Təhsil - Universitetlər"),
        ("work_abroad", "Xaricdə İş"),
        ("visa_documents", "Viza və Sənədlər"),
        ("news", "Xəbərlər"),
        ("success_stories", "Uğur Hekayələri"),
        ("testimonials", "Tələbə Rəyləri"),
        ("faq", "Tez-tez verilən suallar"),
    ]

    OG_TYPE_CHOICES = [
        ("website", "Website"),
        ("article", "Article"),
        ("product", "Product"),
    ]

    TWITTER_CARD_CHOICES = [
        ("summary", "Summary"),
        ("summary_large_image", "Summary Large Image"),
        ("app", "App"),
        ("player", "Player"),
    ]

    # Səhifə seçimi
    page = models.CharField(
        max_length=255,
        verbose_name="Səhifə",
        choices=PAGE_CHOICES,
        unique=True,
        blank=True,
        null=True,
    )

    # Əsas SEO
    title = models.CharField(
        max_length=60,
        verbose_name="SEO Başlıq (Title)",
        validators=[MaxLengthValidator(60)],
        blank=True,
        null=True,
        help_text="Maksimum 60 simvol",
    )
    description = models.TextField(
        verbose_name="SEO Təsviri (Description)",
        blank=True,
        null=True,
        help_text="Axtarış motorları üçün səhifə təsviri",
    )
    keywords = models.CharField(
        max_length=500,
        verbose_name="Açar sözlər (Keywords)",
        blank=True,
        null=True,
        help_text="Vergüllə ayrılmış açar sözlər",
    )

    # Open Graph (Facebook, LinkedIn)
    og_title = models.CharField(
        max_length=95,
        verbose_name="Open Graph Başlıq (Title)",
        blank=True,
        null=True,
        help_text="Maksimum 95 simvol",
    )
    og_description = models.TextField(
        verbose_name="Open Graph Təsviri (Description)",
        blank=True,
        null=True,
        validators=[MaxLengthValidator(300)],
        help_text="Maksimum 300 simvol",
    )
    og_image = models.ImageField(
        upload_to="seo/og/",
        verbose_name="Open Graph Şəkli",
        blank=True,
        null=True,
        help_text="Tövsiyə olunan ölçü: 1200x630px",
    )
    og_type = models.CharField(
        max_length=50,
        verbose_name="Open Graph Növü (Type)",
        default="website",
        choices=OG_TYPE_CHOICES,
        blank=True,
        null=True,
    )

    # Twitter Card
    twitter_card = models.CharField(
        max_length=50,
        verbose_name="Twitter Card Növü (Type)",
        choices=TWITTER_CARD_CHOICES,
        default="summary_large_image",
        blank=True,
        null=True,
    )
    twitter_site = models.CharField(
        max_length=255,
        verbose_name="Twitter Sayt Handle",
        blank=True,
        null=True,
        help_text="@username formatında",
    )
    twitter_creator = models.CharField(
        max_length=255,
        verbose_name="Twitter Yaradıcısı Handle",
        blank=True,
        null=True,
        help_text="@username formatında",
    )

    # Robots və Sitemap
    robots_txt = models.CharField(
        max_length=500,
        verbose_name="Robots.txt Məzmunu",
        blank=True,
        null=True,
        help_text="Bu səhifə üçün robots direktivi (məs: noindex, nofollow)",
    )
    enable_canonical_urls = models.BooleanField(
        default=True,
        verbose_name="Canonical URL-ləri Aktivləşdir",
    )
    enable_sitemap = models.BooleanField(
        default=True,
        verbose_name="Sitemap-ə Daxil Et",
    )

    # Google Analytics və Tag Manager
    google_analytics_id = models.CharField(
        max_length=20,
        verbose_name="Google Analytics İzləmə ID",
        blank=True,
        null=True,
        help_text="Məsələn: G-XXXXXXXXXX",
    )
    google_tag_manager_id = models.CharField(
        max_length=20,
        verbose_name="Google Tag Manager İD",
        blank=True,
        null=True,
        help_text="Məsələn: GTM-XXXXXXX",
    )
    google_search_console_verification = models.CharField(
        max_length=100,
        verbose_name="Google Search Console Doğrulama Kodu",
        blank=True,
        null=True,
    )

    # Status
    is_active = models.BooleanField(
        default=True,
        verbose_name="Aktivdir?",
    )

    # Tarix məlumatları
    created_at = models.DateTimeField(
        auto_now_add=True, verbose_name="Yaradılma tarixi"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yenilənmə tarixi")

    class Meta:
        verbose_name = "SEO Tənzimləməsi"
        verbose_name_plural = "SEO Tənzimləmələri"
        ordering = ["page"]

    def __str__(self):
        return f"SEO - {self.get_page_display() if self.page else 'Default'}"

    def save(self, *args, **kwargs):
        # Əgər OG title və description boşdursa, əsas title və description-dan götür
        if not self.og_title and self.title:
            self.og_title = self.title
        if not self.og_description and self.description:
            self.og_description = self.description
        super().save(*args, **kwargs)
