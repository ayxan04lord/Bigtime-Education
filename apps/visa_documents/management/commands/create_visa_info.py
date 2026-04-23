import os
import requests
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from apps.international_education.models import Country
from apps.visa_documents.models import VisaInfo


class Command(BaseCommand):
    help = "Mövcud ölkələr üçün real viza məlumatları yaradır"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Viza məlumatları yaradılır..."))

        # Almaniya viza məlumatları
        germany_data = {
            "title_az": "Almaniya Viza Məlumatları",
            "title_en": "Germany Visa Information",
            "title_ru": "Визовая информация Германии",
            "content_az": """
            <h2>Almaniya Viza Növləri</h2>
            <p>Almaniya vizası almaq üçün aşağıdakı sənədlər tələb olunur:</p>
            
            <h3>🎓 Tələbə Vizası (Aufenthaltserlaubnis zu Studienzwecken)</h3>
            <ul>
                <li>Doldurulmuş viza ərizəsi</li>
                <li>Pasport (ən azı 12 ay etibarlı)</li>
                <li>Biometrik fotoşəkil (35x45mm)</li>
                <li>Universitetdən qəbul məktubu</li>
                <li>Maliyyə təminatı sübut edən sənədlər (11.208 EUR/il)</li>
                <li>Sağlamlıq sığortası</li>
                <li>Təhsil sertifikatları</li>
                <li>Alman dili bilik sertifikatı (B2 səviyyəsi)</li>
            </ul>

            <h3>💼 İş Vizası (Aufenthaltserlaubnis zur Erwerbstätigkeit)</h3>
            <ul>
                <li>İş müqaviləsi və ya iş təklifi</li>
                <li>Peşə ixtisası sertifikatları</li>
                <li>CV və motivasiya məktubu</li>
                <li>Alman dili bilik sertifikatı</li>
            </ul>

            <h3>📋 Viza Prosesi</h3>
            <p><strong>Müddət:</strong> 4-8 həftə</p>
            <p><strong>Ödəniş:</strong> 75-100 EUR</p>
            <p><strong>Müraciət yeri:</strong> Almaniya Konsulluğu, Bakı</p>

            <h3>📞 Əlaqə Məlumatları</h3>
            <p><strong>Ünvan:</strong> Bakı, Nizami küçəsi 36</p>
            <p><strong>Telefon:</strong> (+994 12) 465-41-00</p>
            <p><strong>E-mail:</strong> info@baku.diplo.de</p>
            """,
            "content_en": """
            <h2>Germany Visa Types</h2>
            <p>To obtain a German visa, the following documents are required:</p>
            
            <h3>🎓 Student Visa (Aufenthaltserlaubnis zu Studienzwecken)</h3>
            <ul>
                <li>Completed visa application</li>
                <li>Passport (valid for at least 12 months)</li>
                <li>Biometric photo (35x45mm)</li>
                <li>University admission letter</li>
                <li>Financial guarantee documents (11,208 EUR/year)</li>
                <li>Health insurance</li>
                <li>Educational certificates</li>
                <li>German language certificate (B2 level)</li>
            </ul>

            <h3>💼 Work Visa (Aufenthaltserlaubnis zur Erwerbstätigkeit)</h3>
            <ul>
                <li>Employment contract or job offer</li>
                <li>Professional qualification certificates</li>
                <li>CV and motivation letter</li>
                <li>German language certificate</li>
            </ul>

            <h3>📋 Visa Process</h3>
            <p><strong>Duration:</strong> 4-8 weeks</p>
            <p><strong>Fee:</strong> 75-100 EUR</p>
            <p><strong>Application location:</strong> German Consulate, Baku</p>

            <h3>📞 Contact Information</h3>
            <p><strong>Address:</strong> Baku, Nizami street 36</p>
            <p><strong>Phone:</strong> (+994 12) 465-41-00</p>
            <p><strong>E-mail:</strong> info@baku.diplo.de</p>
            """,
            "content_ru": """
            <h2>Типы виз Германии</h2>
            <p>Для получения немецкой визы требуются следующие документы:</p>
            
            <h3>🎓 Студенческая виза (Aufenthaltserlaubnis zu Studienzwecken)</h3>
            <ul>
                <li>Заполненное заявление на визу</li>
                <li>Паспорт (действительный не менее 12 месяцев)</li>
                <li>Биометрическое фото (35x45мм)</li>
                <li>Письмо о зачислении в университет</li>
                <li>Документы о финансовых гарантиях (11,208 EUR/год)</li>
                <li>Медицинская страховка</li>
                <li>Образовательные сертификаты</li>
                <li>Сертификат знания немецкого языка (уровень B2)</li>
            </ul>

            <h3>💼 Рабочая виза (Aufenthaltserlaubnis zur Erwerbstätigkeit)</h3>
            <ul>
                <li>Трудовой договор или предложение о работе</li>
                <li>Сертификаты профессиональной квалификации</li>
                <li>CV и мотивационное письмо</li>
                <li>Сертификат знания немецкого языка</li>
            </ul>

            <h3>📋 Визовый процесс</h3>
            <p><strong>Срок:</strong> 4-8 недель</p>
            <p><strong>Оплата:</strong> 75-100 EUR</p>
            <p><strong>Место подачи:</strong> Консульство Германии, Баку</p>

            <h3>📞 Контактная информация</h3>
            <p><strong>Адрес:</strong> Баку, улица Низами 36</p>
            <p><strong>Телефон:</strong> (+994 12) 465-41-00</p>
            <p><strong>E-mail:</strong> info@baku.diplo.de</p>
            """,
            "meta_title_az": "Almaniya Vizası - Tələbə və İş Vizası Məlumatları",
            "meta_title_en": "Germany Visa - Student and Work Visa Information",
            "meta_title_ru": "Виза Германии - Информация о студенческой и рабочей визе",
            "meta_description_az": "Almaniya vizası almaq üçün tələb olunan sənədlər, prosedurlar və əlaqə məlumatları. Tələbə və iş vizası haqqında ətraflı məlumat.",
            "meta_description_en": "Required documents, procedures and contact information for obtaining a German visa. Detailed information about student and work visas.",
            "meta_description_ru": "Необходимые документы, процедуры и контактная информация для получения немецкой визы. Подробная информация о студенческих и рабочих визах.",
        }

        # Türkiyə viza məlumatları
        turkey_data = {
            "title_az": "Türkiyə Viza Məlumatları",
            "title_en": "Turkey Visa Information",
            "title_ru": "Визовая информация Турции",
            "content_az": """
            <h2>Türkiyə Viza Növləri</h2>
            <p>Türkiyə vizası almaq üçün aşağıdakı sənədlər tələb olunur:</p>
            
            <h3>🎓 Tələbə Vizası (Öğrenci Vizesi)</h3>
            <ul>
                <li>Doldurulmuş viza ərizəsi</li>
                <li>Pasport (ən azı 6 ay etibarlı)</li>
                <li>Rəngli fotoşəkil (5x6cm)</li>
                <li>Universitetdən qəbul məktubu</li>
                <li>Bank hesabı çıxarışı (son 3 ay)</li>
                <li>Sağlamlıq sığortası</li>
                <li>Təhsil sertifikatları (notarial təsdiqli)</li>
                <li>Türk dili bilik sertifikatı (TÖMER)</li>
            </ul>

            <h3>💼 İş Vizası (İş Vizesi)</h3>
            <ul>
                <li>İş icazəsi (Çalışma İzni)</li>
                <li>İş müqaviləsi</li>
                <li>Şirkət rəsmiləşdirmə sənədləri</li>
                <li>Peşə təcrübəsi sertifikatları</li>
            </ul>

            <h3>🏖️ Turist Vizası</h3>
            <ul>
                <li>Otel rezervasiyası</li>
                <li>Gediş-gəliş aviabileti</li>
                <li>Maliyyə təminatı (50 USD/gün)</li>
                <li>Səyahət sığortası</li>
            </ul>

            <h3>📋 Viza Prosesi</h3>
            <p><strong>Müddət:</strong> 2-4 həftə</p>
            <p><strong>Ödəniş:</strong> 60-80 USD</p>
            <p><strong>Müraciət yeri:</strong> Türkiyə Konsulluğu, Bakı</p>

            <h3>📞 Əlaqə Məlumatları</h3>
            <p><strong>Ünvan:</strong> Bakı, Ş.Mehdiyev küçəsi 4</p>
            <p><strong>Telefon:</strong> (+994 12) 564-20-63</p>
            <p><strong>E-mail:</strong> baku.baskonsoloslugu@mfa.gov.tr</p>
            """,
            "content_en": """
            <h2>Turkey Visa Types</h2>
            <p>To obtain a Turkish visa, the following documents are required:</p>
            
            <h3>🎓 Student Visa (Öğrenci Vizesi)</h3>
            <ul>
                <li>Completed visa application</li>
                <li>Passport (valid for at least 6 months)</li>
                <li>Color photo (5x6cm)</li>
                <li>University admission letter</li>
                <li>Bank statement (last 3 months)</li>
                <li>Health insurance</li>
                <li>Educational certificates (notarized)</li>
                <li>Turkish language certificate (TÖMER)</li>
            </ul>

            <h3>💼 Work Visa (İş Vizesi)</h3>
            <ul>
                <li>Work permit (Çalışma İzni)</li>
                <li>Employment contract</li>
                <li>Company registration documents</li>
                <li>Professional experience certificates</li>
            </ul>

            <h3>🏖️ Tourist Visa</h3>
            <ul>
                <li>Hotel reservation</li>
                <li>Round-trip flight ticket</li>
                <li>Financial guarantee (50 USD/day)</li>
                <li>Travel insurance</li>
            </ul>

            <h3>📋 Visa Process</h3>
            <p><strong>Duration:</strong> 2-4 weeks</p>
            <p><strong>Fee:</strong> 60-80 USD</p>
            <p><strong>Application location:</strong> Turkish Consulate, Baku</p>

            <h3>📞 Contact Information</h3>
            <p><strong>Address:</strong> Baku, Sh.Mehdiyev street 4</p>
            <p><strong>Phone:</strong> (+994 12) 564-20-63</p>
            <p><strong>E-mail:</strong> baku.baskonsoloslugu@mfa.gov.tr</p>
            """,
            "content_ru": """
            <h2>Типы виз Турции</h2>
            <p>Для получения турецкой визы требуются следующие документы:</p>
            
            <h3>🎓 Студенческая виза (Öğrenci Vizesi)</h3>
            <ul>
                <li>Заполненное заявление на визу</li>
                <li>Паспорт (действительный не менее 6 месяцев)</li>
                <li>Цветное фото (5x6см)</li>
                <li>Письмо о зачислении в университет</li>
                <li>Банковская выписка (за последние 3 месяца)</li>
                <li>Медицинская страховка</li>
                <li>Образовательные сертификаты (нотариально заверенные)</li>
                <li>Сертификат знания турецкого языка (TÖMER)</li>
            </ul>

            <h3>💼 Рабочая виза (İş Vizesi)</h3>
            <ul>
                <li>Разрешение на работу (Çalışma İzni)</li>
                <li>Трудовой договор</li>
                <li>Документы регистрации компании</li>
                <li>Сертификаты профессионального опыта</li>
            </ul>

            <h3>🏖️ Туристическая виза</h3>
            <ul>
                <li>Бронирование отеля</li>
                <li>Билет туда-обратно</li>
                <li>Финансовая гарантия (50 USD/день)</li>
                <li>Туристическая страховка</li>
            </ul>

            <h3>📋 Визовый процесс</h3>
            <p><strong>Срок:</strong> 2-4 недели</p>
            <p><strong>Оплата:</strong> 60-80 USD</p>
            <p><strong>Место подачи:</strong> Консульство Турции, Баку</p>

            <h3>📞 Контактная информация</h3>
            <p><strong>Адрес:</strong> Баку, улица Ш.Мехдиева 4</p>
            <p><strong>Телефон:</strong> (+994 12) 564-20-63</p>
            <p><strong>E-mail:</strong> baku.baskonsoloslugu@mfa.gov.tr</p>
            """,
            "meta_title_az": "Türkiyə Vizası - Tələbə, İş və Turist Vizası Məlumatları",
            "meta_title_en": "Turkey Visa - Student, Work and Tourist Visa Information",
            "meta_title_ru": "Виза Турции - Информация о студенческой, рабочей и туристической визе",
            "meta_description_az": "Türkiyə vizası almaq üçün tələb olunan sənədlər, prosedurlar və əlaqə məlumatları. Tələbə, iş və turist vizası haqqında ətraflı məlumat.",
            "meta_description_en": "Required documents, procedures and contact information for obtaining a Turkish visa. Detailed information about student, work and tourist visas.",
            "meta_description_ru": "Необходимые документы, процедуры и контактная информация для получения турецкой визы. Подробная информация о студенческих, рабочих и туристических визах.",
        }

        # Viza şəkillərinin URL-ləri
        visa_images = {
            "germany": "https://images.unsplash.com/photo-1467269204594-9661b134dd2b?w=800&h=600&fit=crop&crop=center",  # Almaniya bayrağı
            "turkey": "https://images.unsplash.com/photo-1541432901042-2d8bd64b4a9b?w=800&h=600&fit=crop&crop=center",  # Türkiyə bayrağı
        }

        # Ölkələri əldə et
        try:
            germany = Country.objects.get(name_en="Germany")
            turkey = Country.objects.get(name_en="Turkey")
        except Country.DoesNotExist:
            self.stdout.write(
                self.style.ERROR("Ölkələr tapılmadı. Əvvəlcə ölkələri yaradın.")
            )
            return

        # Almaniya viza məlumatları
        self.create_visa_info(germany, germany_data, visa_images["germany"])

        # Türkiyə viza məlumatları
        self.create_visa_info(turkey, turkey_data, visa_images["turkey"])

        self.stdout.write(self.style.SUCCESS("✅ Viza məlumatları uğurla yaradıldı!"))

    def create_visa_info(self, country, data, image_url):
        """Viza məlumatı yaradır"""
        visa_info, created = VisaInfo.objects.get_or_create(
            country=country, defaults=data
        )

        if not created:
            # Mövcud məlumatları yenilə
            for key, value in data.items():
                setattr(visa_info, key, value)
            visa_info.save()
            self.stdout.write(f"🔄 {country.name_az} viza məlumatları yeniləndi")
        else:
            self.stdout.write(f"✅ {country.name_az} viza məlumatları yaradıldı")

        # Şəkil yüklə
        if image_url and not visa_info.visa_image:
            try:
                response = requests.get(image_url, timeout=10)
                if response.status_code == 200:
                    filename = f"{country.slug_az}_visa.jpg"
                    visa_info.visa_image.save(
                        filename, ContentFile(response.content), save=True
                    )
                    self.stdout.write(f"📸 {country.name_az} viza şəkli yükləndi")
            except Exception as e:
                self.stdout.write(
                    self.style.WARNING(f"⚠️ {country.name_az} şəkli yüklənmədi: {e}")
                )
