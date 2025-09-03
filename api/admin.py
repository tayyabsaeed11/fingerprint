from django.contrib import admin
from .models import *


@admin.register(Theme)
class ThemeAdmin(admin.ModelAdmin):
    # Display fields in list view
    list_display = (
            'id', 'display_title', 'wallpaper', 'animation', 'theme_info', 'is_premium',
            'is_active', 'created_at','updated_at'
    )

    list_filter = ('is_premium', 'is_active', 'created_at')
    search_fields = ('theme_info__title', 'wallpaper__title', 'animation__title')
    readonly_fields = ('created_at', 'updated_at', 'thumbnail')
    ordering = ('-created_at',)
    fields = ('wallpaper', 'animation', 'theme_info', 'is_premium', 'is_active')

    def display_title(self, obj):
        return obj.__str__()

    display_title.short_description = 'Theme Title'

# admin.site.register(Theme, ThemeAdmin)
admin.site.register(Animation)
admin.site.register(Wallpaper)
admin.site.register(WallpaperAnimation)
admin.site.register(UserStats)