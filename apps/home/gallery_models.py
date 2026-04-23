from django.db import models


class GalleryImage(models.Model):
    """Qalereya şəkilləri"""

    image = models.ImageField(upload_to="gallery/images/", verbose_name="Şəkil")
    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Qalereya Şəkli"
        verbose_name_plural = "Qalereya Şəkilləri"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return f"Şəkil #{self.id}"


class GalleryVideo(models.Model):
    """Qalereya videoları"""

    # Video URL (YouTube, Vimeo və s.)
    video_url = models.URLField(
        verbose_name="Video URL",
        help_text="YouTube, Vimeo və ya digər video platformasından link",
    )

    # Thumbnail (əgər yoxdursa, video-dan avtomatik götürüləcək)
    thumbnail = models.ImageField(
        upload_to="gallery/videos/thumbnails/",
        verbose_name="Thumbnail",
        blank=True,
        null=True,
    )

    order = models.PositiveIntegerField(default=0, verbose_name="Sıralama")
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Qalereya Videosu"
        verbose_name_plural = "Qalereya Videoları"
        ordering = ["order", "-created_at"]

    def __str__(self):
        return f"Video #{self.id}"

    def get_embed_url(self):
        """YouTube və Vimeo linkini embed formatına çevir"""
        if "youtube.com" in self.video_url or "youtu.be" in self.video_url:
            # YouTube
            if "youtu.be/" in self.video_url:
                video_id = self.video_url.split("youtu.be/")[1].split("?")[0]
            else:
                video_id = self.video_url.split("v=")[1].split("&")[0]
            return f"https://www.youtube.com/embed/{video_id}"
        elif "vimeo.com" in self.video_url:
            # Vimeo
            video_id = self.video_url.split("vimeo.com/")[1].split("?")[0]
            return f"https://player.vimeo.com/video/{video_id}"
        return self.video_url
