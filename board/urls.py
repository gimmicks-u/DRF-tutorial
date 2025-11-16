"""
Board 앱의 URL 설정
NestJS의 라우팅과 유사한 역할을 합니다.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, PostViewSet


# DRF Router: ViewSet을 자동으로 URL과 연결
# NestJS에서 @Controller('users')처럼 prefix를 설정하는 것과 유사합니다.
router = DefaultRouter()

# ViewSet 등록
# router.register('접두사', ViewSet클래스, basename='url_name')
router.register('users', UserViewSet, basename='user')
router.register('posts', PostViewSet, basename='post')

# 생성되는 URL 예시:
# GET    /api/users/           -> 모든 사용자 조회
# POST   /api/users/           -> 사용자 생성
# GET    /api/users/{id}/      -> 특정 사용자 조회
# PUT    /api/users/{id}/      -> 사용자 수정
# PATCH  /api/users/{id}/      -> 사용자 일부 수정
# DELETE /api/users/{id}/      -> 사용자 삭제
# GET    /api/users/{id}/posts/ -> 특정 사용자의 게시물 조회 (커스텀 액션)
#
# GET    /api/posts/           -> 모든 게시물 조회
# POST   /api/posts/           -> 게시물 생성
# GET    /api/posts/{id}/      -> 특정 게시물 조회
# PUT    /api/posts/{id}/      -> 게시물 수정
# PATCH  /api/posts/{id}/      -> 게시물 일부 수정
# DELETE /api/posts/{id}/      -> 게시물 삭제

urlpatterns = [
    # router의 URL을 포함
    path('', include(router.urls)),
]

