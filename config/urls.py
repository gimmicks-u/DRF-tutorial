"""
URL configuration for config project.

NestJS의 main.ts에서 app.setGlobalPrefix('api')와 유사한 역할입니다.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django 관리자 페이지
    path("admin/", admin.site.urls),
    
    # API 엔드포인트 (board 앱의 URL을 포함)
    # /api/ prefix를 추가하여 모든 API는 /api/로 시작
    path("api/", include("board.urls")),
]
