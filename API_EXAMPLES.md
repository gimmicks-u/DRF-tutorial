# API 사용 예제 📝

이 문서는 실제 API 요청/응답 예제를 보여줍니다.

## 서버 실행

```bash
python manage.py runserver
```

서버가 실행되면 http://127.0.0.1:8000 에서 접근 가능합니다.

---

## 1. User API

### 1.1 모든 사용자 조회

**요청**

```http
GET /api/users/
```

**응답** (200 OK)

```json
[
  {
    "id": 1,
    "username": "john",
    "email": "john@example.com",
    "created_at": "2024-11-16T12:00:00Z",
    "updated_at": "2024-11-16T12:00:00Z",
    "posts": [1, 2]
  },
  {
    "id": 2,
    "username": "jane",
    "email": "jane@example.com",
    "created_at": "2024-11-16T12:01:00Z",
    "updated_at": "2024-11-16T12:01:00Z",
    "posts": [3]
  }
]
```

### 1.2 특정 사용자 조회

**요청**

```http
GET /api/users/1/
```

**응답** (200 OK)

```json
{
  "id": 1,
  "username": "john",
  "email": "john@example.com",
  "created_at": "2024-11-16T12:00:00Z",
  "updated_at": "2024-11-16T12:00:00Z",
  "posts": [1, 2]
}
```

### 1.3 사용자 생성

**요청**

```http
POST /api/users/
Content-Type: application/json

{
    "username": "alice",
    "email": "alice@example.com"
}
```

**응답** (201 Created)

```json
{
  "id": 3,
  "username": "alice",
  "email": "alice@example.com",
  "created_at": "2024-11-16T12:30:00Z",
  "updated_at": "2024-11-16T12:30:00Z",
  "posts": []
}
```

### 1.4 사용자 수정 (전체)

**요청**

```http
PUT /api/users/3/
Content-Type: application/json

{
    "username": "alice_updated",
    "email": "alice_new@example.com"
}
```

**응답** (200 OK)

```json
{
  "id": 3,
  "username": "alice_updated",
  "email": "alice_new@example.com",
  "created_at": "2024-11-16T12:30:00Z",
  "updated_at": "2024-11-16T12:35:00Z",
  "posts": []
}
```

### 1.5 사용자 수정 (일부)

**요청**

```http
PATCH /api/users/3/
Content-Type: application/json

{
    "email": "alice_final@example.com"
}
```

**응답** (200 OK)

```json
{
  "id": 3,
  "username": "alice_updated",
  "email": "alice_final@example.com",
  "created_at": "2024-11-16T12:30:00Z",
  "updated_at": "2024-11-16T12:40:00Z",
  "posts": []
}
```

### 1.6 사용자 삭제

**요청**

```http
DELETE /api/users/3/
```

**응답** (204 No Content)

```
(응답 본문 없음)
```

### 1.7 특정 사용자의 게시물 조회

**요청**

```http
GET /api/users/1/posts/
```

**응답** (200 OK)

```json
[
  {
    "id": 1,
    "title": "첫 번째 게시물",
    "author_username": "john",
    "created_at": "2024-11-16T12:10:00Z"
  },
  {
    "id": 2,
    "title": "Django REST Framework 소개",
    "author_username": "john",
    "created_at": "2024-11-16T12:15:00Z"
  }
]
```

---

## 2. Post API

### 2.1 모든 게시물 조회 (목록용 - 간단한 정보)

**요청**

```http
GET /api/posts/
```

**응답** (200 OK)

```json
[
  {
    "id": 1,
    "title": "첫 번째 게시물",
    "author_username": "john",
    "created_at": "2024-11-16T12:10:00Z"
  },
  {
    "id": 2,
    "title": "Django REST Framework 소개",
    "author_username": "john",
    "created_at": "2024-11-16T12:15:00Z"
  },
  {
    "id": 3,
    "title": "NestJS vs Django",
    "author_username": "jane",
    "created_at": "2024-11-16T12:20:00Z"
  }
]
```

### 2.2 특정 게시물 조회 (상세 정보)

**요청**

```http
GET /api/posts/1/
```

**응답** (200 OK)

```json
{
  "id": 1,
  "title": "첫 번째 게시물",
  "content": "안녕하세요! 첫 번째 게시물입니다.",
  "author": 1,
  "author_info": {
    "id": 1,
    "username": "john",
    "email": "john@example.com",
    "created_at": "2024-11-16T12:00:00Z",
    "updated_at": "2024-11-16T12:00:00Z",
    "posts": [1, 2]
  },
  "created_at": "2024-11-16T12:10:00Z",
  "updated_at": "2024-11-16T12:10:00Z"
}
```

