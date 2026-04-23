from django.core.management.base import BaseCommand
from apps.home.models import PollModel, PollOptionModel
from apps.home.gallery_models import GalleryImage, GalleryVideo
from apps.study_aze.models import News
from django.utils import timezone
from django.core.files.base import ContentFile
import requests
import os


class Command(BaseCommand):
    help = "Nümunə sorğular, maraqlı xəbərlər və qalereya şəkilləri əlavə edir"

    def download_image(self, url, name):
        """İnternetdən şəkil yüklə"""
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                return ContentFile(response.content, name=name)
        except Exception as e:
            self.stdout.write(self.style.WARNING(f"Şəkil yüklənmədi: {e}"))
        return None

    def handle(self, *args, **kwargs):
        self.stdout.write("Nümunə məlumatlar əlavə edilir...\n")

        # Sorğu 1
        poll1, created = PollModel.objects.get_or_create(
            question_az="Hansı ölkədə təhsil almaq istərdiniz?",
            defaults={
                "question_en": "Which country would you like to study in?",
                "question_ru": "В какой стране вы хотели бы учиться?",
                "is_active": True,
            },
        )
        if created:
            PollOptionModel.objects.create(
                poll=poll1,
                text_az="Rusiya",
                text_en="Russia",
                text_ru="Россия",
                order=1,
            )
            PollOptionModel.objects.create(
                poll=poll1,
                text_az="Türkiyə",
                text_en="Turkey",
                text_ru="Турция",
                order=2,
            )
            PollOptionModel.objects.create(
                poll=poll1,
                text_az="Almaniya",
                text_en="Germany",
                text_ru="Германия",
                order=3,
            )
            self.stdout.write(self.style.SUCCESS("✓ Sorğu 1 əlavə edildi"))

        # Sorğu 2
        poll2, created = PollModel.objects.get_or_create(
            question_az="Xaricdə təhsil haqqında məlumatı haradan əldə edirsiniz?",
            defaults={
                "question_en": "Where do you get information about studying abroad?",
                "question_ru": "Где вы получаете информацию об обучении за рубежом?",
                "is_active": False,
            },
        )
        if created:
            PollOptionModel.objects.create(
                poll=poll2,
                text_az="Sosial media",
                text_en="Social media",
                text_ru="Социальные сети",
                order=1,
            )
            PollOptionModel.objects.create(
                poll=poll2,
                text_az="Təhsil mərkəzləri",
                text_en="Education centers",
                text_ru="Образовательные центры",
                order=2,
            )
            PollOptionModel.objects.create(
                poll=poll2,
                text_az="Dostlar və tanışlar",
                text_en="Friends and acquaintances",
                text_ru="Друзья и знакомые",
                order=3,
            )
            self.stdout.write(self.style.SUCCESS("✓ Sorğu 2 əlavə edildi"))

        # Sorğu 3
        poll3, created = PollModel.objects.get_or_create(
            question_az="Xaricdə təhsil alarkən ən çox nəyə üstünlük verirsiniz?",
            defaults={
                "question_en": "What do you prioritize most when studying abroad?",
                "question_ru": "Что вы больше всего цените при обучении за рубежом?",
                "is_active": False,
            },
        )
        if created:
            PollOptionModel.objects.create(
                poll=poll3,
                text_az="Keyfiyyətli təhsil",
                text_en="Quality education",
                text_ru="Качественное образование",
                order=1,
            )
            PollOptionModel.objects.create(
                poll=poll3,
                text_az="Münasib qiymət",
                text_en="Affordable price",
                text_ru="Доступная цена",
                order=2,
            )
            PollOptionModel.objects.create(
                poll=poll3,
                text_az="İş imkanları",
                text_en="Job opportunities",
                text_ru="Возможности трудоустройства",
                order=3,
            )
            self.stdout.write(self.style.SUCCESS("✓ Sorğu 3 əlavə edildi"))

        # Maraqlı xəbərlər
        news1, created = News.objects.get_or_create(
            title_az="Xaricdə təhsil almağın 5 üstünlüyü",
            defaults={
                "title_en": "5 Advantages of Studying Abroad",
                "title_ru": "5 преимуществ обучения за рубежом",
                "description_az": "Xaricdə təhsil almaq həm akademik, həm də şəxsi inkişaf üçün əvəzolunmaz təcrübədir. Yeni mədəniyyətlər, dillər və dostluqlar sizi gözləyir.",
                "description_en": "Studying abroad is an invaluable experience for both academic and personal development. New cultures, languages and friendships await you.",
                "description_ru": "Обучение за рубежом - бесценный опыт как для академического, так и для личного развития. Вас ждут новые культуры, языки и дружба.",
                "content_az": """
                <h3>1. Beynəlxalq təcrübə</h3>
                <p>Fərqli mədəniyyətlərlə tanış olmaq dünyagörüşünüzü genişləndirir.</p>
                
                <h3>2. Dil bacarıqları</h3>
                <p>Xarici dili praktik olaraq öyrənmək ən effektiv üsuldur.</p>
                
                <h3>3. Karyera imkanları</h3>
                <p>Beynəlxalq diplom iş bazarında böyük üstünlük verir.</p>
                
                <h3>4. Şəxsi inkişaf</h3>
                <p>Müstəqil yaşamaq və yeni çətinliklərlə üzləşmək sizi gücləndirir.</p>
                
                <h3>5. Beynəlxalq əlaqələr</h3>
                <p>Dünyanın müxtəlif yerlərindən dostlar və əlaqələr qazanırsınız.</p>
                """,
                "news_type": "maraqlı",
                "is_published": True,
                "published_date": timezone.now().date(),
            },
        )
        if created:
            self.stdout.write(self.style.SUCCESS("✓ Maraqlı xəbər 1 əlavə edildi"))

        news2, created = News.objects.get_or_create(
            title_az="Rusiyada təhsil: Faktlar və rəqəmlər",
            defaults={
                "title_en": "Education in Russia: Facts and Figures",
                "title_ru": "Образование в России: факты и цифры",
                "description_az": "Rusiya 700-dən çox universitetə ev sahibliyi edir və hər il 300,000-dən çox xarici tələbə qəbul edir.",
                "description_en": "Russia is home to over 700 universities and accepts more than 300,000 international students annually.",
                "description_ru": "В России насчитывается более 700 университетов, и ежегодно принимается более 300 000 иностранных студентов.",
                "content_az": """
                <h3>Rusiyada təhsil haqqında maraqlı faktlar:</h3>
                
                <ul>
                <li><strong>700+ universitet</strong> - Rusiyada 700-dən çox ali təhsil müəssisəsi fəaliyyət göstərir</li>
                <li><strong>300,000+ xarici tələbə</strong> - Hər il dünyanın 170-dən çox ölkəsindən tələbələr gəlir</li>
                <li><strong>Münasib qiymət</strong> - İllik təhsil haqqı 2000-6000 USD arasında dəyişir</li>
                <li><strong>Keyfiyyətli təhsil</strong> - Bir çox rus universitetləri dünya reytinqlərində yer alır</li>
                <li><strong>Rus dili</strong> - Dünyada 260 milyon insan rus dilində danışır</li>
                </ul>
                
                <p>BIG TIME Education ilə Rusiyada təhsil almaq daha asan!</p>
                """,
                "news_type": "maraqlı",
                "is_published": True,
                "published_date": timezone.now().date(),
            },
        )
        if created:
            self.stdout.write(self.style.SUCCESS("✓ Maraqlı xəbər 2 əlavə edildi"))

        news3, created = News.objects.get_or_create(
            title_az="Ausbildung proqramı: Təhsil + İş təcrübəsi",
            defaults={
                "title_en": "Ausbildung Program: Education + Work Experience",
                "title_ru": "Программа Ausbildung: Образование + Опыт работы",
                "description_az": "Almaniyada Ausbildung proqramı ilə həm təhsil alın, həm də iş təcrübəsi qazanın. Aylıq 800-1200 EUR maaş alın.",
                "description_en": "Get education and work experience with the Ausbildung program in Germany. Earn 800-1200 EUR monthly salary.",
                "description_ru": "Получите образование и опыт работы по программе Ausbildung в Германии. Зарабатывайте 800-1200 евро в месяц.",
                "content_az": """
                <h3>Ausbildung nədir?</h3>
                <p>Ausbildung Almaniyada dual təhsil sistemidir - nəzəriyyə və praktika birlikdə.</p>
                
                <h3>Üstünlüklər:</h3>
                <ul>
                <li>Təhsil alarkən maaş alırsınız (800-1200 EUR)</li>
                <li>İş təcrübəsi qazanırsınız</li>
                <li>Alman dili öyrənirsiniz</li>
                <li>İş təminatı yüksəkdir</li>
                <li>Təhsil haqqı yoxdur</li>
                </ul>
                
                <h3>Populyar sahələr:</h3>
                <p>Tibb bacısı, Mehmanxana işçisi, Aşpaz, IT mütəxəssis, Mexanik və s.</p>
                
                <p>BIG TIME Education ilə Ausbildung proqramına müraciət edin!</p>
                """,
                "news_type": "maraqlı",
                "is_published": True,
                "published_date": timezone.now().date(),
            },
        )
        if created:
            self.stdout.write(self.style.SUCCESS("✓ Maraqlı xəbər 3 əlavə edildi"))

        # Maraqlı xəbərlərə şəkil əlavə et
        self.stdout.write("\nMaraqlı xəbərlərə şəkillər əlavə edilir...")

        # Unsplash-dan təhsil mövzusunda şəkillər
        news_images = [
            (
                "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=800",
                "students_studying.jpg",
            ),
            (
                "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=800",
                "university_building.jpg",
            ),
            (
                "https://images.unsplash.com/photo-1498243691581-b145c3f54a5a?w=800",
                "education_abroad.jpg",
            ),
        ]

        for idx, (news, (url, filename)) in enumerate(
            zip([news1, news2, news3], news_images), 1
        ):
            if not news.image:
                image_file = self.download_image(url, filename)
                if image_file:
                    news.image = image_file
                    news.save()
                    self.stdout.write(
                        self.style.SUCCESS(f"  ✓ Xəbər {idx} şəkli əlavə edildi")
                    )

        # Qalereya şəkilləri əlavə et
        self.stdout.write("\nQalereya şəkilləri əlavə edilir...")

        gallery_images = [
            (
                "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=800",
                "gallery_1.jpg",
            ),
            (
                "https://images.unsplash.com/photo-1541339907198-e08756dedf3f?w=800",
                "gallery_2.jpg",
            ),
            (
                "https://images.unsplash.com/photo-1498243691581-b145c3f54a5a?w=800",
                "gallery_3.jpg",
            ),
            (
                "https://images.unsplash.com/photo-1517486808906-6ca8b3f04846?w=800",
                "gallery_4.jpg",
            ),
            (
                "https://images.unsplash.com/photo-1524178232363-1fb2b075b655?w=800",
                "gallery_5.jpg",
            ),
            (
                "https://images.unsplash.com/photo-1503676260728-1c00da094a0b?w=800",
                "gallery_6.jpg",
            ),
        ]

        for url, filename in gallery_images:
            # Yoxla ki, artıq yoxdur
            if not GalleryImage.objects.filter(
                image__icontains=filename.split(".")[0]
            ).exists():
                image_file = self.download_image(url, filename)
                if image_file:
                    GalleryImage.objects.create(
                        image=image_file,
                        is_active=True,
                        order=GalleryImage.objects.count() + 1,
                    )
                    self.stdout.write(
                        self.style.SUCCESS(f"  ✓ {filename} əlavə edildi")
                    )

        # Qalereya videoları əlavə et
        self.stdout.write("\nQalereya videoları əlavə edilir...")

        videos = [
            ("https://www.youtube.com/watch?v=dQw4w9WgXcQ", "Rusiyada təhsil haqqında"),
            ("https://www.youtube.com/watch?v=jNQXAC9IVRw", "Tələbə həyatı"),
        ]

        for video_url, title in videos:
            if not GalleryVideo.objects.filter(video_url=video_url).exists():
                GalleryVideo.objects.create(
                    video_url=video_url,
                    is_active=True,
                    order=GalleryVideo.objects.count() + 1,
                )
                self.stdout.write(
                    self.style.SUCCESS(f"  ✓ Video əlavə edildi: {title}")
                )

        self.stdout.write(
            self.style.SUCCESS("\n✅ Bütün nümunə məlumatlar uğurla əlavə edildi!")
        )
