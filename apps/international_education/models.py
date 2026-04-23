from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from .utils import create_slug_az, create_slug_en, create_slug_ru


"""
class AusbildungGermanyInfo(models.Model):
    # Almaniyada Ausbildung səhifəsi üçün əsas məlumat

    # Təsvir (3 dil) - sol tərəfdəki hissə üçün
    description_az = models.TextField(
        verbose_name="Təsvir (AZ)", help_text="Ausbildung haqqında əsas məlumat"
    )
    description_en = models.TextField(
        verbose_name="Təsvir (EN)",
        help_text="Main information about Ausbildung",
        blank=True,
    )
    description_ru = models.TextField(
        verbose_name="Təsvir (RU)",
        help_text="Основная информация об Ausbildung",
        blank=True,
    )

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ausbildung Əsas Məlumat"
        verbose_name_plural = "Ausbildung Əsas Məlumatları"

    def __str__(self):
        return "Ausbildung Əsas Məlumat"

    def get_description(self, language="az"):
        return getattr(self, f"description_{language}", self.description_az)


class AusbildungAdvantage(models.Model):
    # Ausbildung üstünlükləri

    # Üstünlük adları (3 dil)
    title_az = models.CharField(max_length=200, verbose_name="Üstünlük (AZ)")
    title_en = models.CharField(
        max_length=200, verbose_name="Üstünlük (EN)", blank=True
    )
    title_ru = models.CharField(
        max_length=200, verbose_name="Üstünlük (RU)", blank=True
    )

    # Sıralama
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ausbildung Üstünlüyü"
        verbose_name_plural = "Ausbildung Üstünlükləri"
        ordering = ["order", "title_az"]

    def __str__(self):
        return self.title_az

    def get_title(self, language="az"):
        return getattr(self, f"title_{language}", self.title_az)


class AusbildungRequirement(models.Model):
    # Ausbildung əsas tələbləri

    # Tələb adları (3 dil)
    title_az = models.CharField(max_length=200, verbose_name="Tələb (AZ)")
    title_en = models.CharField(max_length=200, verbose_name="Tələb (EN)", blank=True)
    title_ru = models.CharField(max_length=200, verbose_name="Tələb (RU)", blank=True)

    # Təsvir (3 dil)
    description_az = models.TextField(verbose_name="Təsvir (AZ)")
    description_en = models.TextField(verbose_name="Təsvir (EN)", blank=True)
    description_ru = models.TextField(verbose_name="Təsvir (RU)", blank=True)

    # İkon (FontAwesome class)
    icon = models.CharField(
        max_length=50,
        verbose_name="İkon",
        default="fas fa-check-circle",
        help_text="FontAwesome icon class (məs: fas fa-check-circle)",
    )

    # Sıralama
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ausbildung Tələbi"
        verbose_name_plural = "Ausbildung Tələbləri"
        ordering = ["order", "title_az"]

    def __str__(self):
        return self.title_az

    def get_title(self, language="az"):
        return getattr(self, f"title_{language}", self.title_az)

    def get_description(self, language="az"):
        return getattr(self, f"description_{language}", self.description_az)


class AusbildungDocument(models.Model):
    # Ausbildung tələb olunan sənədlər

    # Sənəd adları (3 dil)
    title_az = models.CharField(max_length=200, verbose_name="Sənəd (AZ)")
    title_en = models.CharField(max_length=200, verbose_name="Sənəd (EN)", blank=True)
    title_ru = models.CharField(max_length=200, verbose_name="Sənəd (RU)", blank=True)

    # İkon (FontAwesome class)
    icon = models.CharField(
        max_length=50,
        verbose_name="İkon",
        default="fas fa-file-alt",
        help_text="FontAwesome icon class (məs: fas fa-file-alt)",
    )

    # Sıralama
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ausbildung Sənədi"
        verbose_name_plural = "Ausbildung Sənədləri"
        ordering = ["order", "title_az"]

    def __str__(self):
        return self.title_az

    def get_title(self, language="az"):
        return getattr(self, f"title_{language}", self.title_az)
"""


