from django.core.management.base import BaseCommand
from apps.study_aze.models import News
from datetime import date, time


class Command(BaseCommand):
    help = "Add sample news for testing pagination"

    def handle(self, *args, **options):
        # Xəbər 1: QS 2026 reytinqi
        news1 = News.objects.create(
            news_type="azerbaijan_education",
            title_az="Azərbaycan universitetləri QS 2026 qlobal reytinqinə daxil oldu",
            title_en="Azerbaijani universities included in QS 2026 global ranking",
            title_ru="Азербайджанские университеты вошли в глобальный рейтинг QS 2026",
            description_az="İlk dəfə olaraq Azərbaycandan 9 universitet QS 2026 qlobal reytinqinə daxil olub. Bu göstərici keçən illə müqayisədə 3 dəfə artıb.",
            description_en="For the first time, 9 universities from Azerbaijan were included in the QS 2026 global ranking. This indicator has increased 3 times compared to last year.",
            description_ru="Впервые 9 университетов из Азербайджана были включены в глобальный рейтинг QS 2026. Этот показатель увеличился в 3 раза по сравнению с прошлым годом.",
            content_az="""3 oktyabr tarixində "QS 2026" qlobal reytinqinə daxil olan Azərbaycan universitetlərinin mükafatlandırılma mərasimi keçirilib.

Tədbirdə Elm və Təhsil Nazirliyinin müavini Həsən Həsənli, Elm və Ali Təhsil üzrə Dövlət Agentliyinin direktoru Ülkər Səttarova, aparıcı universitetlərimizin rəhbər heyəti və QS agentliyinin regional direktoru Sergey Xristolyubov iştirak ediblər.

Qeyd edək ki, bu ilin iyun ayında elan edilən "QS 2026" qlobal reytinqinə ilk dəfə olaraq Azərbaycandan 9 universitet daxil olub. Bu göstərici keçən illə müqayisədə 3 dəfə artıb. Eyni zamanda, Azərbaycandan həmin reytinqə daxil olan universitetlərin sayı digər Cənubi Qafqaz ölkələrindən bu reytinqə daxil olan universitetlərin ümumi sayından 3 dəfə çoxdur.

Bu nailiyyət Azərbaycan təhsil sisteminin beynəlxalq səviyyədə tanınmasının və keyfiyyətinin artmasının göstəricisidir.""",
            content_en="""On October 3, an award ceremony was held for Azerbaijani universities included in the "QS 2026" global ranking.

The event was attended by Deputy Minister of Science and Education Hasan Hasanli, Director of the State Agency for Science and Higher Education Ulkar Sattarova, the management team of our leading universities and the regional director of the QS agency Sergey Khristolyubov.

It should be noted that for the first time, 9 universities from Azerbaijan were included in the "QS 2026" global ranking, which was announced in June of this year. This indicator has increased 3 times compared to last year. At the same time, the number of universities from Azerbaijan included in the mentioned ranking is 3 times more than the total number of universities from other South Caucasus countries included in this ranking.

This achievement is an indicator of the international recognition and quality improvement of the Azerbaijan education system.""",
            content_ru="""3 октября состоялась церемония награждения азербайджанских университетов, включенных в глобальный рейтинг "QS 2026".

В мероприятии приняли участие заместитель министра науки и образования Гасан Гасанлы, директор Государственного агентства по науке и высшему образованию Улькяр Саттарова, руководство ведущих университетов и региональный директор агентства QS Сергей Христолюбов.

Следует отметить, что впервые 9 университетов из Азербайджана были включены в глобальный рейтинг "QS 2026", который был объявлен в июне этого года. Этот показатель увеличился в 3 раза по сравнению с прошлым годом. В то же время количество университетов из Азербайджана, включенных в упомянутый рейтинг, в 3 раза больше общего количества университетов из других стран Южного Кавказа, включенных в этот рейтинг.

Это достижение является показателем международного признания и повышения качества системы образования Азербайджана.""",
            published_date=date(2025, 10, 3),
            published_time=time(14, 30),
            is_published=True,
            is_featured=True,
            meta_title_az="Azərbaycan universitetləri QS 2026 reytinqində - BIG TIME Education",
            meta_description_az="İlk dəfə olaraq Azərbaycandan 9 universitet QS 2026 qlobal reytinqinə daxil olub. Təhsil sistemimizin beynəlxalq tanınması.",
        )

        # Xəbər 2: UNEC İnkluziv Təhsil İli
        news2 = News.objects.create(
            news_type="azerbaijan_education",
            title_az='UNEC-də 2025-ci il "İnkluziv Təhsil İli" elan edilib',
            title_en='2025 Declared as the "UNEC Year of Inclusive Education"',
            title_ru='2025 год объявлен "Годом инклюзивного образования UNEC"',
            description_az='Azərbaycan Dövlət İqtisad Universiteti (UNEC) İnkluziv Təhsil Mərkəzinin yaradılmasının 10 illiyinə həsr olunaraq 2025-ci ili "UNEC İnkluziv Təhsil İli" elan edib.',
            description_en='The Azerbaijan State University of Economics (UNEC) has officially declared 2025 as the "UNEC Year of Inclusive Education" in honor of the 10th anniversary of the establishment of the UNEC Inclusive Education Center.',
            description_ru='Азербайджанский государственный экономический университет (UNEC) официально объявил 2025 год "Годом инклюзивного образования UNEC" в честь 10-летия создания Центра инклюзивного образования UNEC.',
            content_az="""Azərbaycan Dövlət İqtisad Universiteti (UNEC) İnkluziv Təhsil Mərkəzinin yaradılmasının 10 illiyinə həsr olunaraq 2025-ci ili "UNEC İnkluziv Təhsil İli" elan edib.

Bu mühüm il ərzində inluziv təhsilin inkişafına yönəlmiş müxtəlif tədbirlər və təşəbbüslər həyata keçiriləcək. Məqsəd məhdudiyyətli şəxslərin təhsil prosesində iştirakını artırmaq və onların sosial həyata inteqrasiyasını təşviq etməkdir.

Təsdiq edilmiş fəaliyyət planına əsasən, inluziv ali təhsil haqqında kitab təqdimatları, məhdudiyyətli şəxslərin yaratdığı əl işlərinin sərgisi, müasir inluziv təhsil metodları üzrə təlim sessiyaları və TEDx İnkluziv Forumunun təşkili planlaşdırılır.

Bundan əlavə, UNEC İnkluziv Könüllülər Təşkilatı inluziv təhsilin təbliği üçün müxtəlif təşəbbüslər həyata keçirəcək. Digər ali təhsil müəssisələri ilə əməkdaşlıq çərçivəsində "İnkluziv Təhsil" mövzusunda birgə seminarlar, konfranslar, təlim sessiyaları və seminarlar keçiriləcək.

Həmçinin məhdudiyyətli şəxslərin təhsil imkanlarının yaxşılaşdırılması və onların sosial inteqrasiyasının gücləndirilməsi məsələləri müzakirə ediləcək.""",
            content_en="""The Azerbaijan State University of Economics (UNEC) has officially declared 2025 as the "UNEC Year of Inclusive Education" in honor of the 10th anniversary of the establishment of the UNEC Inclusive Education Center.

This milestone year will feature a variety of events and initiatives aimed at fostering the development of inclusive education, enhancing the participation of individuals with disabilities in the educational process, and promoting their integration into social life.

As part of the approved action plan, activities such as book presentations on inclusive higher education, exhibitions of handicrafts created by individuals with disabilities, training sessions on modern inclusive education methods, and the organization of a TEDx Inclusive Forum are planned.

Additionally, the UNEC Inclusive Volunteers Organization will undertake various initiatives to advocate for inclusive education. Collaborative seminars, conferences, training sessions, and workshops on the theme of "Inclusive Education" will be held in partnership with other higher education institutions.

Discussions will also focus on improving educational opportunities for individuals with disabilities and enhancing their social integration. Furthermore, informational electronic booklets, video materials, and a range of engaging projects and updates on inclusive education will be disseminated to a wider audience.""",
            content_ru="""Азербайджанский государственный экономический университет (UNEC) официально объявил 2025 год "Годом инклюзивного образования UNEC" в честь 10-летия создания Центра инклюзивного образования UNEC.

Этот знаменательный год будет включать различные мероприятия и инициативы, направленные на развитие инклюзивного образования, повышение участия людей с ограниченными возможностями в образовательном процессе и содействие их интеграции в социальную жизнь.

В рамках утвержденного плана действий планируются такие мероприятия, как презентации книг по инклюзивному высшему образованию, выставки изделий ручной работы, созданных людьми с ограниченными возможностями, тренинги по современным методам инклюзивного образования и организация TEDx Inclusive Forum.

Кроме того, Организация инклюзивных волонтеров UNEC предпримет различные инициативы по пропаганде инклюзивного образования. В партнерстве с другими высшими учебными заведениями будут проводиться совместные семинары, конференции, тренинги и мастер-классы на тему "Инклюзивное образование".

Обсуждения также будут сосредоточены на улучшении образовательных возможностей для людей с ограниченными возможностями и усилении их социальной интеграции.""",
            published_date=date(2025, 1, 15),
            published_time=time(10, 0),
            is_published=True,
            is_featured=False,
            meta_title_az="UNEC 2025-ci ili İnkluziv Təhsil İli elan etdi - BIG TIME Education",
            meta_description_az="UNEC İnkluziv Təhsil Mərkəzinin 10 illiyinə həsr olunaraq 2025-ci il İnkluziv Təhsil İli elan edilib.",
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created 2 news articles:\n"
                f"1. {news1.title_az}\n"
                f"2. {news2.title_az}"
            )
        )
