"""
DRF Views
NestJS의 Controller와 유사한 역할을 합니다.
- HTTP 요청 처리
- 비즈니스 로직 실행
- 응답 반환
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import User, Post
from .serializers import UserSerializer, PostListSerializer, PostDetailSerializer


# User ViewSet
class UserViewSet(viewsets.ModelViewSet):
    """
    User 관련 API 엔드포인트
    
    ViewSet은 CRUD 작업을 자동으로 제공합니다:
    - list(): GET /users/ (모든 사용자 조회)
    - retrieve(): GET /users/{id}/ (특정 사용자 조회)
    - create(): POST /users/ (사용자 생성)
    - update(): PUT /users/{id}/ (사용자 전체 수정)
    - partial_update(): PATCH /users/{id}/ (사용자 일부 수정)
    - destroy(): DELETE /users/{id}/ (사용자 삭제)
    
    NestJS에서 @Controller(), @Get(), @Post() 등을 사용하는 것과 유사하지만,
    DRF는 ViewSet을 통해 CRUD를 자동으로 생성합니다.
    """
    
    # 데이터베이스 쿼리셋 정의 (NestJS의 Service에서 repository를 사용하는 것과 유사)
    queryset = User.objects.all()
    
    # 사용할 Serializer 지정
    serializer_class = UserSerializer
    
    # 커스텀 액션: 특정 사용자의 게시물 조회
    # detail=True: /users/{id}/posts/ 형태의 URL
    # methods=['get']: GET 요청만 허용
    @action(detail=True, methods=['get'])
    def posts(self, request, pk=None):
        """
        특정 사용자가 작성한 모든 게시물 조회
        GET /users/{id}/posts/
        
        NestJS의 @Get(':id/posts')와 유사합니다.
        """
        user = self.get_object()  # 현재 사용자 객체 가져오기
        posts = user.posts.all()  # related_name='posts'로 정의한 역참조
        serializer = PostListSerializer(posts, many=True)
        return Response(serializer.data)


# Post ViewSet
class PostViewSet(viewsets.ModelViewSet):
    """
    Post 관련 API 엔드포인트
    
    자동 생성되는 엔드포인트:
    - list(): GET /posts/ (모든 게시물 조회)
    - retrieve(): GET /posts/{id}/ (특정 게시물 조회)
    - create(): POST /posts/ (게시물 생성)
    - update(): PUT /posts/{id}/ (게시물 전체 수정)
    - partial_update(): PATCH /posts/{id}/ (게시물 일부 수정)
    - destroy(): DELETE /posts/{id}/ (게시물 삭제)
    """
    
    queryset = Post.objects.all()
    
    # 액션에 따라 다른 Serializer 사용
    def get_serializer_class(self):
        """
        액션(메서드)에 따라 적절한 Serializer를 선택합니다.
        
        NestJS에서 조건에 따라 다른 DTO를 사용하는 것과 유사합니다.
        """
        if self.action == 'list':
            # 목록 조회 시: 간단한 정보만
            return PostListSerializer
        # 상세 조회, 생성, 수정 시: 전체 정보
        return PostDetailSerializer
    
    def create(self, request, *args, **kwargs):
        """
        게시물 생성
        POST /posts/
        
        Request Body:
        {
            "title": "제목",
            "content": "내용",
            "author": 1
        }
        
        NestJS의 @Post()와 유사합니다.
        """
        serializer = self.get_serializer(data=request.data)
        
        # 유효성 검사 (raise_exception=True: 실패 시 400 에러 반환)
        serializer.is_valid(raise_exception=True)
        
        # 데이터베이스에 저장
        serializer.save()
        
        # 201 Created 응답
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        """
        게시물 수정
        PUT /posts/{id}/
        
        NestJS의 @Put(':id')와 유사합니다.
        """
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)
    
    def destroy(self, request, *args, **kwargs):
        """
        게시물 삭제
        DELETE /posts/{id}/
        
        NestJS의 @Delete(':id')와 유사합니다.
        """
        instance = self.get_object()
        instance.delete()
        
        # 204 No Content 응답
        return Response(status=status.HTTP_204_NO_CONTENT)
