"""
DRF 게시판 모델
NestJS의 Entity와 유사한 역할을 합니다.
"""
from django.db import models


# User 모델 (NestJS의 Entity와 유사)
class User(models.Model):
    """
    사용자 모델
    - Django ORM이 자동으로 id(primary key)를 생성합니다
    """
    # 사용자명 (필수, 유니크)
    username = models.CharField(max_length=100, unique=True)
    
    # 이메일 (필수, 유니크)
    email = models.EmailField(unique=True)
    
    # 생성일시 (자동으로 현재 시간 저장)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # 수정일시 (자동으로 수정 시간 저장)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        # 테이블명 지정 (기본값: board_user)
        db_table = 'users'
        # 정렬 기준 (최신순)
        ordering = ['-created_at']
    
    def __str__(self):
        """객체를 문자열로 표현 (관리자 페이지에서 유용)"""
        return self.username


# Post 모델
class Post(models.Model):
    """
    게시물 모델
    - ForeignKey를 통해 User와 관계를 맺습니다 (NestJS의 @ManyToOne과 유사)
    """
    # 제목 (필수)
    title = models.CharField(max_length=200)
    
    # 내용 (필수)
    content = models.TextField()
    
    # 작성자 (User와 연결, on_delete=CASCADE: 유저 삭제 시 게시물도 삭제)
    # related_name='posts': User 객체에서 user.posts.all()로 접근 가능
    author = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='posts'
    )
    
    # 생성일시
    created_at = models.DateTimeField(auto_now_add=True)
    
    # 수정일시
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'posts'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
