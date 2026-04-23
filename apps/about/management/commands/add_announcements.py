from django.core.management.base import BaseCommand
from apps.about.models import Announcement
from datetime import date, time


class Command(BaseCommand):
    help = "Anonslar üçün test data əlavə edir"

    def handle(self, *args, **kwargs):
        announcements_data = [
            {
                "title_az": "Tələbəmiz Moskva Dövlət Universitetinə qəbul alıb!",
                "title_en": "Our Student Admitted to Moscow State University!",
                "title_ru": "Наш студент поступил в МГУ!",
                "description_az": "Tələbəmiz Nigar Əliyeva Moskva Dövlət Universitetinin Beynəlxalq Münasibətlər fakültəsinə qəbul alıb.",
                "description_en": "Our student Nigar Aliyeva has been admitted to the Faculty of International Relations at Moscow State University.",
                "description_ru": "Наша студентка Нигяр Алиева поступила на факультет международных отношений МГУ.",
                "content_az": """
Sevindirici xəbər! Tələbəmiz Nigar Əliyeva Moskva Dövlət Universitetinin (MGU) Beynəlxalq Münasibətlər fakültəsinə qəbul alıb.

Nigar 6 ay ərzində BIG TIME Education-da hazırlıq kurslarına qatılaraq, rus dili və qəbul imtahanlarına hazırlaşıb. Onun əzmkarlığı və komandamızın dəstəyi ilə bu uğura nail olunub.

MGU dünyanın ən prestijli universitetlərindən biridir və Nigar orada keyfiyyətli təhsil alacaq.

Bütün tələbələrimizə uğurlar arzulayırıq!
                """,
                "content_en": """
Great news! Our student Nigar Aliyeva has been admitted to the Faculty of International Relations at Moscow State University (MSU).

Nigar attended preparatory courses at BIG TIME Education for 6 months, preparing for Russian language and entrance exams. Her determination and our team's support led to this success.

MSU is one of the world's most prestigious universities, and Nigar will receive quality education there.

We wish all our students success!
                """,
                "content_ru": """
Отличная новость! Наша студентка Нигяр Алиева поступила на факультет международных отношений МГУ.

Нигяр посещала подготовительные курсы в BIG TIME Education в течение 6 месяцев, готовясь к экзаменам по русскому языку и вступительным экзаменам. Её целеустремленность и поддержка нашей команды привели к этому успеху.

МГУ - один из самых престижных университетов мира, и Нигяр получит там качественное образование.

Желаем всем нашим студентам успехов!
                """,
                "published_date": date(2024, 2, 15),
                "published_time": time(10, 0),
                "is_published": True,
            },
            {
                "title_az": "Yeni Ausbildung proqramları açıldı",
                "title_en": "New Ausbildung Programs Opened",
                "title_ru": "Открыты новые программы Ausbildung",
                "description_az": "Almaniyada Ausbildung proqramları üçün yeni ixtisaslar əlavə edildi. Tibb bacısı, elektrik mühəndisi və daha çox.",
                "description_en": "New specializations added for Ausbildung programs in Germany. Nurse, electrical engineer and more.",
                "description_ru": "Добавлены новые специальности для программ Ausbildung в Германии. Медсестра, инженер-электрик и другие.",
                "content_az": """
BIG TIME Education olaraq Almaniyada Ausbildung proqramları üçün yeni ixtisaslar təqdim edirik:

🏥 Tibb bacısı (Krankenpfleger/in)
⚡ Elektrik mühəndisi (Elektroniker/in)
🍳 Aşpaz (Koch/Köchin)
💼 Ofis meneceri (Bürokaufmann/-frau)
🚗 Avtomexanik (Kfz-Mechatroniker/in)

Ausbildung proqramları:
- 3 illik təhsil
- Aylıq 800-1200 EUR təqaüd
- İş təcrübəsi
- Alman dili öyrənmə
- İş təminatı

Müraciət üçün bizimlə əlaqə saxlayın!
                """,
                "content_en": """
As BIG TIME Education, we offer new specializations for Ausbildung programs in Germany:

🏥 Nurse (Krankenpfleger/in)
⚡ Electrical Engineer (Elektroniker/in)
🍳 Chef (Koch/Köchin)
💼 Office Manager (Bürokaufmann/-frau)
🚗 Auto Mechanic (Kfz-Mechatroniker/in)

Ausbildung programs include:
- 3-year education
- Monthly 800-1200 EUR stipend
- Work experience
- German language learning
- Job guarantee

Contact us to apply!
                """,
                "content_ru": """
Как BIG TIME Education, мы предлагаем новые специальности для программ Ausbildung в Германии:

🏥 Медсестра (Krankenpfleger/in)
⚡ Инженер-электрик (Elektroniker/in)
🍳 Повар (Koch/Köchin)
💼 Офис-менеджер (Bürokaufmann/-frau)
🚗 Автомеханик (Kfz-Mechatroniker/in)

Программы Ausbildung включают:
- 3-летнее обучение
- Ежемесячная стипендия 800-1200 EUR
- Опыт работы
- Изучение немецкого языка
- Гарантия трудоустройства

Свяжитесь с нами для подачи заявки!
                """,
                "published_date": date(2024, 2, 10),
                "published_time": time(14, 30),
                "is_published": True,
            },
            {
                "title_az": "Türkiyə universitetləri ilə əməkdaşlıq",
                "title_en": "Cooperation with Turkish Universities",
                "title_ru": "Сотрудничество с турецкими университетами",
                "description_az": "BIG TIME Education Türkiyənin aparıcı universitetləri ilə əməkdaşlıq müqaviləsi imzaladı.",
                "description_en": "BIG TIME Education signed cooperation agreement with leading universities in Turkey.",
                "description_ru": "BIG TIME Education подписала соглашение о сотрудничестве с ведущими университетами Турции.",
                "content_az": """
Sevindirici xəbər! BIG TIME Education Türkiyənin aparıcı universitetləri ilə əməkdaşlıq müqaviləsi imzaladı.

Əməkdaşlıq çərçivəsində:
✅ İstanbul Universiteti
✅ Boğaziçi Universiteti
✅ Orta Şərq Texniki Universiteti
✅ Koç Universiteti
✅ Sabancı Universiteti

Tələbələrimiz üçün üstünlüklər:
- Qəbul prosesində dəstək
- Endirimli təhsil haqqı
- Yataqxana təminatı
- Türk dili kursları
- Viza dəstəyi

Türkiyədə təhsil almaq istəyən tələbələr üçün əla imkan!
                """,
                "content_en": """
Great news! BIG TIME Education signed cooperation agreement with leading universities in Turkey.

Partner universities:
✅ Istanbul University
✅ Boğaziçi University
✅ Middle East Technical University
✅ Koç University
✅ Sabancı University

Benefits for our students:
- Support in admission process
- Discounted tuition fees
- Dormitory provision
- Turkish language courses
- Visa support

Great opportunity for students who want to study in Turkey!
                """,
                "content_ru": """
Отличная новость! BIG TIME Education подписала соглашение о сотрудничестве с ведущими университетами Турции.

Университеты-партнеры:
✅ Стамбульский университет
✅ Университет Богазичи
✅ Ближневосточный технический университет
✅ Университет Коч
✅ Университет Сабанджи

Преимущества для наших студентов:
- Поддержка в процессе поступления
- Скидки на обучение
- Обеспечение общежитием
- Курсы турецкого языка
- Визовая поддержка

Отличная возможность для студентов, желающих учиться в Турции!
                """,
                "published_date": date(2024, 2, 5),
                "published_time": time(11, 0),
                "is_published": True,
            },
            {
                "title_az": "5 tələbəmiz Polşa universitetlərinə qəbul alıb",
                "title_en": "5 Students Admitted to Polish Universities",
                "title_ru": "5 студентов поступили в польские университеты",
                "description_az": "Tələbələrimiz Varşava, Krakov və Vrotslav universitetlərinə qəbul alıblar.",
                "description_en": "Our students have been admitted to universities in Warsaw, Krakow and Wroclaw.",
                "description_ru": "Наши студенты поступили в университеты Варшавы, Кракова и Вроцлава.",
                "content_az": """
Qürur duyuruq! 5 tələbəmiz Polşanın prestijli universitetlərinə qəbul alıb:

👨‍🎓 Elvin Həsənov - Varşava Universiteti, Kompüter Elmləri
👩‍🎓 Leyla Məmmədova - Krakov Texnologiya Universiteti, Mühəndislik
👨‍🎓 Rəşad Quliyev - Vrotslav Universiteti, Biznes İdarəetmə
👩‍🎓 Səbinə Əliyeva - Varşava Texniki Universiteti, Arxitektura
👨‍🎓 Tural Məmmədov - Krakov Universiteti, Beynəlxalq Münasibətlər

Polşada təhsilin üstünlükləri:
- Avropa standartlarında təhsil
- İngilis dilində proqramlar
- Münasib qiymətlər
- Schengen vizası
- İş imkanları

Siz də Avropada təhsil almaq istəyirsinizsə, bizimlə əlaqə saxlayın!
                """,
                "content_en": """
We are proud! 5 of our students have been admitted to prestigious universities in Poland:

👨‍🎓 Elvin Hasanov - University of Warsaw, Computer Science
👩‍🎓 Leyla Mammadova - Krakow University of Technology, Engineering
👨‍🎓 Rashad Guliyev - University of Wroclaw, Business Management
👩‍🎓 Sabina Aliyeva - Warsaw University of Technology, Architecture
👨‍🎓 Tural Mammadov - Jagiellonian University, International Relations

Advantages of studying in Poland:
- European standard education
- Programs in English
- Affordable prices
- Schengen visa
- Job opportunities

If you also want to study in Europe, contact us!
                """,
                "content_ru": """
Мы гордимся! 5 наших студентов поступили в престижные университеты Польши:

👨‍🎓 Эльвин Гасанов - Варшавский университет, Компьютерные науки
👩‍🎓 Лейла Мамедова - Краковский технологический университет, Инженерия
👨‍🎓 Рашад Гулиев - Вроцлавский университет, Управление бизнесом
👩‍🎓 Сабина Алиева - Варшавский технический университет, Архитектура
👨‍🎓 Турал Мамедов - Ягеллонский университет, Международные отношения

Преимущества обучения в Польше:
- Образование европейского стандарта
- Программы на английском языке
- Доступные цены
- Шенгенская виза
- Возможности трудоустройства

Если вы тоже хотите учиться в Европе, свяжитесь с нами!
                """,
                "published_date": date(2024, 1, 28),
                "published_time": time(15, 0),
                "is_published": True,
            },
            {
                "title_az": "Pulsuz konsultasiya günləri başlayır",
                "title_en": "Free Consultation Days Begin",
                "title_ru": "Начинаются дни бесплатных консультаций",
                "description_az": "Mart ayında hər həftə sonu pulsuz konsultasiya günləri keçiriləcək.",
                "description_en": "Free consultation days will be held every weekend in March.",
                "description_ru": "В марте каждые выходные будут проводиться дни бесплатных консультаций.",
                "content_az": """
BIG TIME Education olaraq Mart ayında hər həftə sonu pulsuz konsultasiya günləri təşkil edirik!

📅 Tarixlər: Hər şənbə və bazar, 10:00-18:00
📍 Yer: BIG TIME Education ofisi

Konsultasiya mövzuları:
✅ Xaricdə təhsil imkanları
✅ Universitet seçimi
✅ Qəbul prosesi
✅ Viza məsləhətləri
✅ Təqaüd proqramları
✅ Dil kursları
✅ Sənədləşmə

Kimə uyğundur?
- Abituriyentlər
- Tələbələr
- Valideynlər
- Magistratura namizədləri

Qeydiyyat tələb olunur! Yerləriniz məhduddur.

☎️ Əlaqə: +994 XX XXX XX XX
📧 Email: info@bigtimeeducation.az

Gələcəyinizə investisiya edin!
                """,
                "content_en": """
As BIG TIME Education, we are organizing free consultation days every weekend in March!

📅 Dates: Every Saturday and Sunday, 10:00-18:00
📍 Location: BIG TIME Education office

Consultation topics:
✅ Study abroad opportunities
✅ University selection
✅ Admission process
✅ Visa advice
✅ Scholarship programs
✅ Language courses
✅ Documentation

Who is it suitable for?
- High school graduates
- Students
- Parents
- Master's degree candidates

Registration required! Limited seats available.

☎️ Contact: +994 XX XXX XX XX
📧 Email: info@bigtimeeducation.az

Invest in your future!
                """,
                "content_ru": """
Как BIG TIME Education, мы организуем дни бесплатных консультаций каждые выходные в марте!

📅 Даты: Каждую субботу и воскресенье, 10:00-18:00
📍 Место: Офис BIG TIME Education

Темы консультаций:
✅ Возможности обучения за рубежом
✅ Выбор университета
✅ Процесс поступления
✅ Визовые консультации
✅ Стипендиальные программы
✅ Языковые курсы
✅ Оформление документов

Для кого подходит?
- Абитуриенты
- Студенты
- Родители
- Кандидаты в магистратуру

Требуется регистрация! Места ограничены.

☎️ Контакт: +994 XX XXX XX XX
📧 Email: info@bigtimeeducation.az

Инвестируйте в свое будущее!
                """,
                "published_date": date(2024, 2, 20),
                "published_time": time(9, 0),
                "is_published": True,
            },
        ]

        created_count = 0
        for data in announcements_data:
            announcement, created = Announcement.objects.get_or_create(
                title_az=data["title_az"], defaults=data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f"✓ Anons yaradıldı: {data['title_az']}")
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f"- Anons artıq mövcuddur: {data['title_az']}")
                )

        self.stdout.write(
            self.style.SUCCESS(f"\n✓ Toplam {created_count} anons əlavə edildi!")
        )
