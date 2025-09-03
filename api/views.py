from .functions import *
from django.http import JsonResponse
from fingerprint.pagination import *
from .serializers import *
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework import status
from .models import *


class ThemeList(APIView, CustomPagination):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, **kwargs):
        try:
            data = request.GET
            # cat = data.get("category_id", None)
            premium = data.get("premium", None)
            latest = data.get("latest", None)
            theme_info = data.get('theme_combination_id', None)
            # wp_title = data.get("wp_title", None)
            # tags = data.get("tags", None)

            if premium and latest:
                return self.get_failed_paginated_response('Multi param filtering not allowed!',
                                                          status.HTTP_400_BAD_REQUEST)

            if premium:

                themes = Theme.objects.filter(
                    theme_info__is_premium=True,
                    theme_info__is_deleted=False,
                    theme_info__is_active=True
                ).order_by('?')
            elif latest:

                themes = Theme.objects.filter(
                    #theme_info__is_premium=False,
                    theme_info__is_deleted=False,
                    theme_info__is_active=True
                ).order_by('-created_at')
            # elif wp_title:
            #     wallpapers = Wallpaper.objects.filter(title__icontains=wp_title, is_deleted=False).order_by('?')
            elif theme_info:

                themes = Theme.objects.filter(
                    theme_info_id=theme_info,
                    theme_info__is_premium=False,
                    theme_info__is_deleted=False,
                    theme_info__is_active=True
                ).order_by('?')
            else:

                themes = Theme.objects.filter(
                    is_active=True
                ).order_by('?')
            paginated_videos = self.paginate_queryset(themes, request)
            serializer = ThemeSerializer(paginated_videos, many=True)
            return self.get_paginated_response(serializer.data)

        except Exception as e:
            print(f"{e}")
            return self.get_failed_paginated_response("Something went wrong!", status.HTTP_400_BAD_REQUEST)


class WallpaperList(APIView, CustomPagination):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, **kwargs):
        try:
            data = request.GET
            # cat = data.get("category_id", None)
            premium = data.get("premium", None)
            latest = data.get("latest", None)
            # wp_title = data.get("wp_title", None)
            # tags = data.get("tags", None)

            if premium and latest:
                return self.get_failed_paginated_response('Multi param filtering not allowed!',
                                                          status.HTTP_400_BAD_REQUEST)

            if premium:
                wallpapers = Wallpaper.objects.filter(
                    is_premium=premium,
                    is_deleted=False,
                    is_active=True
                ).order_by('?')
            elif latest:
                wallpapers = Wallpaper.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('-created_at')
            # elif wp_title:
            #     wallpapers = Wallpaper.objects.filter(title__icontains=wp_title, is_deleted=False).order_by('?')
            else:
                wallpapers = Wallpaper.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('?')
            paginated_videos = self.paginate_queryset(wallpapers, request)
            serializer = WallpaperSerializer(paginated_videos, many=True)
            return self.get_paginated_response(serializer.data)

        except Exception as e:
            print(f"{e}")
            return self.get_failed_paginated_response("Something went wrong!", status.HTTP_400_BAD_REQUEST)


class AnimationList(APIView, CustomPagination):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, **kwargs):
        try:
            data = request.GET
            # cat = data.get("category_id", None)
            premium = data.get("premium", None)
            latest = data.get("latest", None)
            # wp_title = data.get("wp_title", None)
            # tags = data.get("tags", None)

            if premium and latest:
                return self.get_failed_paginated_response('Multi param filtering not allowed!',
                                                          status.HTTP_400_BAD_REQUEST)

            if premium:
                animations = Animation.objects.filter(
                    is_premium=premium,
                    is_deleted=False,
                    is_active=True
                ).order_by('?')
            elif latest:
                animations = Animation.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('-created_at')
            # elif wp_title:
            #     wallpapers = Wallpaper.objects.filter(title__icontains=wp_title, is_deleted=False).order_by('?')
            else:
                animations = Animation.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('?')
            paginated_videos = self.paginate_queryset(animations, request)
            serializer = AnimationSerializer(paginated_videos, many=True)
            return self.get_paginated_response(serializer.data)

        except Exception as e:
            print(f"{e}")
            return self.get_failed_paginated_response("Something went wrong!", status.HTTP_400_BAD_REQUEST)