class AusbildungCategory(models.Model):
    """Ausbildung kateqoriyaları"""

    # Kateqoriya adları (3 dil)
    name_az = models.CharField(max_length=100, verbose_name="Kateqoriya adı (AZ)")
    name_en = models.CharField(
        max_length=100, verbose_name="Kateqoriya adı (EN)", blank=True
    )
    name_ru = models.CharField(
        max_length=100, verbose_name="Kateqoriya adı (RU)", blank=True
    )

    # Slug
    slug = models.SlugField(max_length=100, unique=True, verbose_name="URL slug")

    # Rəng (filter buttonları üçün)
    color = models.CharField(
        max_length=20,
        verbose_name="Rəng",
        default="blue",
        help_text="CSS rəng adı (blue, green, red, purple, yellow)",
    )

    # Sıralama
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ausbildung Kateqoriyası"
        verbose_name_plural = "Ausbildung Kateqoriyaları"
        ordering = ["order", "name_az"]

    def __str__(self):
        return self.name_az

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name_en or self.name_az)
        super().save(*args, **kwargs)

    def get_name(self, language="az"):
        return getattr(self, f"name_{language}", self.name_az)


class AusbildungProgram(models.Model):
    """Ausbildung proqramları"""

    # Kateqoriya əlaqəsi
    category = models.ForeignKey(
        AusbildungCategory,
        on_delete=models.CASCADE,
        verbose_name="Kateqoriya",
        related_name="programs",
    )

    # Proqram adları (3 dil)
    title_az = models.CharField(max_length=200, verbose_name="Proqram adı (AZ)")
    title_en = models.CharField(
        max_length=200, verbose_name="Proqram adı (EN)", blank=True
    )
    title_ru = models.CharField(
        max_length=200, verbose_name="Proqram adı (RU)", blank=True
    )

    # Təsvir (3 dil)
    description_az = models.TextField(verbose_name="Təsvir (AZ)")
    description_en = models.TextField(verbose_name="Təsvir (EN)", blank=True)
    description_ru = models.TextField(verbose_name="Təsvir (RU)", blank=True)

    # Aylıq gəlir
    monthly_salary_min = models.PositiveIntegerField(
        verbose_name="Minimum aylıq gəlir (EUR)"
    )
    monthly_salary_max = models.PositiveIntegerField(
        verbose_name="Maksimum aylıq gəlir (EUR)"
    )

    # Sıralama
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ausbildung Proqramı"
        verbose_name_plural = "Ausbildung Proqramları"
        ordering = ["category__order", "order", "title_az"]

    def __str__(self):
        return f"{self.title_az} ({self.category.name_az})"

    def get_title(self, language="az"):
        return getattr(self, f"title_{language}", self.title_az)

    def get_description(self, language="az"):
        return getattr(self, f"description_{language}", self.description_az)

    @property
    def salary_range(self):
        return f"€{self.monthly_salary_min}-{self.monthly_salary_max}/ay"


