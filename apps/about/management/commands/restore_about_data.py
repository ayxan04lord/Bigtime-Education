from django.core.management.base import BaseCommand
from apps.about.models import Partner, StudentTestimonial, SuccessStory


class Command(BaseCommand):
    help = "Partnyorlar, tələbə rəyləri və uğur hekayələri məlumatlarını bərpa edir"

    def handle(self, *args, **kwargs):
        self.stdout.write("Məlumatlar bərpa edilir...\n")

        # Partnyorlar
        self.stdout.write("Partnyorlar yenilənir...")
        partners_data = [
            {
                "name_az": "Moskva Dövlət Universiteti",
                "name_en": "Moscow State University",
                "name_ru": "Московский государственный университет",
            },
            {
                "name_az": "Sankt-Peterburq Dövlət Universiteti",
                "name_en": "Saint Petersburg State University",
                "name_ru": "Санкт-Петербургский государственный университет",
            },
            {
                "name_az": "RUDN Universiteti",
                "name_en": "RUDN University",
                "name_ru": "Российский университет дружбы народов",
            },
            {
                "name_az": "Kazan Federal Universiteti",
                "name_en": "Kazan Federal University",
                "name_ru": "Казанский федеральный университет",
            },
            {
                "name_az": "Tomsk Dövlət Universiteti",
                "name_en": "Tomsk State University",
                "name_ru": "Томский государственный университет",
            },
            {
                "name_az": "Novosibirsk Dövlət Universiteti",
                "name_en": "Novosibirsk State University",
                "name_ru": "Новосибирский государственный университет",
            },
        ]

        partners = Partner.objects.all().order_by("id")
        for partner, data in zip(partners, partners_data):
            partner.name_az = data["name_az"]
            partner.name_en = data["name_en"]
            partner.name_ru = data["name_ru"]
            partner.save()
            self.stdout.write(self.style.SUCCESS(f"  ✓ {data['name_az']} yeniləndi"))

        # Tələbə rəyləri
        self.stdout.write("\nTələbə rəyləri yenilənir...")
        testimonials_data = [
            {
                "student_name_az": "Nigar Əliyeva",
                "student_name_en": "Nigar Aliyeva",
                "student_name_ru": "Нигяр Алиева",
                "university_az": "Moskva Dövlət Universiteti",
                "university_en": "Moscow State University",
                "university_ru": "МГУ",
                "review_az": "BIG TIME Education sayəsində Moskvada təhsil almaq arzum gerçəkləşdi. Hər addımda mənə kömək etdilər və indi burada çox xoşbəxtəm!",
                "review_en": "Thanks to BIG TIME Education, my dream of studying in Moscow came true. They helped me every step of the way and I'm very happy here now!",
                "review_ru": "Благодаря BIG TIME Education моя мечта учиться в Москве сбылась. Они помогали мне на каждом шагу, и теперь я здесь очень счастлива!",
            },
            {
                "student_name_az": "Rəşad Məmmədov",
                "student_name_en": "Rashad Mammadov",
                "student_name_ru": "Рашад Мамедов",
                "university_az": "Sankt-Peterburq Dövlət Universiteti",
                "university_en": "Saint Petersburg State University",
                "university_ru": "СПбГУ",
                "review_az": "Peşəkar komanda, sürətli xidmət və keyfiyyətli dəstək. Rusiyada təhsil almaq istəyənlərə tövsiyə edirəm!",
                "review_en": "Professional team, fast service and quality support. I recommend it to anyone who wants to study in Russia!",
                "review_ru": "Профессиональная команда, быстрое обслуживание и качественная поддержка. Рекомендую всем, кто хочет учиться в России!",
            },
            {
                "student_name_az": "Leyla Həsənova",
                "student_name_en": "Leyla Hasanova",
                "student_name_ru": "Лейла Гасанова",
                "university_az": "RUDN Universiteti",
                "university_en": "RUDN University",
                "university_ru": "РУДН",
                "review_az": "Tibb fakültəsində oxuyuram və çox məmnunam. BIG TIME-ın köməyi olmasa bu qədər asan olmazdı.",
                "review_en": "I study at the Faculty of Medicine and I am very satisfied. It wouldn't have been so easy without BIG TIME's help.",
                "review_ru": "Учусь на медицинском факультете и очень довольна. Без помощи BIG TIME это было бы не так легко.",
            },
            {
                "student_name_az": "Elvin Quliyev",
                "student_name_en": "Elvin Guliyev",
                "student_name_ru": "Эльвин Гулиев",
                "university_az": "Kazan Federal Universiteti",
                "university_en": "Kazan Federal University",
                "university_ru": "КФУ",
                "review_az": "Kazanda təhsil almaq əla təcrübədir. Şəhər gözəl, universitet güclü, BIG TIME isə hər şeyi mükəmməl təşkil etdi.",
                "review_en": "Studying in Kazan is a great experience. The city is beautiful, the university is strong, and BIG TIME organized everything perfectly.",
                "review_ru": "Учиться в Казани - отличный опыт. Город красивый, университет сильный, а BIG TIME все организовал идеально.",
            },
            {
                "student_name_az": "Aynur İsmayılova",
                "student_name_en": "Aynur Ismayilova",
                "student_name_ru": "Айнур Исмаилова",
                "university_az": "Tomsk Dövlət Universiteti",
                "university_en": "Tomsk State University",
                "university_ru": "ТГУ",
                "review_az": "İnformatika ixtisası üzrə təhsil alıram. Universitetin laboratoriyaları və müəllimləri əladır!",
                "review_en": "I am studying Computer Science. The university's laboratories and teachers are excellent!",
                "review_ru": "Учусь по специальности информатика. Лаборатории и преподаватели университета отличные!",
            },
            {
                "student_name_az": "Orxan Bayramov",
                "student_name_en": "Orkhan Bayramov",
                "student_name_ru": "Орхан Байрамов",
                "university_az": "Novosibirsk Dövlət Universiteti",
                "university_en": "Novosibirsk State University",
                "university_ru": "НГУ",
                "review_az": "Fizika-riyaziyyat fakültəsində oxuyuram. BIG TIME Education ilə əməkdaşlıq etdiyimə çox şadam!",
                "review_en": "I study at the Faculty of Physics and Mathematics. I am very glad that I cooperated with BIG TIME Education!",
                "review_ru": "Учусь на физико-математическом факультете. Очень рад, что сотрудничал с BIG TIME Education!",
            },
        ]

        testimonials = StudentTestimonial.objects.all().order_by("id")
        for testimonial, data in zip(testimonials, testimonials_data):
            for key, value in data.items():
                setattr(testimonial, key, value)
            testimonial.save()
            self.stdout.write(
                self.style.SUCCESS(f"  ✓ {data['student_name_az']} yeniləndi")
            )

        # Uğur hekayələri
        self.stdout.write("\nUğur hekayələri yenilənir...")
        success_stories_data = [
            {
                "name_az": "Əli Məmmədov",
                "name_en": "Ali Mammadov",
                "name_ru": "Али Мамедов",
                "university_az": "Moskva Dövlət Universiteti",
                "university_en": "Moscow State University",
                "university_ru": "МГУ",
                "education_years": "2018-2022",
                "review_az": "MGU-da iqtisadiyyat ixtisası üzrə təhsil aldım. İndi Moskvada beynəlxalq şirkətdə işləyirəm. BIG TIME Education mənim həyatımı dəyişdi!",
                "review_en": "I studied economics at MSU. Now I work for an international company in Moscow. BIG TIME Education changed my life!",
                "review_ru": "Я изучал экономику в МГУ. Сейчас работаю в международной компании в Москве. BIG TIME Education изменил мою жизнь!",
            },
            {
                "name_az": "Səbinə Həsənova",
                "name_en": "Sabina Hasanova",
                "name_ru": "Сабина Гасанова",
                "university_az": "Sankt-Peterburq Dövlət Universiteti",
                "university_en": "Saint Petersburg State University",
                "university_ru": "СПбГУ",
                "education_years": "2017-2021",
                "review_az": "Filologiya fakültəsini bitirdim və indi tərcüməçi kimi çalışıram. Peterburqda təhsil almaq ən yaxşı qərarım idi.",
                "review_en": "I graduated from the Faculty of Philology and now work as a translator. Studying in St. Petersburg was my best decision.",
                "review_ru": "Я окончила филологический факультет и теперь работаю переводчиком. Учеба в Петербурге была моим лучшим решением.",
            },
            {
                "name_az": "Tural Əliyev",
                "name_en": "Tural Aliyev",
                "name_ru": "Турал Алиев",
                "university_az": "RUDN Universiteti",
                "university_en": "RUDN University",
                "university_ru": "РУДН",
                "education_years": "2019-2025",
                "review_az": "Tibb fakültəsində oxuyuram, 6-cı kursda. Praktika imkanları əladır, müəllimlərdən çox şey öyrənirəm.",
                "review_en": "I study at the Faculty of Medicine, 6th year. The internship opportunities are excellent, I learn a lot from the teachers.",
                "review_ru": "Учусь на медицинском факультете, 6 курс. Возможности практики отличные, многому учусь у преподавателей.",
            },
            {
                "name_az": "Günel Quliyeva",
                "name_en": "Gunel Guliyeva",
                "name_ru": "Гюнель Гулиева",
                "university_az": "Kazan Federal Universiteti",
                "university_en": "Kazan Federal University",
                "university_ru": "КФУ",
                "education_years": "2016-2020",
                "review_az": "Jurnalistika ixtisası üzrə təhsil aldım. İndi Bakıda tanınmış media şirkətində işləyirəm.",
                "review_en": "I studied journalism. Now I work for a well-known media company in Baku.",
                "review_ru": "Я изучала журналистику. Сейчас работаю в известной медиа-компании в Баку.",
            },
            {
                "name_az": "Cavid Məmmədov",
                "name_en": "Javid Mammadov",
                "name_ru": "Джавид Мамедов",
                "university_az": "Tomsk Dövlət Universiteti",
                "university_en": "Tomsk State University",
                "university_ru": "ТГУ",
                "education_years": "2018-2022",
                "review_az": "Kompüter elmləri üzrə magistr dərəcəsi aldım. İndi IT şirkətində proqramçı kimi çalışıram.",
                "review_en": "I got a master's degree in computer science. Now I work as a programmer in an IT company.",
                "review_ru": "Получил степень магистра по компьютерным наукам. Сейчас работаю программистом в IT-компании.",
            },
            {
                "name_az": "Aysel Hüseynova",
                "name_en": "Aysel Huseynova",
                "name_ru": "Айсель Гусейнова",
                "university_az": "Novosibirsk Dövlət Universiteti",
                "university_en": "Novosibirsk State University",
                "university_ru": "НГУ",
                "education_years": "2017-2021",
                "review_az": "Biologiya ixtisası üzrə təhsil aldım və indi elmi tədqiqatlarla məşğulam. Rusiyada təhsil mənim üçün əla imkan oldu.",
                "review_en": "I studied biology and now I am engaged in scientific research. Studying in Russia was a great opportunity for me.",
                "review_ru": "Я изучала биологию и теперь занимаюсь научными исследованиями. Учеба в России стала для меня отличной возможностью.",
            },
        ]

        stories = SuccessStory.objects.all().order_by("id")
        for story, data in zip(stories, success_stories_data):
            for key, value in data.items():
                setattr(story, key, value)
            story.save()
            self.stdout.write(self.style.SUCCESS(f"  ✓ {data['name_az']} yeniləndi"))

        self.stdout.write(
            self.style.SUCCESS("\n✅ Bütün məlumatlar uğurla bərpa edildi!")
        )