####################################################################


class ThemeListV2(APIView, CustomPagination):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, **kwargs):
        try:
            data = request.GET
            # cat = data.get("category_id", None)
            premium = data.get("premium", None)
            latest = data.get("latest", None)
            theme_info = data.get('theme_combination_id', None)
            # wp_title = data.get("wp_title", None)
            # tags = data.get("tags", None)

            if premium and latest:
                return self.get_failed_paginated_response('Multi param filtering not allowed!',
                                                          status.HTTP_400_BAD_REQUEST)

            if premium:

                themes = Theme.objects.filter(
                    theme_info__is_premium=premium,
                    theme_info__is_deleted=False,
                    theme_info__is_active=True
                ).order_by('?')

            elif latest:

                themes = Theme.objects.filter(
                    theme_info__is_deleted=False,
                    theme_info__is_active=True
                ).order_by('-created_at')
                paginated_videos = self.paginate_queryset(themes, request)
                serializer = ThemeSerializerV2(paginated_videos, many=True)
                return self.get_paginated_response(serializer.data)
            # elif wp_title:
            #     wallpapers = Wallpaper.objects.filter(title__icontains=wp_title, is_deleted=False).order_by('?')
            elif theme_info:

                themes = Theme.objects.filter(
                    theme_info_id=theme_info,
                    theme_info__is_premium=False,
                    theme_info__is_deleted=False,
                    theme_info__is_active=True
                ).order_by('?')
            else:

                themes = Theme.objects.filter(
                    is_active=True
                ).order_by('?')
            paginated_videos = self.paginate_queryset(themes, request)
            serializer = ThemeSerializer(paginated_videos, many=True)
            return self.get_paginated_response(serializer.data)

        except Exception as e:
            print(f"{e}")
            return self.get_failed_paginated_response("Something went wrong!", status.HTTP_400_BAD_REQUEST)


class WallpaperListV2(APIView, CustomPagination):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, **kwargs):
        try:
            data = request.GET
            # cat = data.get("category_id", None)
            premium = data.get("premium", None)
            latest = data.get("latest", None)
            # wp_title = data.get("wp_title", None)
            # tags = data.get("tags", None)

            if premium and latest:
                return self.get_failed_paginated_response('Multi param filtering not allowed!',
                                                          status.HTTP_400_BAD_REQUEST)

            if premium:
                wallpapers = Wallpaper.objects.filter(
                    is_premium=premium,
                    is_deleted=False,
                    is_active=True
                ).order_by('?')

            elif latest:
                wallpapers = Wallpaper.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('-created_at')
                paginated_videos = self.paginate_queryset(wallpapers, request)
                serializer = WallpaperSerializerV2(paginated_videos, many=True)
                return self.get_paginated_response(serializer.data)
            # elif wp_title:
            #     wallpapers = Wallpaper.objects.filter(title__icontains=wp_title, is_deleted=False).order_by('?')
            else:
                wallpapers = Wallpaper.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('?')
            paginated_videos = self.paginate_queryset(wallpapers, request)
            serializer = WallpaperSerializer(paginated_videos, many=True)
            return self.get_paginated_response(serializer.data)

        except Exception as e:
            print(f"{e}")
            return self.get_failed_paginated_response("Something went wrong!", status.HTTP_400_BAD_REQUEST)


