"""
DRF Serializer
NestJS의 DTO(Data Transfer Object)와 유사한 역할을 합니다.
- 데이터 변환 (Model ↔ JSON)
- 유효성 검사
"""
from rest_framework import serializers
from .models import User, Post


# User Serializer
class UserSerializer(serializers.ModelSerializer):
    """
    User 모델을 JSON으로 변환하는 Serializer
    
    ModelSerializer는 모델을 기반으로 자동으로 필드를 생성합니다.
    (NestJS의 class-validator + class-transformer와 유사)
    """
    
    # 읽기 전용 필드 (역참조: User의 모든 게시물)
    # many=True: 여러 개의 Post 객체를 직렬화
    posts = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    
    class Meta:
        # 연결할 모델
        model = User
        
        # 직렬화할 필드 목록
        # '__all__'을 사용하면 모든 필드를 포함
        fields = ['id', 'username', 'email', 'created_at', 'updated_at', 'posts']
        
        # 읽기 전용 필드 (클라이언트에서 수정 불가)
        read_only_fields = ['id', 'created_at', 'updated_at']


# Post 목록용 Serializer (간단한 정보만)
class PostListSerializer(serializers.ModelSerializer):
    """
    게시물 목록 조회용 Serializer (경량화)
    """
    # author 필드를 정수(User의 id) 대신 문자열(username)으로 표시
    author_username = serializers.CharField(source='author.username', read_only=True)
    
    class Meta:
        model = Post
        fields = ['id', 'title', 'author_username', 'created_at']
        read_only_fields = ['id', 'created_at']


# Post 상세/생성/수정용 Serializer
class PostDetailSerializer(serializers.ModelSerializer):
    """
    게시물 상세 조회 및 생성/수정용 Serializer
    """
    # 읽기 전용으로 author 정보를 포함 (nested serialization)
    author_info = UserSerializer(source='author', read_only=True)
    
    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author', 'author_info', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'author_info']
        
        # author 필드는 생성 시에만 필요 (수정 시에는 변경 불가)
        extra_kwargs = {
            'author': {'write_only': True}
        }