### 2.3 게시물 생성

**요청**

```http
POST /api/posts/
Content-Type: application/json

{
    "title": "새로운 게시물",
    "content": "이것은 새로운 게시물의 내용입니다.",
    "author": 1
}
```

**응답** (201 Created)

```json
{
  "id": 4,
  "title": "새로운 게시물",
  "content": "이것은 새로운 게시물의 내용입니다.",
  "author": 1,
  "author_info": {
    "id": 1,
    "username": "john",
    "email": "john@example.com",
    "created_at": "2024-11-16T12:00:00Z",
    "updated_at": "2024-11-16T12:00:00Z",
    "posts": [1, 2, 4]
  },
  "created_at": "2024-11-16T13:00:00Z",
  "updated_at": "2024-11-16T13:00:00Z"
}
```

### 2.4 게시물 수정 (전체)

**요청**

```http
PUT /api/posts/4/
Content-Type: application/json

{
    "title": "수정된 제목",
    "content": "수정된 내용입니다.",
    "author": 1
}
```

**응답** (200 OK)

```json
{
  "id": 4,
  "title": "수정된 제목",
  "content": "수정된 내용입니다.",
  "author": 1,
  "author_info": {
    "id": 1,
    "username": "john",
    "email": "john@example.com",
    "created_at": "2024-11-16T12:00:00Z",
    "updated_at": "2024-11-16T12:00:00Z",
    "posts": [1, 2, 4]
  },
  "created_at": "2024-11-16T13:00:00Z",
  "updated_at": "2024-11-16T13:05:00Z"
}
```

### 2.5 게시물 수정 (일부)

**요청**

```http
PATCH /api/posts/4/
Content-Type: application/json

{
    "title": "최종 수정된 제목"
}
```

**응답** (200 OK)

```json
{
  "id": 4,
  "title": "최종 수정된 제목",
  "content": "수정된 내용입니다.",
  "author": 1,
  "author_info": {
    "id": 1,
    "username": "john",
    "email": "john@example.com",
    "created_at": "2024-11-16T12:00:00Z",
    "updated_at": "2024-11-16T12:00:00Z",
    "posts": [1, 2, 4]
  },
  "created_at": "2024-11-16T13:00:00Z",
  "updated_at": "2024-11-16T13:10:00Z"
}
```

### 2.6 게시물 삭제

**요청**

```http
DELETE /api/posts/4/
```

**응답** (204 No Content)

```
(응답 본문 없음)
```

---

## 3. curl 명령어 예제

### User 관련

```bash
# 모든 사용자 조회
curl http://127.0.0.1:8000/api/users/

# 특정 사용자 조회
curl http://127.0.0.1:8000/api/users/1/

# 사용자 생성
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "email": "alice@example.com"}'

# 사용자 수정 (전체)
curl -X PUT http://127.0.0.1:8000/api/users/3/ \
  -H "Content-Type: application/json" \
  -d '{"username": "alice_updated", "email": "alice_new@example.com"}'

# 사용자 수정 (일부)
curl -X PATCH http://127.0.0.1:8000/api/users/3/ \
  -H "Content-Type: application/json" \
  -d '{"email": "alice_final@example.com"}'

# 사용자 삭제
curl -X DELETE http://127.0.0.1:8000/api/users/3/

# 특정 사용자의 게시물 조회
curl http://127.0.0.1:8000/api/users/1/posts/
```

### Post 관련

```bash
# 모든 게시물 조회
curl http://127.0.0.1:8000/api/posts/

# 특정 게시물 조회
curl http://127.0.0.1:8000/api/posts/1/

# 게시물 생성
curl -X POST http://127.0.0.1:8000/api/posts/ \
  -H "Content-Type: application/json" \
  -d '{"title": "새 게시물", "content": "내용입니다", "author": 1}'

# 게시물 수정 (전체)
curl -X PUT http://127.0.0.1:8000/api/posts/4/ \
  -H "Content-Type: application/json" \
  -d '{"title": "수정된 제목", "content": "수정된 내용", "author": 1}'

# 게시물 수정 (일부)
curl -X PATCH http://127.0.0.1:8000/api/posts/4/ \
  -H "Content-Type: application/json" \
  -d '{"title": "최종 제목"}'

# 게시물 삭제
curl -X DELETE http://127.0.0.1:8000/api/posts/4/
```