class Country(models.Model):
    """Ölkələr modeli - 3 dilli"""

    # Bayraqlara aid seçimlər - ölkə kodları (əlifba sırası ilə)
    FLAG_CHOICES = [
        # Avropa ölkələri
        ("ad", "Andorra"),
        ("al", "Albaniya"),
        ("at", "Avstriya"),
        ("ba", "Bosniya və Herseqovina"),
        ("be", "Belçika"),
        ("bg", "Bolqarıstan"),
        ("by", "Belarus"),
        ("ch", "İsveçrə"),
        ("cy", "Kipr"),
        ("cz", "Çexiya"),
        ("de", "Almaniya"),
        ("dk", "Danimarka"),
        ("ee", "Estoniya"),
        ("es", "İspaniya"),
        ("fi", "Finlandiya"),
        ("fr", "Fransa"),
        ("gb", "İngiltərə"),
        ("ge", "Gürcüstan"),
        ("gr", "Yunanıstan"),
        ("hr", "Xorvatiya"),
        ("hu", "Macarıstan"),
        ("ie", "İrlandiya"),
        ("is", "İslandiya"),
        ("it", "İtaliya"),
        ("li", "Lixtenşteyn"),
        ("lt", "Litva"),
        ("lu", "Lüksemburq"),
        ("lv", "Latviya"),
        ("mc", "Monako"),
        ("md", "Moldova"),
        ("me", "Monteneqro"),
        ("mk", "Şimali Makedoniya"),
        ("mt", "Malta"),
        ("nl", "Hollandiya"),
        ("no", "Norveç"),
        ("pl", "Polşa"),
        ("pt", "Portuqaliya"),
        ("ro", "Rumıniya"),
        ("rs", "Serbiya"),
        ("ru", "Rusiya"),
        ("se", "İsveç"),
        ("si", "Sloveniya"),
        ("sk", "Slovakiya"),
        ("tr", "Türkiyə"),
        ("ua", "Ukrayna"),
        ("va", "Vatikan"),
        # Şimali Amerika
        ("us", "ABŞ"),
        ("ca", "Kanada"),
        ("mx", "Meksika"),
        # Cənubi Amerika
        ("ar", "Argentina"),
        ("br", "Braziliya"),
        ("cl", "Çili"),
        ("co", "Kolumbiya"),
        ("pe", "Peru"),
        ("uy", "Uruqvay"),
        ("ve", "Venesuela"),
        # Asiya
        ("cn", "Çin"),
        ("jp", "Yaponiya"),
        ("kr", "Cənubi Koreya"),
        ("kp", "Şimali Koreya"),
        ("in", "Hindistan"),
        ("id", "İndoneziya"),
        ("th", "Tayland"),
        ("vn", "Vyetnam"),
        ("ph", "Filippin"),
        ("my", "Malayziya"),
        ("sg", "Sinqapur"),
        ("kz", "Qazaxıstan"),
        ("uz", "Özbəkistan"),
        ("kg", "Qırğızıstan"),
        ("tj", "Tacikistan"),
        ("tm", "Türkmənistan"),
        ("mn", "Monqolustan"),
        ("af", "Əfqanıstan"),
        ("pk", "Pakistan"),
        ("bd", "Banqladeş"),
        ("lk", "Şri Lanka"),
        ("np", "Nepal"),
        ("bt", "Butan"),
        ("mm", "Myanmar"),
        ("kh", "Kamboca"),
        ("la", "Laos"),
        # Yaxın Şərq
        ("ae", "BƏƏ"),
        ("sa", "Səudiyyə Ərəbistanı"),
        ("qa", "Qətər"),
        ("kw", "Küveyt"),
        ("bh", "Bəhreyn"),
        ("om", "Oman"),
        ("ye", "Yəmən"),
        ("iq", "İraq"),
        ("ir", "İran"),
        ("sy", "Suriya"),
        ("lb", "Livan"),
        ("jo", "İordaniya"),
        ("il", "İsrail"),
        ("ps", "Fələstin"),
        # Afrika
        ("eg", "Misir"),
        ("za", "Cənubi Afrika"),
        ("ng", "Nigeriya"),
        ("ke", "Keniya"),
        ("et", "Efiopiya"),
        ("gh", "Qana"),
        ("ma", "Mərakeş"),
        ("tn", "Tunis"),
        ("dz", "Əlcəzair"),
        ("ly", "Liviya"),
        ("sd", "Sudan"),
        # Okeaniya
        ("au", "Avstraliya"),
        ("nz", "Yeni Zelandiya"),
        ("fj", "Fici"),
        ("pg", "Papua Yeni Qvineya"),
    ]

    # Ölkə adları (3 dil)
    name_az = models.CharField(max_length=100, verbose_name="Ölkə adı (AZ)", blank=True)
    name_en = models.CharField(max_length=100, verbose_name="Ölkə adı (EN)", blank=True)
    name_ru = models.CharField(max_length=100, verbose_name="Ölkə adı (RU)", blank=True)

    # Sluglar (3 dil)
    slug_az = models.SlugField(
        max_length=100, verbose_name="URL slug (AZ)", blank=True, default=""
    )
    slug_en = models.SlugField(
        max_length=100, verbose_name="URL slug (EN)", blank=True, default=""
    )
    slug_ru = models.SlugField(
        max_length=100, verbose_name="URL slug (RU)", blank=True, default=""
    )

    flag_emoji = models.CharField(
        max_length=10, verbose_name="Ölkə kodu", choices=FLAG_CHOICES, blank=True
    )

    # Title (3 dil) - ölkəyə daxil olanda göstərilən
    title_az = models.CharField(max_length=200, verbose_name="Başlıq (AZ)", blank=True)
    title_en = models.CharField(max_length=200, verbose_name="Başlıq (EN)", blank=True)
    title_ru = models.CharField(max_length=200, verbose_name="Başlıq (RU)", blank=True)

    # Təsvir (3 dil)
    description_az = models.TextField(verbose_name="Təsvir (AZ)", blank=True)
    description_en = models.TextField(verbose_name="Təsvir (EN)", blank=True)
    description_ru = models.TextField(verbose_name="Təsvir (RU)", blank=True)

    # SEO Meta (3 dil)
    meta_title_az = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (AZ)", blank=True
    )
    meta_title_en = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (EN)", blank=True
    )
    meta_title_ru = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (RU)", blank=True
    )

    meta_description_az = models.TextField(verbose_name="Meta Təsvir (AZ)", blank=True)
    meta_description_en = models.TextField(verbose_name="Meta Təsvir (EN)", blank=True)
    meta_description_ru = models.TextField(verbose_name="Meta Təsvir (RU)", blank=True)

    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Ölkə"
        verbose_name_plural = "Ölkələr"
        ordering = ["name_az"]

    def __str__(self):
        return self.name_az or self.name_en

    def save(self, *args, **kwargs):
        # Slugları avtomatik yarat - boş olsa belə default dəyər ver
        if not self.slug_az:
            self.slug_az = create_slug_az(self.name_az) if self.name_az else ""
        if not self.slug_en:
            self.slug_en = create_slug_en(self.name_en) if self.name_en else ""
        if not self.slug_ru:
            self.slug_ru = create_slug_ru(self.name_ru) if self.name_ru else ""

        super().save(*args, **kwargs)

    def get_name(self, language="az"):
        """Dil əsasında ölkə adını qaytarır"""
        return getattr(self, f"name_{language}", self.name_az)

    def get_title(self, language="az"):
        """Dil əsasında başlığı qaytarır"""
        return getattr(self, f"title_{language}", self.title_az)

    def get_description(self, language="az"):
        """Dil əsasında təsviri qaytarır"""
        return getattr(self, f"description_{language}", self.description_az)

    def get_meta_title(self, language="az"):
        """Dil əsasında meta başlığı qaytarır"""
        return getattr(
            self, f"meta_title_{language}", self.meta_title_az
        ) or self.get_title(language)

    def get_meta_description(self, language="az"):
        """Dil əsasında meta təsviri qaytarır"""
        return getattr(self, f"meta_description_{language}", self.meta_description_az)


