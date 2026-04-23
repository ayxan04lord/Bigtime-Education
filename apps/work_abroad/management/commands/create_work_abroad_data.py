from django.core.management.base import BaseCommand
from apps.international_education.models import Country
from apps.work_abroad.models import WorkAbroadInfo


class Command(BaseCommand):
    help = "Xaricdə iş test məlumatları yaradır"

    def handle(self, *args, **options):
        self.stdout.write("Xaricdə iş test məlumatları yaradılır...")

        # Almaniya üçün iş məlumatı
        germany = Country.objects.filter(slug_az="almaniya").first()
        if germany:
            work_info, created = WorkAbroadInfo.objects.get_or_create(
                country=germany,
                defaults={
                    "title_az": "Almaniyada İş İmkanları və Karyera Perspektivləri",
                    "title_en": "Job Opportunities and Career Prospects in Germany",
                    "title_ru": "Возможности трудоустройства и карьерные перспективы в Германии",
                    "content_az": """
                    <h2>Almaniyada İş İmkanları</h2>
                    <p>Almaniya Avropanın ən güclü iqtisadiyyatına sahib ölkəsi olaraq, beynəlxalq mütəxəssislər üçün geniş iş imkanları təklif edir. Ölkədə xüsusilə mühəndislik, IT, tibb və maliyyə sahələrində yüksək ixtisaslı kadrlar axtarılır.</p>
                    
                    <h3>Əsas İş Sahələri</h3>
                    <ul>
                        <li><strong>Mühəndislik:</strong> Avtomobil sənayesi, maşınqayırma, kimya sənayesi</li>
                        <li><strong>İnformasiya Texnologiyaları:</strong> Proqram təminatı, kibertəhlükəsizlik, süni intellekt</li>
                        <li><strong>Tibb və Səhiyyə:</strong> Həkim, tibb bacısı, eczaçı</li>
                        <li><strong>Maliyyə:</strong> Bank işi, sığorta, investisiya məsləhətçiliği</li>
                        <li><strong>Təhsil:</strong> Universitet müəllimləri, tədqiqatçılar</li>
                    </ul>
                    
                    <h3>İş Axtarışı Prosesi</h3>
                    <p>Almaniyada iş axtarışı üçün aşağıdakı addımları izləmək lazımdır:</p>
                    <ol>
                        <li>CV və motivasiya məktubunun Alman standartlarına uyğun hazırlanması</li>
                        <li>Dil bilikləri - ən azı B2 səviyyəsində alman dili</li>
                        <li>Peşə ixtisasının tanınması (Anerkennung)</li>
                        <li>İş vizası və ya İş İcazəsi əldə edilməsi</li>
                    </ol>
                    
                    <h3>Maaş Səviyyələri</h3>
                    <p>Almaniyada orta maaşlar sahələrə görə dəyişir:</p>
                    <ul>
                        <li>Mühəndis: 50,000-80,000 EUR/il</li>
                        <li>IT mütəxəssisi: 45,000-75,000 EUR/il</li>
                        <li>Həkim: 60,000-120,000 EUR/il</li>
                        <li>Maliyyə mütəxəssisi: 40,000-70,000 EUR/il</li>
                    </ul>
                    
                    <h3>Yaşayış Şərtləri</h3>
                    <p>Almaniya yüksək yaşayış standartları, güclü sosial təminat sistemi və işçi hüquqlarının qorunması ilə tanınır. Ölkədə işləyənlər üçün:</p>
                    <ul>
                        <li>Pulsuz səhiyyə sistemi</li>
                        <li>İşsizlik sığortası</li>
                        <li>Təqaüd sistemi</li>
                        <li>İllik məzuniyyət (minimum 24 gün)</li>
                        <li>Analıq/Atalıq məzuniyyəti</li>
                    </ul>
                    """,
                    "meta_title_az": "Almaniyada İş İmkanları - Karyera və Maaş Məlumatları",
                    "meta_description_az": "Almaniyada iş imkanları, maaş səviyyələri, viza prosedurları və karyera perspektivləri haqqında ətraflı məlumat.",
                    "is_active": True,
                },
            )
            if created:
                self.stdout.write(f"Almaniya üçün iş məlumatı yaradıldı")

        # Türkiyə üçün iş məlumatı
        turkey = Country.objects.filter(slug_az="turkiye").first()
        if turkey:
            work_info, created = WorkAbroadInfo.objects.get_or_create(
                country=turkey,
                defaults={
                    "title_az": "Türkiyədə İş İmkanları və Karyera İmkanları",
                    "title_en": "Job Opportunities and Career Options in Turkey",
                    "title_ru": "Возможности трудоустройства и карьерные возможности в Турции",
                    "content_az": """
                    <h2>Türkiyədə İş İmkanları</h2>
                    <p>Türkiyə dinamik iqtisadiyyatı və strateji coğrafi mövqeyi ilə beynəlxalq mütəxəssislər üçün cəlbedici iş bazarı təklif edir. Ölkə xüsusilə turizm, tekstil, inşaat və IT sahələrində inkişaf edir.</p>
                    
                    <h3>Əsas İş Sahələri</h3>
                    <ul>
                        <li><strong>Turizm və Qonaqpərvərlik:</strong> Otel menecmenti, tur operatoru, restoran işi</li>
                        <li><strong>Tekstil və Moda:</strong> Dizayn, istehsal, ixrac</li>
                        <li><strong>İnşaat:</strong> Mühəndislik, layihələndirmə, tikinti</li>
                        <li><strong>İT və Texnologiya:</strong> Proqram təminatı, e-ticarət, rəqəmsal marketinq</li>
                        <li><strong>Təhsil:</strong> İngilis dili müəllimləri, beynəlxalq məktəblər</li>
                    </ul>
                    
                    <h3>İş Axtarışı</h3>
                    <p>Türkiyədə iş axtarışı üçün:</p>
                    <ol>
                        <li>Türk dili bilikləri (əsas ünsiyyət üçün)</li>
                        <li>İş icazəsi əldə edilməsi</li>
                        <li>Yerli iş portallarından istifadə</li>
                        <li>Şəbəkə qurmaq və əlaqələr</li>
                    </ol>
                    
                    <h3>Maaş Səviyyələri</h3>
                    <p>Türkiyədə orta maaşlar (TRY):</p>
                    <ul>
                        <li>Mühəndis: 8,000-15,000 TRY/ay</li>
                        <li>IT mütəxəssisi: 10,000-20,000 TRY/ay</li>
                        <li>Turizm meneceri: 6,000-12,000 TRY/ay</li>
                        <li>Müəllim: 5,000-10,000 TRY/ay</li>
                    </ul>
                    
                    <h3>Yaşayış</h3>
                    <p>Türkiyə nisbətən aşağı yaşayış xərcləri, isti iqlim və zəngin mədəniyyət ilə xarici işçilər üçün cəlbedicidir. İstanbul və Ankara kimi böyük şəhərlərdə daha çox iş imkanları mövcuddur.</p>
                    """,
                    "meta_title_az": "Türkiyədə İş İmkanları - Maaş və Karyera Məlumatları",
                    "meta_description_az": "Türkiyədə iş imkanları, maaş səviyyələri və karyera perspektivləri haqqında ətraflı məlumat.",
                    "is_active": True,
                },
            )
            if created:
                self.stdout.write(f"Türkiyə üçün iş məlumatı yaradıldı")

        self.stdout.write(
            self.style.SUCCESS("Xaricdə iş test məlumatları uğurla yaradıldı!")
        )
