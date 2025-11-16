"""
테스트 데이터 생성 스크립트

실행 방법:
python manage.py shell < create_test_data.py
"""
import os
import django

# Django 설정 로드
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from board.models import User, Post

# 기존 데이터 삭제
print("기존 데이터 삭제 중...")
Post.objects.all().delete()
User.objects.all().delete()

# 사용자 생성
print("사용자 생성 중...")
user1 = User.objects.create(
    username="john",
    email="john@example.com"
)
print(f"✓ 사용자 생성: {user1.username}")

user2 = User.objects.create(
    username="jane",
    email="jane@example.com"
)
print(f"✓ 사용자 생성: {user2.username}")

# 게시물 생성
print("\n게시물 생성 중...")
post1 = Post.objects.create(
    title="첫 번째 게시물",
    content="안녕하세요! 첫 번째 게시물입니다.",
    author=user1
)
print(f"✓ 게시물 생성: {post1.title} (작성자: {post1.author.username})")

post2 = Post.objects.create(
    title="Django REST Framework 소개",
    content="DRF는 정말 강력한 프레임워크입니다!",
    author=user1
)
print(f"✓ 게시물 생성: {post2.title} (작성자: {post2.author.username})")

post3 = Post.objects.create(
    title="NestJS vs Django",
    content="두 프레임워크 모두 장단점이 있습니다.",
    author=user2
)
print(f"✓ 게시물 생성: {post3.title} (작성자: {post3.author.username})")

print("\n✅ 테스트 데이터 생성 완료!")
print(f"총 사용자: {User.objects.count()}명")
print(f"총 게시물: {Post.objects.count()}개")