class UniversityType(models.Model):
    """Universitet növü (Dövlət/Özəl) - sadə choices"""

    TYPE_CHOICES = [
        ("state", "Dövlət"),
        ("private", "Özəl"),
    ]

    name = models.CharField(
        max_length=50,
        choices=TYPE_CHOICES,
        verbose_name="Növ",
        unique=True,
        default="state",
    )

    class Meta:
        verbose_name = "Universitet Növü"
        verbose_name_plural = "Universitet Növləri"

    def __str__(self):
        return self.get_name_display()


class University(models.Model):
    """Universitetlər modeli - 3 dilli"""

    # Universitet adları (3 dil)
    name_az = models.CharField(
        max_length=200, verbose_name="Universitet adı (AZ)", blank=True
    )
    name_en = models.CharField(
        max_length=200, verbose_name="Universitet adı (EN)", blank=True
    )
    name_ru = models.CharField(
        max_length=200, verbose_name="Universitet adı (RU)", blank=True
    )

    # Sluglar (3 dil)
    slug_az = models.SlugField(
        max_length=200, verbose_name="URL slug (AZ)", blank=True, default=""
    )
    slug_en = models.SlugField(
        max_length=200, verbose_name="URL slug (EN)", blank=True, default=""
    )
    slug_ru = models.SlugField(
        max_length=200, verbose_name="URL slug (RU)", blank=True, default=""
    )

    country = models.ForeignKey(
        Country,
        on_delete=models.CASCADE,
        verbose_name="Ölkə",
        related_name="universities",
        null=True,
        blank=True,
    )
    university_type = models.ForeignKey(
        UniversityType,
        on_delete=models.CASCADE,
        verbose_name="Növ",
        related_name="universities",
        null=True,
        blank=True,
    )

    # Əsas məlumatlar (3 dil)
    city_az = models.CharField(max_length=100, verbose_name="Şəhər (AZ)", blank=True)
    city_en = models.CharField(max_length=100, verbose_name="Şəhər (EN)", blank=True)
    city_ru = models.CharField(max_length=100, verbose_name="Şəhər (RU)", blank=True)

    founded_year = models.IntegerField(verbose_name="Təsis ili", null=True, blank=True)

    # Rəsmi məlumatlar
    official_website = models.URLField(verbose_name="Rəsmi veb səhifə", blank=True)
    logo = models.ImageField(
        upload_to="university_logos/", verbose_name="Logo", blank=True, null=True
    )

    # Əsas təsvir (3 dil) - TinyMCE - Şəklin yanında göstərilən qısa mətn
    description_az = models.TextField(
        verbose_name="Qısa Təsvir (AZ)",
        blank=True,
        help_text="Şəklin yanında göstəriləcək qısa məlumat",
    )
    description_en = models.TextField(
        verbose_name="Qısa Təsvir (EN)",
        blank=True,
        help_text="Short description shown next to image",
    )
    description_ru = models.TextField(
        verbose_name="Qısa Təsvir (RU)",
        blank=True,
        help_text="Краткое описание рядом с изображением",
    )

    # Əsas məzmun (3 dil) - TinyMCE - "Universitet Haqqında" hissəsi
    content_az = models.TextField(
        verbose_name="Universitet Haqqında (AZ)",
        blank=True,
        help_text="Əsas məzmun - istədiyiniz kimi HTML əlavə edə bilərsiniz",
    )
    content_en = models.TextField(
        verbose_name="About University (EN)",
        blank=True,
        help_text="Main content - you can add any HTML",
    )
    content_ru = models.TextField(
        verbose_name="О Университете (RU)",
        blank=True,
        help_text="Основной контент - можете добавить любой HTML",
    )

    # SEO Meta (3 dil)
    meta_title_az = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (AZ)", blank=True
    )
    meta_title_en = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (EN)", blank=True
    )
    meta_title_ru = models.CharField(
        max_length=200, verbose_name="Meta Başlıq (RU)", blank=True
    )

    meta_description_az = models.TextField(verbose_name="Meta Təsvir (AZ)", blank=True)
    meta_description_en = models.TextField(verbose_name="Meta Təsvir (EN)", blank=True)
    meta_description_ru = models.TextField(verbose_name="Meta Təsvir (RU)", blank=True)

    # Status
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    is_featured = models.BooleanField(default=False, verbose_name="Seçilmiş")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Universitet"
        verbose_name_plural = "Universitetlər"
        ordering = ["name_az"]

    def __str__(self):
        country_name = self.country.name_az if self.country else "N/A"
        return f"{self.name_az or self.name_en or 'Universitet'} ({country_name})"

    def save(self, *args, **kwargs):
        # Slugları avtomatik yarat - boş olsa belə default dəyər ver
        if not self.slug_az:
            self.slug_az = create_slug_az(self.name_az) if self.name_az else ""
        if not self.slug_en:
            self.slug_en = create_slug_en(self.name_en) if self.name_en else ""
        if not self.slug_ru:
            self.slug_ru = create_slug_ru(self.name_ru) if self.name_ru else ""

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse(
            "international_education:university_detail",
            kwargs={"country_slug": self.country.slug, "university_slug": self.slug},
        )

    # Dil əsasında məlumat qaytaran metodlar
    def get_name(self, language="az"):
        return getattr(self, f"name_{language}", self.name_az)

    def get_city(self, language="az"):
        return getattr(self, f"city_{language}", self.city_az)

    def get_description(self, language="az"):
        return getattr(self, f"description_{language}", self.description_az)

    def get_content(self, language="az"):
        return getattr(self, f"content_{language}", self.content_az)

    def get_meta_title(self, language="az"):
        """Dil əsasında meta başlığı qaytarır"""
        return getattr(
            self, f"meta_title_{language}", self.meta_title_az
        ) or self.get_name(language)

    def get_meta_description(self, language="az"):
        """Dil əsasında meta təsviri qaytarır"""
        return getattr(self, f"meta_description_{language}", self.meta_description_az)


class UniversityImage(models.Model):
    """Universitet şəkilləri"""

    university = models.ForeignKey(
        University,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Universitet",
        null=True,
        blank=True,
    )
    image = models.ImageField(
        upload_to="university_images/", verbose_name="Şəkil", null=True, blank=True
    )
    is_main = models.BooleanField(default=False, verbose_name="Əsas şəkil")
    order = models.IntegerField(
        default=None, verbose_name="Sıra", null=True, blank=True
    )

    class Meta:
        verbose_name = "Universitet Şəkli"
        verbose_name_plural = "Universitet Şəkilləri"
        ordering = ["order"]

    def __str__(self):
        return (
            f"{self.university.name_az} - Şəkil {self.order}"
            if self.university
            else "Şəkil"
        )

    def save(self, *args, **kwargs):
        # Əgər order təyin edilməyibsə, avtomatik ən böyük order + 1 ver
        if self.order is None or self.order == 0:
            max_order = UniversityImage.objects.aggregate(models.Max("order"))[
                "order__max"
            ]
            self.order = (max_order or 0) + 1
        super().save(*args, **kwargs)