class AnimationListV2(APIView, CustomPagination):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, **kwargs):
        try:
            data = request.GET
            # cat = data.get("category_id", None)
            premium = data.get("premium", None)
            latest = data.get("latest", None)
            # wp_title = data.get("wp_title", None)
            # tags = data.get("tags", None)

            if premium and latest:
                return self.get_failed_paginated_response('Multi param filtering not allowed!',
                                                          status.HTTP_400_BAD_REQUEST)

            if premium:
                animations = Animation.objects.filter(
                    is_premium=premium,
                    is_deleted=False,
                    is_active=True
                ).order_by('?')

            elif latest:
                animations = Animation.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('-created_at')
                paginated_videos = self.paginate_queryset(animations, request)
                serializer = AnimationSerializerV2(paginated_videos, many=True)
                return self.get_paginated_response(serializer.data)
            # elif wp_title:
            #     wallpapers = Wallpaper.objects.filter(title__icontains=wp_title, is_deleted=False).order_by('?')
            else:
                animations = Animation.objects.filter(
                    is_deleted=False,
                    is_active=True
                ).order_by('?')
            paginated_videos = self.paginate_queryset(animations, request)
            serializer = AnimationSerializer(paginated_videos, many=True)
            return self.get_paginated_response(serializer.data)

        except Exception as e:
            print(f"{e}")
            return self.get_failed_paginated_response("Something went wrong!", status.HTTP_400_BAD_REQUEST)


class UserStatsList(APIView, CustomPagination):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        data = request.query_params.copy()
        try:
            serializer = UserStatsSerializers(
                UserStats.objects.get(
                    user_id=data.get('user_id')
                )
            )

            return JsonResponse(
                {
                    "status":"success",
                    'message':None,
                    'data':serializer.data
                }, status=status.HTTP_200_OK)
        except UserStats.DoesNotExist:
            try:
                print("Auto Generating User")
                serializer = UserStatsSerializers(data=data)
                if serializer.is_valid():
                    serializer.save()
                    return JsonResponse(
                        {
                            "status": "success",
                            'message': None,
                            'data': serializer.data
                        }, status=status.HTTP_201_CREATED)
                return JsonResponse(
                    {
                        "status": "failed",
                        'message': serializer.errors,
                        'data': None
                    }, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                print(f"Inner Function {e}")
                return JsonResponse(
                    {
                        "status": "failed",
                        'message': "Something went wrong!",
                        'data': None
                    }, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print(f"{e}")
            return JsonResponse(
                {
                    "status":"failed",
                    'message':"Something went wrong!",
                    'data':None
                }, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request):
        data = request.data.copy()
        try:
            if UserStats.objects.filter(user_id=data.get('user_id')).exists():
                return JsonResponse({'status':'failed','message':"user already exists",'data':None}, status=status.HTTP_400_BAD_REQUEST)

            serializer = UserStatsSerializers(
                data=data
            )
            if serializer.is_valid():
                serializer.save()
                return JsonResponse(
                    {
                        "status": "success",
                        'message': None,
                        'data': serializer.data
                    }, status=status.HTTP_201_CREATED)
            return JsonResponse(
                {
                    "status": "failed",
                    'message': serializer.errors,
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print(f"{e}")
            return JsonResponse(
                {
                    "status": "failed",
                    'message': "Something went wrong!",
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request):
        data = request.data.copy()
        try:

            serializer = UserStatsSerializers(
                UserStats.objects.get(
                    user_id=data.get('user_id')
                ),
                data=data, partial=True
            )
            if serializer.is_valid():
                serializer.save()
                return JsonResponse(
                    {
                        "status": "success",
                        'message': None,
                        'data': serializer.data
                    }, status=status.HTTP_201_CREATED)
            return JsonResponse(
                {
                    "status": "failed",
                    'message': serializer.errors,
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            print(f"{e}")
            return JsonResponse(
                {
                    "status": "failed",
                    'message': "Something went wrong!",
                    'data': None
                }, status=status.HTTP_400_BAD_REQUEST)
