from django.core.management.base import BaseCommand
from apps.international_education.models import Country, UniversityType, University


class Command(BaseCommand):
    help = "Test məlumatları yaradır"

    def handle(self, *args, **options):
        self.stdout.write("Test məlumatları yaradılır...")

        # Universitet növlərini yarat
        state_type, created = UniversityType.objects.get_or_create(
            name="state", defaults={"name": "state"}
        )
        if created:
            self.stdout.write(f"Dövlət növü yaradıldı")

        private_type, created = UniversityType.objects.get_or_create(
            name="private", defaults={"name": "private"}
        )
        if created:
            self.stdout.write(f"Özəl növü yaradıldı")

        # Almaniya ölkəsini yarat
        germany, created = Country.objects.get_or_create(
            slug_az="almaniya",
            defaults={
                "name_az": "Almaniya",
                "name_en": "Germany",
                "name_ru": "Германия",
                "slug_en": "germany",
                "slug_ru": "germaniya",
                "flag_emoji": "de",
                "title_az": "Almaniyada Təhsil",
                "description_az": "Avropanın ən güclü iqtisadiyyatına sahib ölkədə dünya səviyyəli təhsil alın",
                "is_active": True,
            },
        )
        if created:
            self.stdout.write(f"Almaniya ölkəsi yaradıldı")

        # TUM universiteti yarat
        tum, created = University.objects.get_or_create(
            slug_az="tum",
            country=germany,
            defaults={
                "name_az": "Technical University of Munich",
                "name_en": "Technical University of Munich",
                "name_ru": "Технический университет Мюнхена",
                "slug_en": "tum",
                "slug_ru": "tum",
                "university_type": state_type,
                "city_az": "München",
                "city_en": "Munich",
                "city_ru": "Мюнхен",
                "founded_year": 1868,
                "student_count": 45000,
                "qs_ranking": 37,
                "tuition_fee_min": 0,
                "tuition_fee_max": 150,
                "currency": "EUR",
                "official_website": "https://www.tum.de",
                "description_az": "Avropanın ən yaxşı texniki universitetlərindən biri olan TUM, mühəndislik və texnologiya sahələrində dünya səviyyəli təhsil təklif edir.",
                "content_az": """
                <h3>Universitet Haqqında</h3>
                <p>Technical University of Munich (TUM) 1868-ci ildə təsis edilmiş və Almaniyada ən prestijli texniki universitetlərdən biridir. Universitet mühəndislik, təbii elmlər, tibb və sosial elmlər sahələrində təhsil verir.</p>
                
                <h3>Akademik Proqramlar</h3>
                <p>TUM dünyada texnologiya və innovasiya sahəsində lider universitetlərdən biri kimi tanınır. Universitetin güclü sənaye əlaqələri və tədqiqat imkanları tələbələrə əla karyera perspektivləri təqdim edir.</p>
                
                <h3>Kampus Həyatı</h3>
                <p>München şəhərində yerləşən universitet, Almaniyada və Avropada ən yaxşı yaşayış şərtlərinə malik şəhərlərdən birində təhsil imkanı təklif edir.</p>
                """,
                "meta_title_az": "Technical University of Munich - TUM Almaniya",
                "meta_description_az": "Technical University of Munich (TUM) - Almaniyada təhsil, qəbul şərtləri, təhsil haqqı və ətraflı məlumatlar.",
                "is_active": True,
                "is_featured": True,
            },
        )
        if created:
            self.stdout.write(f"TUM universiteti yaradıldı")

        # Türkiyə ölkəsini yarat
        turkey, created = Country.objects.get_or_create(
            slug_az="turkiye",
            defaults={
                "name_az": "Türkiyə",
                "name_en": "Turkey",
                "name_ru": "Турция",
                "slug_en": "turkey",
                "slug_ru": "turciya",
                "flag_emoji": "tr",
                "title_az": "Türkiyədə Təhsil",
                "description_az": "Avropa və Asiya arasında körpü rolunu oynayan ölkədə keyfiyyətli təhsil",
                "is_active": True,
            },
        )
        if created:
            self.stdout.write(f"Türkiyə ölkəsi yaradıldı")

        # İstanbul Universiteti yarat
        istanbul_uni, created = University.objects.get_or_create(
            slug_az="istanbul-universitesi",
            country=turkey,
            defaults={
                "name_az": "İstanbul Universiteti",
                "name_en": "Istanbul University",
                "name_ru": "Стамбульский университет",
                "slug_en": "istanbul-university",
                "slug_ru": "istanbul-universitet",
                "university_type": state_type,
                "city_az": "İstanbul",
                "city_en": "Istanbul",
                "city_ru": "Стамбул",
                "founded_year": 1453,
                "student_count": 60000,
                "qs_ranking": 801,
                "tuition_fee_min": 2000,
                "tuition_fee_max": 5000,
                "currency": "USD",
                "official_website": "https://www.istanbul.edu.tr",
                "description_az": "Türkiyənin ən köhnə və prestijli universitetlərindən biri olan İstanbul Universiteti.",
                "content_az": """
                <h3>Universitet Haqqında</h3>
                <p>İstanbul Universiteti 1453-cü ildə təsis edilmiş və Türkiyənin ən köhnə universitetidir. Universitet müxtəlif sahələrdə keyfiyyətli təhsil təklif edir.</p>
                """,
                "is_active": True,
            },
        )
        if created:
            self.stdout.write(f"İstanbul Universiteti yaradıldı")

        self.stdout.write(self.style.SUCCESS("Test məlumatları uğurla yaradıldı!"))
