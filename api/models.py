from django.db import models
import sys
from PIL import Image
from io import BytesIO
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.contrib.auth.models import User
# Create your models here.


class Wallpaper(models.Model):
    title = models.CharField(max_length=500, blank=True, null=True)
    desc = models.TextField(blank=True, null=True)
    width = models.PositiveIntegerField(blank=True, null=True)
    height = models.PositiveIntegerField(blank=True, null=True)
    thumbnail = models.ImageField(upload_to='uploads/wallpaper/thumbnails/', blank=True, null=False)
    wallpaper = models.ImageField(upload_to='uploads/wallpaper/wallpapers/', blank=False, null=False)
    is_premium = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        try:
            if self.title is None:
                return f"{self.desc}"
            else:
                return f"{self.title}"
        except:
            return self.id

    def save(self, **kwargs):
        # output_size = (300, 169)
        output_thumb = BytesIO()

        img = Image.open(self.wallpaper)
        img_name = self.wallpaper.name.split('.')[0]

        # if img.height > 300 or img.width > 300:
        #     img.thumbnail(output_size)
        img.save(output_thumb, format='WEBP', quality=30)

        self.thumbnail = InMemoryUploadedFile(output_thumb, 'ImageField', f"{img_name}_thumb.webp", 'image/webp',
                                               sys.getsizeof(output_thumb), None)
        self.height = img.height
        self.width = img.width
        super(Wallpaper, self).save()


class Animation(models.Model):
    title = models.CharField(max_length=500, blank=True, null=True)
    desc = models.TextField(blank=True, null=True)
    thumbnail = models.ImageField(upload_to='uploads/animation/thumbnails/', blank=True, null=True)
    animation = models.FileField(upload_to='uploads/animation/animations', blank=False, null=False)
    is_premium = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        try:
            if self.title is None:
                return f"{self.desc}"
            else:
                return f"{self.title}"
        except:
            return self.id


class WallpaperAnimation(models.Model):
    title = models.CharField(max_length=500, blank=True, null=True)
    desc = models.TextField(blank=True, null=True)
    # thumbnail = models.ManyToManyField(upload_to='uploads/theme/thumbnails/', blank=True, null=True)
    themes = models.ManyToManyField(to='Wallpaper', through='Theme', blank=False, null=False)
    # wallpaper = models.ManyToManyField(to='Wallpaper', blank=False, null=False)
    is_premium = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        try:
            if self.title is None:
                return f"{self.desc}"
            else:
                return f"{self.title}"
        except:
            return self.id


class Theme(models.Model):
    wallpaper = models.ForeignKey(to=Wallpaper, on_delete=models.SET_NULL, blank=True, null=True)
    animation = models.ForeignKey(to=Animation, on_delete=models.SET_NULL, blank=True, null=True)
    thumbnail = models.ImageField(upload_to='uploads/theme/thumbnails/', blank=True, null=True)
    theme_info = models.ForeignKey(to='WallpaperAnimation', on_delete=models.SET_NULL, blank=True, null=True)
    is_premium = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # def __str__(self):
    #     try:
    #         if not self.theme_info:
    #             return f"{self.wallpaper.title}-{self.animation.title}"
    #         else:
    #             return f"{self.theme_info.title}"
    #     except  Exception as e:
    #         print("ERROR IN MODELS STR: ", str(e))
    #         return self.id


class UserStats(models.Model):
    # user = models.ForeignKey(User, on_delete=models.CASCADE, blank=True)
    user_id = models.CharField(max_length=200, blank=True)
    generations = models.PositiveIntegerField(default=2)
    consumed = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user_id