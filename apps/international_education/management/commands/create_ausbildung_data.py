from django.core.management.base import BaseCommand
from apps.international_education.models import AusbildungCategory, AusbildungProgram


class Command(BaseCommand):
    help = "Ausbildung kateqoriyaları və proqramları yaradır"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Ausbildung məlumatları yaradılır..."))

        # Kateqoriyalar
        categories_data = [
            {
                "name_az": "IT və Texnologiya",
                "name_en": "IT and Technology",
                "name_ru": "ИТ и Технологии",
                "slug": "it-texnologiya",
                "color": "blue",
                "order": 1,
            },
            {
                "name_az": "Mühendislik",
                "name_en": "Engineering",
                "name_ru": "Инженерия",
                "slug": "muhendislik",
                "color": "green",
                "order": 2,
            },
            {
                "name_az": "Səhiyyə",
                "name_en": "Healthcare",
                "name_ru": "Здравоохранение",
                "slug": "sehiyye",
                "color": "red",
                "order": 3,
            },
            {
                "name_az": "Biznes",
                "name_en": "Business",
                "name_ru": "Бизнес",
                "slug": "biznes",
                "color": "purple",
                "order": 4,
            },
            {
                "name_az": "Turizm",
                "name_en": "Tourism",
                "name_ru": "Туризм",
                "slug": "turizm",
                "color": "yellow",
                "order": 5,
            },
        ]

        # Kateqoriyaları yarat
        for cat_data in categories_data:
            category, created = AusbildungCategory.objects.get_or_create(
                slug=cat_data["slug"], defaults=cat_data
            )
            if created:
                self.stdout.write(f"✅ {cat_data['name_az']} kateqoriyası yaradıldı")
            else:
                self.stdout.write(f"🔄 {cat_data['name_az']} kateqoriyası mövcuddur")

        # Proqramlar
        programs_data = [
            # IT və Texnologiya
            {
                "category_slug": "it-texnologiya",
                "title_az": "Fachinformatiker",
                "title_en": "IT Specialist",
                "title_ru": "ИТ-специалист",
                "description_az": "Sistem inteqrasiyası və proqram təminatı inkişafı",
                "description_en": "System integration and software development",
                "description_ru": "Системная интеграция и разработка программного обеспечения",
                "monthly_salary_min": 1200,
                "monthly_salary_max": 1500,
                "order": 1,
            },
            {
                "category_slug": "it-texnologiya",
                "title_az": "IT-System-Elektroniker",
                "title_en": "IT System Electronics Technician",
                "title_ru": "Техник по ИТ-системной электронике",
                "description_az": "IT sistemləri və kibertəhlükəsizlik",
                "description_en": "IT systems and cybersecurity",
                "description_ru": "ИТ-системы и кибербезопасность",
                "monthly_salary_min": 1100,
                "monthly_salary_max": 1400,
                "order": 2,
            },
            # Mühendislik
            {
                "category_slug": "muhendislik",
                "title_az": "KFZ-Mechatroniker",
                "title_en": "Automotive Mechatronics Technician",
                "title_ru": "Автомобильный мехатроник",
                "description_az": "Avtomobil mexanikası və elektronikası",
                "description_en": "Automotive mechanics and electronics",
                "description_ru": "Автомобильная механика и электроника",
                "monthly_salary_min": 1000,
                "monthly_salary_max": 1300,
                "order": 1,
            },
            {
                "category_slug": "muhendislik",
                "title_az": "Elektroniker",
                "title_en": "Electronics Technician",
                "title_ru": "Электронщик",
                "description_az": "Elektrik sistemləri və avtomatlaşdırma",
                "description_en": "Electrical systems and automation",
                "description_ru": "Электрические системы и автоматизация",
                "monthly_salary_min": 1100,
                "monthly_salary_max": 1400,
                "order": 2,
            },
            # Səhiyyə
            {
                "category_slug": "sehiyye",
                "title_az": "Gesundheits- und Krankenpfleger",
                "title_en": "Healthcare and Nursing Professional",
                "title_ru": "Медицинский работник и медсестра",
                "description_az": "Tibb bacısı və xəstə baxımı",
                "description_en": "Nursing and patient care",
                "description_ru": "Медсестринское дело и уход за пациентами",
                "monthly_salary_min": 1100,
                "monthly_salary_max": 1350,
                "order": 1,
            },
            {
                "category_slug": "sehiyye",
                "title_az": "Zahntechniker",
                "title_en": "Dental Technician",
                "title_ru": "Зубной техник",
                "description_az": "Diş texnikası və protezlər",
                "description_en": "Dental technology and prosthetics",
                "description_ru": "Зубная техника и протезирование",
                "monthly_salary_min": 950,
                "monthly_salary_max": 1250,
                "order": 2,
            },
            # Biznes
            {
                "category_slug": "biznes",
                "title_az": "Kaufmann für Büromanagement",
                "title_en": "Office Management Specialist",
                "title_ru": "Специалист по управлению офисом",
                "description_az": "Ofis idarəçiliği və mühasibatlıq",
                "description_en": "Office management and accounting",
                "description_ru": "Управление офисом и бухгалтерский учет",
                "monthly_salary_min": 900,
                "monthly_salary_max": 1200,
                "order": 1,
            },
            {
                "category_slug": "biznes",
                "title_az": "Bankkaufmann",
                "title_en": "Bank Clerk",
                "title_ru": "Банковский служащий",
                "description_az": "Bank işi və maliyyə xidmətləri",
                "description_en": "Banking and financial services",
                "description_ru": "Банковское дело и финансовые услуги",
                "monthly_salary_min": 1000,
                "monthly_salary_max": 1300,
                "order": 2,
            },
            # Turizm
            {
                "category_slug": "turizm",
                "title_az": "Hotelfachmann",
                "title_en": "Hotel Specialist",
                "title_ru": "Специалист по гостиничному делу",
                "description_az": "Otel idarəçiliği və qonaqpərvərlik",
                "description_en": "Hotel management and hospitality",
                "description_ru": "Управление отелем и гостеприимство",
                "monthly_salary_min": 850,
                "monthly_salary_max": 1150,
                "order": 1,
            },
            {
                "category_slug": "turizm",
                "title_az": "Koch",
                "title_en": "Chef",
                "title_ru": "Повар",
                "description_az": "Peşəkar aşpazlıq və kulinariya",
                "description_en": "Professional cooking and culinary arts",
                "description_ru": "Профессиональная кулинария и кулинарное искусство",
                "monthly_salary_min": 800,
                "monthly_salary_max": 1100,
                "order": 2,
            },
        ]

        # Proqramları yarat
        for prog_data in programs_data:
            try:
                category = AusbildungCategory.objects.get(
                    slug=prog_data["category_slug"]
                )

                program, created = AusbildungProgram.objects.get_or_create(
                    title_az=prog_data["title_az"],
                    category=category,
                    defaults={
                        "title_en": prog_data["title_en"],
                        "title_ru": prog_data["title_ru"],
                        "description_az": prog_data["description_az"],
                        "description_en": prog_data["description_en"],
                        "description_ru": prog_data["description_ru"],
                        "monthly_salary_min": prog_data["monthly_salary_min"],
                        "monthly_salary_max": prog_data["monthly_salary_max"],
                        "order": prog_data["order"],
                    },
                )

                if created:
                    self.stdout.write(f"✅ {prog_data['title_az']} proqramı yaradıldı")
                else:
                    self.stdout.write(f"🔄 {prog_data['title_az']} proqramı mövcuddur")

            except AusbildungCategory.DoesNotExist:
                self.stdout.write(
                    self.style.ERROR(
                        f"❌ {prog_data['category_slug']} kateqoriyası tapılmadı"
                    )
                )

        self.stdout.write(
            self.style.SUCCESS("✅ Bütün Ausbildung məlumatları uğurla yaradıldı!")
        )
