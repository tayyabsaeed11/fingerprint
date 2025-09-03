from django.urls import path
from .views import *

urlpatterns = [
    path('themes/', ThemeList.as_view(), name="all-themes"),
    path('wallpapers/', WallpaperList.as_view(), name="all-wallpapers"),
    path('animations/', AnimationList.as_view(), name="all-animations"),

    path('themes/v2/', ThemeListV2.as_view(), name="all-themes"),
    path('wallpapers/v2/', WallpaperListV2.as_view(), name="all-wallpapers"),
    path('animations/v2/', AnimationListV2.as_view(), name="all-animations"),
    path('user/stats/', UserStatsList.as_view(), name="all-user-stats"),
]