import os
import requests
from datetime import date, time, timedelta
from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from apps.study_aze.models import News


class Command(BaseCommand):
    help = "Təhsil xəbərləri üçün nümunə məlumatları yaradır"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Təhsil xəbərləri yaradılır..."))

        # Nümunə xəbərlər məlumatları
        news_data = [
            {
                "title_az": "Azərbaycanda Rəqəmsal Təhsil İnqilabı",
                "title_en": "Digital Education Revolution in Azerbaijan",
                "title_ru": "Революция цифрового образования в Азербайджане",
                "description_az": "Azərbaycanda təhsil sistemində rəqəmsal texnologiyaların tətbiqi sürətlə inkişaf edir. Bu məqalədə rəqəmsal təhsilin üstünlükləri, çətinlikləri və gələcək perspektivləri haqqında ətraflı məlumat veririk.",
                "description_en": "The application of digital technologies in the education system in Azerbaijan is developing rapidly. This article provides detailed information about the advantages, challenges and future prospects of digital education.",
                "description_ru": "Применение цифровых технологий в системе образования в Азербайджане стремительно развивается. В этой статье мы предоставляем подробную информацию о преимуществах, проблемах и будущих перспективах цифрового образования.",
                "content_az": """
                <h2>Rəqəmsal Təhsilin Üstünlükləri</h2>
                <p>Azərbaycanda rəqəmsal təhsil sahəsində böyük addımlar atılır. Pandemiyanın təsiri ilə başlayan online təhsil prosesi indi daha da inkişaf edir və təhsil sistemimizin ayrılmaz hissəsinə çevrilir.</p>
                
                <h3>Əsas Üstünlüklər:</h3>
                <ul>
                    <li><strong>Çeviklik və əlçatanlıq:</strong> Tələbələr istənilən vaxt və yerdən təhsil ala bilərlər</li>
                    <li><strong>Fərdi təlim tempi:</strong> Hər tələbə öz sürətində öyrənə bilər</li>
                    <li><strong>İnteraktiv materiallar:</strong> Video, animasiya və oyunlar vasitəsilə daha maraqlı təhsil</li>
                    <li><strong>Coğrafi məhdudiyyətlərin aradan qaldırılması:</strong> Kənd yerlərindəki tələbələr də keyfiyyətli təhsil ala bilərlər</li>
                </ul>
                
                <h3>Çətinliklər və Həll Yolları</h3>
                <p>Rəqəmsal təhsilin tətbiqində bəzi çətinliklər mövcuddur:</p>
                <ul>
                    <li>Texniki infrastrukturun gücləndirilməsi</li>
                    <li>Müəllimlərin rəqəmsal bacarıqlarının artırılması</li>
                    <li>Tələbələrin motivasiyasının saxlanması</li>
                    <li>Sosial əlaqələrin qorunması</li>
                </ul>
                
                <h3>Gələcək Perspektivləri</h3>
                <p>Azərbaycanda rəqəmsal təhsilin gələcəyi parlaq görünür. Süni intellekt, virtual reallıq və digər müasir texnologiyaların təhsilə inteqrasiyası planlaşdırılır.</p>
                
                <blockquote>
                "Rəqəmsal təhsil gələcəyin təhsil sistemidir və biz bu sahədə lider olmaq üçün bütün imkanlarımızı səfərbər edirik." - Təhsil Nazirliyi
                </blockquote>
                """,
                "author_az": "Dr. Əli Məmmədov",
                "author_en": "Dr. Ali Mammadov",
                "author_ru": "Др. Али Мамедов",
                "published_date": date.today() - timedelta(days=5),
                "published_time": time(10, 30),
                "is_featured": True,
                "image_url": "https://images.unsplash.com/photo-1522202176988-66273c2fd55f?w=800&h=600&fit=crop&crop=center",
            },
            {
                "title_az": "Universitetlərdə Yeni İxtisaslar",
                "title_en": "New Specialties in Universities",
                "title_ru": "Новые специальности в университетах",
                "description_az": "2024-cü ildə Azərbaycan universitetlərində texnologiya və innovasiya sahələrində yeni ixtisaslar açılır. Bu ixtisaslar gələcəyin peşələrinə hazırlıq üçün nəzərdə tutulub.",
                "description_en": "In 2024, new specialties in technology and innovation are opening in Azerbaijani universities. These specialties are designed to prepare for the professions of the future.",
                "description_ru": "В 2024 году в азербайджанских университетах открываются новые специальности в области технологий и инноваций. Эти специальности предназначены для подготовки к профессиям будущего.",
                "content_az": """
                <h2>Yeni İxtisaslar</h2>
                <p>Azərbaycan universitetlərində 2024-cü ildə bir sıra yeni ixtisaslar açılıb. Bu ixtisaslar arasında süni intellekt, kibertəhlükəsizlik, data science və digər müasir sahələr yer alır.</p>
                
                <h3>Açılan Yeni İxtisaslar:</h3>
                <ul>
                    <li><strong>Süni İntellekt və Maşın Öyrənməsi</strong> - Gələcəyin ən perspektivli sahəsi</li>
                    <li><strong>Kibertəhlükəsizlik</strong> - Rəqəmsal təhlükəsizlik mütəxəssisləri</li>
                    <li><strong>Data Science və Böyük Məlumatlar</strong> - Məlumat analitikası</li>
                    <li><strong>Rəqəmsal Marketinq</strong> - Online biznes inkişafı</li>
                    <li><strong>Bioməlumatika</strong> - Biologiya və informatikanın kəsişməsi</li>
                    <li><strong>Robotexnika</strong> - Avtomatlaşdırma texnologiyaları</li>
                </ul>
                
                <h3>Qəbul Şərtləri</h3>
                <p>Bu ixtisaslara qəbul üçün aşağıdakı şərtlər tələb olunur:</p>
                <ul>
                    <li>Riyaziyyat fənnindən yüksək bal</li>
                    <li>İngilis dili bilik səviyyəsi</li>
                    <li>Texnologiyaya maraq və əsas biliklər</li>
                </ul>
                """,
                "author_az": "Prof. Leyla Həsənova",
                "author_en": "Prof. Leyla Hasanova",
                "author_ru": "Проф. Лейла Гасанова",
                "published_date": date.today() - timedelta(days=10),
                "published_time": time(14, 15),
                "is_featured": False,
                "image_url": "https://images.unsplash.com/photo-1523240795612-9a054b0db644?w=800&h=600&fit=crop&crop=center",
            },
            {
                "title_az": "Təhsil Sahəsində Beynəlxalq Əməkdaşlıq",
                "title_en": "International Cooperation in Education",
                "title_ru": "Международное сотрудничество в образовании",
                "description_az": "Azərbaycan təhsil müəssisələrinin dünya universitetləri ilə əməkdaşlığı genişlənir. Tələbə mübadiləsi proqramları və birgə diplom proqramları artır.",
                "description_en": "Cooperation between Azerbaijani educational institutions and world universities is expanding. Student exchange programs and joint degree programs are increasing.",
                "description_ru": "Расширяется сотрудничество азербайджанских образовательных учреждений с мировыми университетами. Увеличиваются программы студенческого обмена и совместные дипломные программы.",
                "content_az": """
                <h2>Beynəlxalq Əməkdaşlıq Proqramları</h2>
                <p>Azərbaycan universitetləri dünya universitetləri ilə əməkdaşlığını genişləndirir. Erasmus+ proqramları, tələbə mübadiləsi və birgə diplom proqramları sayəsində tələbələrimiz beynəlxalq təcrübə qazanırlar.</p>
                
                <h3>Əsas Proqramlar:</h3>
                <ul>
                    <li><strong>Erasmus+ Proqramı</strong> - Avropa universitetləri ilə mübadiləsi</li>
                    <li><strong>Fulbright Proqramı</strong> - ABŞ universitetləri ilə əməkdaşlıq</li>
                    <li><strong>DAAD Proqramı</strong> - Almaniya ilə təhsil əlaqələri</li>
                    <li><strong>Chevening Proqramı</strong> - Böyük Britaniya təqaüdləri</li>
                </ul>
                
                <h3>Birgə Diplom Proqramları</h3>
                <p>Bir neçə universitet artıq birgə diplom proqramları təklif edir:</p>
                <ul>
                    <li>ADA Universiteti - Avropa universitetləri</li>
                    <li>Bakı Dövlət Universiteti - Türkiyə universitetləri</li>
                    <li>UNEC - Rusiya universitetləri</li>
                </ul>
                """,
                "author_az": "Dr. Rəşad Əliyev",
                "author_en": "Dr. Rashad Aliyev",
                "author_ru": "Др. Рашад Алиев",
                "published_date": date.today() - timedelta(days=15),
                "published_time": time(16, 45),
                "is_featured": False,
                "image_url": "https://images.unsplash.com/photo-1517486808906-6ca8b3f04846?w=800&h=600&fit=crop&crop=center",
            },
            {
                "title_az": "STEM Təhsilində Yeniliklər",
                "title_en": "Innovations in STEM Education",
                "title_ru": "Инновации в STEM образовании",
                "description_az": "STEM (Science, Technology, Engineering, Mathematics) sahələrində təhsilin keyfiyyətinin artırılması üçün yeni metodlar və texnologiyalar tətbiq edilir.",
                "description_en": "New methods and technologies are being applied to improve the quality of education in STEM (Science, Technology, Engineering, Mathematics) fields.",
                "description_ru": "Применяются новые методы и технологии для повышения качества образования в областях STEM (наука, технологии, инженерия, математика).",
                "content_az": """
                <h2>STEM Təhsilinin Əhəmiyyəti</h2>
                <p>STEM təhsili Azərbaycanda prioritet sahələrdən biridir. Elm, texnologiya, mühendislik və riyaziyyat sahələrində keyfiyyətli təhsil üçün müasir laboratoriyalar və avadanlıqlar quraşdırılır.</p>
                
                <h3>Yeni Təşəbbüslər:</h3>
                <ul>
                    <li><strong>STEM mərkəzləri</strong> - Məktəblərdə müasir laboratoriyalar</li>
                    <li><strong>Robotexnika dərnəkləri</strong> - Praktik bacarıqların inkişafı</li>
                    <li><strong>Kodlaşdırma kursları</strong> - Proqramlaşdırma təhsili</li>
                    <li><strong>Elm festivalları</strong> - Marağın artırılması</li>
                </ul>
                
                <h3>Beynəlxalq Müsabiqələr</h3>
                <p>Azərbaycan tələbələri beynəlxalq STEM müsabiqələrində uğurla iştirak edirlər:</p>
                <ul>
                    <li>Robotexnika üzrə dünya çempionatı</li>
                    <li>Riyaziyyat olimpiadaları</li>
                    <li>Elm layihələri müsabiqəsi</li>
                </ul>
                """,
                "author_az": "Prof. Nigar Qasımova",
                "author_en": "Prof. Nigar Gasimova",
                "author_ru": "Проф. Нигяр Касымова",
                "published_date": date.today() - timedelta(days=20),
                "published_time": time(11, 20),
                "is_featured": True,
                "image_url": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=800&h=600&fit=crop&crop=center",
            },
            {
                "title_az": "Təhsil Kreditləri və Maliyyə Dəstəyi",
                "title_en": "Education Loans and Financial Support",
                "title_ru": "Образовательные кредиты и финансовая поддержка",
                "description_az": "Azərbaycanda tələbələr üçün təhsil kreditləri və maliyyə dəstəyi proqramları genişləndirilir. Bu, təhsilə çıxışı asanlaşdırır.",
                "description_en": "Education loan and financial support programs for students in Azerbaijan are being expanded. This makes access to education easier.",
                "description_ru": "В Азербайджане расширяются программы образовательных кредитов и финансовой поддержки студентов. Это облегчает доступ к образованию.",
                "content_az": """
                <h2>Təhsil Kreditləri Sistemi</h2>
                <p>Azərbaycanda təhsil kreditləri sistemi təkmilləşdirilir. Tələbələr üçün əlverişli şərtlərlə kredit imkanları yaradılır.</p>
                
                <h3>Kredit Növləri:</h3>
                <ul>
                    <li><strong>Dövlət təhsil kreditləri</strong> - Aşağı faizlə</li>
                    <li><strong>Bank kreditləri</strong> - Müxtəlif şərtlərlə</li>
                    <li><strong>Təqaüd proqramları</strong> - Yüksək nəticəli tələbələr üçün</li>
                </ul>
                
                <h3>Müraciət Şərtləri</h3>
                <p>Təhsil krediti almaq üçün:</p>
                <ul>
                    <li>Azərbaycan vətəndaşı olmaq</li>
                    <li>Universitetə qəbul olunmaq</li>
                    <li>Zamin təqdim etmək</li>
                    <li>Gəlir arayışı vermək</li>
                </ul>
                """,
                "author_az": "İqtisadçı Elçin Məmmədov",
                "author_en": "Economist Elchin Mammadov",
                "author_ru": "Экономист Эльчин Мамедов",
                "published_date": date.today() - timedelta(days=25),
                "published_time": time(13, 10),
                "is_featured": False,
                "image_url": "https://images.unsplash.com/photo-1554224155-6726b3ff858f?w=800&h=600&fit=crop&crop=center",
            },
        ]

        # Xəbərləri yarat
        for i, data in enumerate(news_data, 1):
            news, created = News.objects.get_or_create(
                slug_az=data["title_az"]
                .lower()
                .replace(" ", "-")
                .replace("ə", "e")
                .replace("ı", "i")
                .replace("ş", "s")
                .replace("ç", "c")
                .replace("ğ", "g")
                .replace("ü", "u")
                .replace("ö", "o"),
                defaults={
                    "title_az": data["title_az"],
                    "title_en": data["title_en"],
                    "title_ru": data["title_ru"],
                    "description_az": data["description_az"],
                    "description_en": data["description_en"],
                    "description_ru": data["description_ru"],
                    "content_az": data["content_az"],
                    "content_en": data["content_az"],  # Sadəlik üçün eyni məzmun
                    "content_ru": data["content_az"],  # Sadəlik üçün eyni məzmun
                    "author_az": data["author_az"],
                    "author_en": data["author_en"],
                    "author_ru": data["author_ru"],
                    "published_date": data["published_date"],
                    "published_time": data["published_time"],
                    "is_published": True,
                    "is_featured": data["is_featured"],
                    "meta_title_az": data["title_az"],
                    "meta_title_en": data["title_en"],
                    "meta_title_ru": data["title_ru"],
                    "meta_description_az": data["description_az"][:160],
                    "meta_description_en": data["description_en"][:160],
                    "meta_description_ru": data["description_ru"][:160],
                },
            )

            if created:
                self.stdout.write(f"✅ {data['title_az']} xəbəri yaradıldı")

                # Şəkil yüklə
                if data["image_url"] and not news.image:
                    try:
                        response = requests.get(data["image_url"], timeout=10)
                        if response.status_code == 200:
                            filename = f"news_{i}.jpg"
                            news.image.save(
                                filename, ContentFile(response.content), save=True
                            )
                            self.stdout.write(f"📸 {data['title_az']} şəkli yükləndi")
                    except Exception as e:
                        self.stdout.write(
                            self.style.WARNING(
                                f"⚠️ {data['title_az']} şəkli yüklənmədi: {e}"
                            )
                        )
            else:
                self.stdout.write(f"🔄 {data['title_az']} xəbəri mövcuddur")

        self.stdout.write(self.style.SUCCESS("✅ Bütün xəbərlər uğurla yaradıldı!"))
