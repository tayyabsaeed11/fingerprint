from rest_framework import serializers
from .models import *


class AnimationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animation
        fields = ['id', 'animation']


class AnimationSerializerV2(serializers.ModelSerializer):
    class Meta:
        model = Animation
        fields = ['id', 'animation', 'is_premium']


class WallpaperSerializer(serializers.ModelSerializer):

    class Meta:
        model = Wallpaper
        fields = ['id', 'thumbnail', 'wallpaper']


class WallpaperSerializerV2(serializers.ModelSerializer):

    class Meta:
        model = Wallpaper
        fields = ['id', 'thumbnail', 'wallpaper', 'is_premium']


class WallpaperAnimationSerializer(serializers.ModelSerializer):

    class Meta:
        model = WallpaperAnimation
        fields = ['id','title', 'desc', 'is_premium']


class ThemeSerializer(serializers.ModelSerializer):
    wallpaper = WallpaperSerializer(required=False)
    animation = AnimationSerializer(required=False)
    theme_info = WallpaperAnimationSerializer(required=False)

    class Meta:
        model = Theme
        fields = ['id', 'theme_info', 'animation', 'wallpaper', 'thumbnail']

    # def to_representation(self, instance):
    #     data = super().to_representation(instance)
    #     return {
    #         'title': data.get('theme_info').get('title', ''),
    #         'desc': data.get('theme_info').get('desc', ''),
    #         'thumbnail': data.get('thumbnail'),
    #         'animations': data.get('animation').get('animation', ""),
    #         'wallpaper': {
    #             'wallpaper': data.get('wallpaper').get('wallpaper', ""),
    #             "thumbnail": data.get('wallpaper').get('thumbnail', "")
    #         },
    #         'is_premium': data.get('theme_info').get('is_premium', False),
    #     }


class ThemeSerializerV2(serializers.ModelSerializer):
    wallpaper = WallpaperSerializerV2(required=False)
    animation = AnimationSerializerV2(required=False)
    theme_info = WallpaperAnimationSerializer(required=False)

    class Meta:
        model = Theme
        fields = ['id', 'theme_info', 'animation', 'wallpaper', 'thumbnail', 'is_premium']


class UserStatsSerializers(serializers.ModelSerializer):
    generations = serializers.IntegerField(required=False, allow_null=True)
    consumed = serializers.IntegerField(required=False, allow_null=True)

    class Meta:
        model = UserStats
        fields = ['user_id', 'generations', 'consumed']

