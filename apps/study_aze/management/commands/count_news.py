from django.core.management.base import BaseCommand
from apps.study_aze.models import News


class Command(BaseCommand):
    help = "Count news articles"

    def handle(self, *args, **options):
        total_news = News.objects.count()
        azerbaijan_news = News.objects.filter(news_type="azerbaijan_education").count()
        bigtime_news = News.objects.filter(news_type="bigtime").count()
        partners_news = News.objects.filter(news_type="partners").count()

        self.stdout.write(f"Total news: {total_news}")
        self.stdout.write(f"Azerbaijan education news: {azerbaijan_news}")
        self.stdout.write(f"BigTime news: {bigtime_news}")
        self.stdout.write(f"Partners news: {partners_news}")