---

## 4. 에러 응답 예제

### 4.1 유효성 검사 실패 (400 Bad Request)

**요청**

```http
POST /api/users/
Content-Type: application/json

{
    "username": "john"
    // email 누락
}
```

**응답** (400 Bad Request)

```json
{
  "email": ["This field is required."]
}
```

### 4.2 리소스를 찾을 수 없음 (404 Not Found)

**요청**

```http
GET /api/users/999/
```

**응답** (404 Not Found)

```json
{
  "detail": "Not found."
}
```

### 4.3 중복된 값 (400 Bad Request)

**요청**

```http
POST /api/users/
Content-Type: application/json

{
    "username": "john",
    "email": "john@example.com"
}
// john은 이미 존재
```

**응답** (400 Bad Request)

```json
{
  "username": ["user with this username already exists."],
  "email": ["user with this email already exists."]
}
```

---

## 5. Browsable API 사용법

DRF는 브라우저에서 직접 API를 테스트할 수 있는 UI를 제공합니다!

1. 브라우저에서 http://127.0.0.1:8000/api/users/ 접속
2. HTML 폼이 보이면 데이터를 입력하고 POST 버튼 클릭
3. GET, POST, PUT, DELETE를 모두 브라우저에서 테스트 가능
4. JSON 형식과 폼 형식 둘 다 지원

### 장점

- Postman 없이도 API 테스트 가능
- 실시간으로 응답 확인
- 인증이 필요한 API도 쉽게 테스트
- API 문서 역할도 함께 수행

---

## 6. Django Shell에서 데이터 조작

```bash
python manage.py shell
```

```python
# 모델 임포트
from board.models import User, Post

# 모든 사용자 조회
users = User.objects.all()
print(users)

# 특정 사용자 조회
user = User.objects.get(username='john')
print(user.email)

# 사용자 생성
new_user = User.objects.create(
    username='bob',
    email='bob@example.com'
)

# 사용자의 모든 게시물 조회
posts = user.posts.all()
for post in posts:
    print(f"{post.title} - {post.author.username}")

# 게시물 생성
Post.objects.create(
    title="Shell에서 생성한 게시물",
    content="Django ORM은 정말 편리합니다!",
    author=user
)

# 필터링
johns_posts = Post.objects.filter(author__username='john')
print(johns_posts)

# 정렬
recent_posts = Post.objects.order_by('-created_at')[:5]

# 카운트
post_count = Post.objects.count()
print(f"총 게시물: {post_count}개")
```

---

## 7. FAQ

### Q1: DRF의 ViewSet과 일반 View의 차이는?

**ViewSet**:

- CRUD 자동 생성
- Router와 함께 사용
- 코드가 간결함

**APIView/GenericView**:

- 더 세밀한 제어 가능
- 각 메서드를 직접 구현
- 표준 HTTP 메서드 사용

### Q2: Serializer의 역할은?

1. **데이터 변환**: Model ↔ JSON
2. **유효성 검사**: 입력 데이터 검증
3. **관계 표현**: Nested Serialization
4. **필드 제어**: read_only, write_only 등

### Q3: Django ORM의 주요 메서드는?

- `.all()` - 전체 조회
- `.get()` - 단일 조회 (정확히 1개)
- `.filter()` - 조건 필터링 (여러 개 가능)
- `.create()` - 생성
- `.update()` - 업데이트
- `.delete()` - 삭제
- `.count()` - 개수
- `.order_by()` - 정렬
- `.select_related()` - JOIN 최적화
- `.prefetch_related()` - N+1 문제 해결

### Q4: NestJS와 가장 큰 차이점은?

1. **타입 시스템**: NestJS는 TypeScript, DRF는 Python (동적 타입)
2. **CRUD 생성**: DRF가 더 자동화됨 (ViewSet)
3. **ORM**: Django ORM 내장 vs TypeORM 별도
4. **아키텍처**: NestJS는 모듈/DI 강조, DRF는 앱 단위
5. **관리자 페이지**: Django는 기본 제공

---

## 마치며

이 예제들을 직접 실행해보면서 DRF의 흐름을 익혀보세요!

**추천 학습 순서**:

1. 브라우저로 Browsable API 체험
2. curl로 각 엔드포인트 테스트
3. Django Shell로 ORM 연습
4. 코드 읽으면서 흐름 이해
