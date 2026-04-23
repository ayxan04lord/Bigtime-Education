from django.core.management.base import BaseCommand
from apps.international_education.models import (
    AusbildungGermanyInfo,
    AusbildungAdvantage,
    AusbildungRequirement,
    AusbildungDocument,
)


class Command(BaseCommand):
    help = "Almaniyada Ausbildung səhifəsi üçün test məlumatları yaradır"

    def handle(self, *args, **options):
        self.stdout.write("Ausbildung Germany test məlumatları yaradılır...")

        # 1. Əsas məlumat yaradırıq (yalnız bir dənə ola bilər)
        germany_info, created = AusbildungGermanyInfo.objects.get_or_create(
            defaults={
                "description_az": """
                <div class="space-y-6">
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-graduation-cap text-blue-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Dual Təhsil Sistemi</h3>
                            <p class="text-gray-600">Həftənin 3-4 günü şirkətdə praktik iş, 1-2 günü məktəbdə nəzəri dərslər. Bu sistem sizə həm nəzəri bilik, həm də praktik təcrübə qazandırır.</p>
                        </div>
                    </div>

                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-euro-sign text-green-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Maaş Alın</h3>
                            <p class="text-gray-600">Təhsil müddətində aylıq 850-1500 euro maaş alırsınız. Bu maaş hər il artır və təhsilinizi maliyyələşdirməyə kömək edir.</p>
                        </div>
                    </div>

                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-briefcase text-purple-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">İş Təminatı</h3>
                            <p class="text-gray-600">Məzun olduqdan sonra 90% ehtimalla eyni şirkətdə işə qəbul olursunuz. Bu, sizə karyera təminatı verir.</p>
                        </div>
                    </div>
                </div>
                """,
                "description_en": """
                <div class="space-y-6">
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-graduation-cap text-blue-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Dual Education System</h3>
                            <p class="text-gray-600">3-4 days per week practical work in companies, 1-2 days theoretical lessons at school. This system provides both theoretical knowledge and practical experience.</p>
                        </div>
                    </div>

                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-euro-sign text-green-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Earn Salary</h3>
                            <p class="text-gray-600">You receive monthly salary of 850-1500 euros during education. This salary increases each year and helps finance your education.</p>
                        </div>
                    </div>

                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-briefcase text-purple-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Job Guarantee</h3>
                            <p class="text-gray-600">After graduation, 90% probability of being hired by the same company. This provides career security.</p>
                        </div>
                    </div>
                </div>
                """,
                "description_ru": """
                <div class="space-y-6">
                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-graduation-cap text-blue-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Дуальная система образования</h3>
                            <p class="text-gray-600">3-4 дня в неделю практическая работа в компаниях, 1-2 дня теоретические занятия в школе. Эта система дает как теоретические знания, так и практический опыт.</p>
                        </div>
                    </div>

                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-euro-sign text-green-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Получайте зарплату</h3>
                            <p class="text-gray-600">Во время обучения вы получаете ежемесячную зарплату 850-1500 евро. Эта зарплата увеличивается каждый год и помогает финансировать образование.</p>
                        </div>
                    </div>

                    <div class="flex items-start space-x-4">
                        <div class="flex-shrink-0 w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
                            <i class="fas fa-briefcase text-purple-600 text-xl"></i>
                        </div>
                        <div>
                            <h3 class="text-xl font-semibold text-gray-900 mb-2">Гарантия трудоустройства</h3>
                            <p class="text-gray-600">После окончания 90% вероятность трудоустройства в той же компании. Это обеспечивает карьерную безопасность.</p>
                        </div>
                    </div>
                </div>
                """,
                "is_active": True,
            }
        )

        if created:
            self.stdout.write(
                self.style.SUCCESS("✓ Ausbildung əsas məlumatı yaradıldı")
            )
        else:
            self.stdout.write(
                self.style.WARNING("! Ausbildung əsas məlumatı artıq mövcuddur")
            )

        # 2. Üstünlüklər yaradırıq
        advantages_data = [
            {
                "title_az": "Praktik təcrübə qazanın",
                "title_en": "Gain practical experience",
                "title_ru": "Получите практический опыт",
                "order": 1,
            },
            {
                "title_az": "Alman dilini mükəmməl öyrənin",
                "title_en": "Learn German perfectly",
                "title_ru": "Изучите немецкий язык в совершенстве",
                "order": 2,
            },
            {
                "title_az": "Beynəlxalq sertifikat alın",
                "title_en": "Get international certificate",
                "title_ru": "Получите международный сертификат",
                "order": 3,
            },
            {
                "title_az": "Karyera imkanları əldə edin",
                "title_en": "Gain career opportunities",
                "title_ru": "Получите карьерные возможности",
                "order": 4,
            },
            {
                "title_az": "Avropa İttifaqında yaşayın",
                "title_en": "Live in European Union",
                "title_ru": "Живите в Европейском Союзе",
                "order": 5,
            },
            {
                "title_az": "Yüksək maaş əldə edin",
                "title_en": "Earn high salary",
                "title_ru": "Получайте высокую зарплату",
                "order": 6,
            },
        ]

        advantages_created = 0
        for advantage_data in advantages_data:
            advantage, created = AusbildungAdvantage.objects.get_or_create(
                title_az=advantage_data["title_az"], defaults=advantage_data
            )
            if created:
                advantages_created += 1

        self.stdout.write(
            self.style.SUCCESS(f"✓ {advantages_created} üstünlük yaradıldı")
        )

        # 3. Tələblər yaradırıq
        requirements_data = [
            {
                "title_az": "Yaş",
                "title_en": "Age",
                "title_ru": "Возраст",
                "description_az": "16-25 yaş arası (bəzi hallarda 30-a qədər)",
                "description_en": "Between 16-25 years old (up to 30 in some cases)",
                "description_ru": "От 16 до 25 лет (в некоторых случаях до 30)",
                "icon": "fas fa-birthday-cake",
                "order": 1,
            },
            {
                "title_az": "Təhsil",
                "title_en": "Education",
                "title_ru": "Образование",
                "description_az": "Orta məktəb diplomu (11 sinif)",
                "description_en": "High school diploma (11th grade)",
                "description_ru": "Диплом средней школы (11 класс)",
                "icon": "fas fa-graduation-cap",
                "order": 2,
            },
            {
                "title_az": "Dil",
                "title_en": "Language",
                "title_ru": "Язык",
                "description_az": "Alman dili A2-B1 səviyyəsi",
                "description_en": "German language A2-B1 level",
                "description_ru": "Немецкий язык уровня A2-B1",
                "icon": "fas fa-language",
                "order": 3,
            },
            {
                "title_az": "Motivasiya",
                "title_en": "Motivation",
                "title_ru": "Мотивация",
                "description_az": "Güclü motivasiya məktubu",
                "description_en": "Strong motivation letter",
                "description_ru": "Сильное мотивационное письмо",
                "icon": "fas fa-heart",
                "order": 4,
            },
            {
                "title_az": "Sağlamlıq",
                "title_en": "Health",
                "title_ru": "Здоровье",
                "description_az": "Yaxşı fiziki və psixi sağlamlıq",
                "description_en": "Good physical and mental health",
                "description_ru": "Хорошее физическое и психическое здоровье",
                "icon": "fas fa-heartbeat",
                "order": 5,
            },
        ]

        requirements_created = 0
        for requirement_data in requirements_data:
            requirement, created = AusbildungRequirement.objects.get_or_create(
                title_az=requirement_data["title_az"], defaults=requirement_data
            )
            if created:
                requirements_created += 1

        self.stdout.write(
            self.style.SUCCESS(f"✓ {requirements_created} tələb yaradıldı")
        )

        # 4. Sənədlər yaradırıq
        documents_data = [
            {
                "title_az": "Təhsil sertifikatının tərcüməsi",
                "title_en": "Translation of education certificate",
                "title_ru": "Перевод образовательного сертификата",
                "icon": "fas fa-certificate",
                "order": 1,
            },
            {
                "title_az": "Alman dili sertifikatı",
                "title_en": "German language certificate",
                "title_ru": "Сертификат немецкого языка",
                "icon": "fas fa-language",
                "order": 2,
            },
            {
                "title_az": "CV (Alman formatında)",
                "title_en": "CV (German format)",
                "title_ru": "CV (немецкий формат)",
                "icon": "fas fa-file-user",
                "order": 3,
            },
            {
                "title_az": "Motivasiya məktubu",
                "title_en": "Motivation letter",
                "title_ru": "Мотивационное письмо",
                "icon": "fas fa-envelope",
                "order": 4,
            },
            {
                "title_az": "Pasport surəti",
                "title_en": "Passport copy",
                "title_ru": "Копия паспорта",
                "icon": "fas fa-passport",
                "order": 5,
            },
            {
                "title_az": "Tibbi arayış",
                "title_en": "Medical certificate",
                "title_ru": "Медицинская справка",
                "icon": "fas fa-file-medical",
                "order": 6,
            },
            {
                "title_az": "Foto (biometrik)",
                "title_en": "Photo (biometric)",
                "title_ru": "Фото (биометрическое)",
                "icon": "fas fa-camera",
                "order": 7,
            },
            {
                "title_az": "Maliyyə təminatı sənədi",
                "title_en": "Financial guarantee document",
                "title_ru": "Документ финансовой гарантии",
                "icon": "fas fa-money-check-alt",
                "order": 8,
            },
        ]

        documents_created = 0
        for document_data in documents_data:
            document, created = AusbildungDocument.objects.get_or_create(
                title_az=document_data["title_az"], defaults=document_data
            )
            if created:
                documents_created += 1

        self.stdout.write(self.style.SUCCESS(f"✓ {documents_created} sənəd yaradıldı"))

        # Ümumi nəticə
        self.stdout.write(
            self.style.SUCCESS(
                f"\n🎉 Ausbildung Germany test məlumatları uğurla yaradıldı!"
            )
        )
        self.stdout.write(f"   • 1 əsas məlumat")
        self.stdout.write(f"   • {len(advantages_data)} üstünlük")
        self.stdout.write(f"   • {len(requirements_data)} tələb")
        self.stdout.write(f"   • {len(documents_data)} sənəd")
