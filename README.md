# Django REST Framework (DRF) 튜토리얼 🚀

NestJS 개발자를 위한 Django REST Framework 가이드

## 📚 목차

1. [프로젝트 개요](#프로젝트-개요)
2. [DRF vs NestJS 비교](#drf-vs-nestjs-비교)
3. [프로젝트 구조](#프로젝트-구조)
4. [핵심 개념](#핵심-개념)
5. [API 엔드포인트](#api-엔드포인트)
6. [실행 방법](#실행-방법)
7. [API 테스트](#api-테스트)

---

## 프로젝트 개요

간단한 게시판 API (User + Post)를 통해 DRF의 기본 흐름을 이해하는 프로젝트입니다.

### 기술 스택

- Python 3.x
- Django 5.2.8
- Django REST Framework 3.16.1
- SQLite (개발용 DB)

---

## DRF vs NestJS 비교

NestJS에 익숙하시다면 이렇게 이해하시면 됩니다:

| NestJS              | Django REST Framework | 역할                       |
| ------------------- | --------------------- | -------------------------- |
| `Entity`            | `Model`               | 데이터베이스 스키마 정의   |
| `DTO`               | `Serializer`          | 데이터 변환 및 유효성 검사 |
| `Controller`        | `ViewSet`             | HTTP 요청 처리             |
| `Service`           | `Model.objects` (ORM) | 비즈니스 로직 및 DB 접근   |
| `Module`            | `App`                 | 기능별 그룹화              |
| `@Get()`, `@Post()` | `ViewSet` 메서드      | 자동 CRUD 생성             |
| Routing             | `Router` + `urls.py`  | URL 매핑                   |

### 주요 차이점

#### 1. **코드 스타일**

- **NestJS**: 데코레이터 기반 (TypeScript)
- **DRF**: 클래스 기반 (Python)

#### 2. **CRUD 생성**

- **NestJS**: 각 엔드포인트를 명시적으로 정의

```typescript
@Controller('users')
export class UsersController {
  @Get()
  findAll() { ... }

  @Get(':id')
  findOne(@Param('id') id: string) { ... }

  @Post()
  create(@Body() dto: CreateUserDto) { ... }
}
```

- **DRF**: ViewSet이 CRUD를 자동 생성

```python
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # list, retrieve, create, update, destroy 자동 생성!
```

#### 3. **의존성 주입**

- **NestJS**: 생성자 주입 방식

```typescript
constructor(private userService: UserService) {}
```

- **DRF**: 클래스 속성으로 직접 정의

```python
queryset = User.objects.all()
serializer_class = UserSerializer
```

#### 4. **ORM**

- **NestJS**: TypeORM, Prisma 등 별도 설치
- **DRF**: Django ORM이 내장되어 있음

---

## 프로젝트 구조

```
tutorial_sonnet/
│
├── config/                 # 프로젝트 설정 (NestJS의 app.module.ts와 유사)
│   ├── settings.py        # 전역 설정
│   ├── urls.py            # 루트 URL 설정
│   └── wsgi.py            # 서버 진입점
│
├── board/                  # 게시판 앱 (NestJS의 Module과 유사)
│   ├── models.py          # 데이터 모델 (Entity)
│   ├── serializers.py     # 시리얼라이저 (DTO)
│   ├── views.py           # 뷰셋 (Controller)
│   ├── urls.py            # URL 라우팅
│   └── migrations/        # DB 마이그레이션 파일
│
├── manage.py              # Django CLI 도구 (NestJS의 nest cli와 유사)
├── requirements.txt       # 의존성 목록 (package.json과 유사)
└── db.sqlite3            # SQLite 데이터베이스 파일
```

---

## 핵심 개념

### 1. Models (모델) 📦

**역할**: 데이터베이스 테이블 정의 (NestJS의 Entity)

```python
# board/models.py
class User(models.Model):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'users'
        ordering = ['-created_at']
```

**NestJS 비교**:

```typescript
@Entity('users')
export class User {
  @PrimaryGeneratedColumn()
  id: number;

  @Column({ unique: true })
  username: string;

  @Column({ unique: true })
  email: string;

  @CreateDateColumn()
  created_at: Date;
}
```

**특징**:

- Django ORM이 자동으로 `id` (Primary Key)를 생성
- `ForeignKey`, `ManyToMany` 등으로 관계 설정
- `auto_now_add`, `auto_now`로 타임스탬프 자동 관리

---

### 2. Serializers (시리얼라이저) 🔄

**역할**:

- 모델 ↔ JSON 변환
- 데이터 유효성 검사
- (NestJS의 DTO + class-validator)

```python
# board/serializers.py
class UserSerializer(serializers.ModelSerializer):
    posts = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'created_at', 'posts']
        read_only_fields = ['id', 'created_at']
```

**NestJS 비교**:

```typescript
export class CreateUserDto {
  @IsString()
  @IsNotEmpty()
  username: string;

  @IsEmail()
  email: string;
}

export class UserResponseDto {
  id: number;
  username: string;
  email: string;
  created_at: Date;
  posts: number[];
}
```

**특징**:

- `ModelSerializer`: 모델 기반 자동 필드 생성
- `read_only`, `write_only`로 읽기/쓰기 권한 제어
- Nested Serialization으로 관계 데이터 표현

---

### 3. ViewSets (뷰셋) 🎮

**역할**: HTTP 요청 처리 및 응답 생성 (NestJS의 Controller)

```python
# board/views.py
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    @action(detail=True, methods=['get'])
    def posts(self, request, pk=None):
        user = self.get_object()
        posts = user.posts.all()
        serializer = PostListSerializer(posts, many=True)
        return Response(serializer.data)
```

**NestJS 비교**:

```typescript
@Controller('users')
export class UsersController {
  @Get()
  async findAll() {
    return this.userService.findAll();
  }

  @Get(':id')
  async findOne(@Param('id') id: string) {
    return this.userService.findOne(+id);
  }

  @Post()
  async create(@Body() dto: CreateUserDto) {
    return this.userService.create(dto);
  }

  @Get(':id/posts')
  async getUserPosts(@Param('id') id: string) {
    return this.postService.findByUserId(+id);
  }
}
```

**ModelViewSet이 자동 생성하는 메서드**:

- `list()` → GET `/users/` (전체 조회)
- `retrieve()` → GET `/users/{id}/` (단일 조회)
- `create()` → POST `/users/` (생성)
- `update()` → PUT `/users/{id}/` (전체 수정)
- `partial_update()` → PATCH `/users/{id}/` (일부 수정)
- `destroy()` → DELETE `/users/{id}/` (삭제)

**특징**:

- ViewSet 하나로 CRUD 완성
- `@action` 데코레이터로 커스텀 엔드포인트 추가
- 필요시 메서드 오버라이드 가능

---

### 4. URL Routing (URL 라우팅) 🛣️

**역할**: URL과 ViewSet 연결 (NestJS의 라우팅)

```python
# board/urls.py
router = DefaultRouter()
router.register('users', UserViewSet, basename='user')
router.register('posts', PostViewSet, basename='post')

urlpatterns = [
    path('', include(router.urls)),
]
```

```python
# config/urls.py
urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("board.urls")),
]
```

**NestJS 비교**:

```typescript
// main.ts
app.setGlobalPrefix('api');

// app.module.ts
@Module({
  imports: [UsersModule, PostsModule],
})
export class AppModule {}
```

**특징**:

- `DefaultRouter`가 RESTful URL을 자동 생성
- `include()`로 앱의 URL을 연결
- prefix로 API 버전 관리 가능

---

### 5. Django ORM 🗄️

**역할**: 데이터베이스 쿼리 (NestJS의 Repository)

```python
# 전체 조회
users = User.objects.all()

# 필터링
user = User.objects.get(id=1)
users = User.objects.filter(username__contains='john')

# 생성
user = User.objects.create(username='john', email='john@example.com')

# 수정
user.email = 'newemail@example.com'
user.save()

# 삭제
user.delete()

# 관계 데이터 접근
user.posts.all()  # related_name 사용
```

**NestJS 비교 (TypeORM)**:

```typescript
// 전체 조회
const users = await this.userRepository.find();

// 필터링
const user = await this.userRepository.findOne({ where: { id: 1 } });
const users = await this.userRepository.find({
  where: { username: Like('%john%') },
});

// 생성
const user = this.userRepository.create({
  username: 'john',
  email: 'john@example.com',
});
await this.userRepository.save(user);

// 수정
user.email = 'newemail@example.com';
await this.userRepository.save(user);

// 삭제
await this.userRepository.remove(user);

// 관계 데이터 접근
const user = await this.userRepository.findOne({
  where: { id: 1 },
  relations: ['posts'],
});
```

**주요 메서드**:

- `.all()` - 전체 조회
- `.get()` - 단일 조회 (없으면 에러)
- `.filter()` - 조건부 조회
- `.create()` - 생성
- `.save()` - 저장
- `.delete()` - 삭제

---

## API 엔드포인트

### User 엔드포인트

| Method | URL                      | 설명                 | Request Body                                          |
| ------ | ------------------------ | -------------------- | ----------------------------------------------------- |
| GET    | `/api/users/`            | 모든 사용자 조회     | -                                                     |
| GET    | `/api/users/{id}/`       | 특정 사용자 조회     | -                                                     |
| POST   | `/api/users/`            | 사용자 생성          | `{ "username": "john", "email": "john@example.com" }` |
| PUT    | `/api/users/{id}/`       | 사용자 수정 (전체)   | `{ "username": "john", "email": "john@example.com" }` |
| PATCH  | `/api/users/{id}/`       | 사용자 수정 (일부)   | `{ "email": "newemail@example.com" }`                 |
| DELETE | `/api/users/{id}/`       | 사용자 삭제          | -                                                     |
| GET    | `/api/users/{id}/posts/` | 특정 사용자의 게시물 | -                                                     |

### Post 엔드포인트

| Method | URL                | 설명               | Request Body                                          |
| ------ | ------------------ | ------------------ | ----------------------------------------------------- |
| GET    | `/api/posts/`      | 모든 게시물 조회   | -                                                     |
| GET    | `/api/posts/{id}/` | 특정 게시물 조회   | -                                                     |
| POST   | `/api/posts/`      | 게시물 생성        | `{ "title": "제목", "content": "내용", "author": 1 }` |
| PUT    | `/api/posts/{id}/` | 게시물 수정 (전체) | `{ "title": "제목", "content": "내용", "author": 1 }` |
| PATCH  | `/api/posts/{id}/` | 게시물 수정 (일부) | `{ "title": "새 제목" }`                              |
| DELETE | `/api/posts/{id}/` | 게시물 삭제        | -                                                     |

---

## 실행 방법

### 1. 가상환경 생성 및 활성화

```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 데이터베이스 마이그레이션

```bash
# 마이그레이션 파일 생성
python manage.py makemigrations

# 데이터베이스에 적용
python manage.py migrate
```

### 4. 테스트 데이터 생성

```bash
python create_test_data.py
```

### 5. 개발 서버 실행

```bash
python manage.py runserver
```

서버가 http://127.0.0.1:8000 에서 실행됩니다.

---

## API 테스트

### 1. 브라우저로 테스트

DRF는 기본적으로 **Browsable API**를 제공합니다!

브라우저에서 다음 URL을 방문하세요:

- http://127.0.0.1:8000/api/users/
- http://127.0.0.1:8000/api/posts/

브라우저에서 바로 API를 테스트할 수 있습니다. (NestJS Swagger와 유사)

### 2. curl로 테스트

#### 사용자 목록 조회

```bash
curl http://127.0.0.1:8000/api/users/
```

#### 특정 사용자 조회

```bash
curl http://127.0.0.1:8000/api/users/1/
```

#### 사용자 생성

```bash
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "email": "alice@example.com"}'
```

#### 게시물 목록 조회

```bash
curl http://127.0.0.1:8000/api/posts/
```

#### 게시물 생성

```bash
curl -X POST http://127.0.0.1:8000/api/posts/ \
  -H "Content-Type: application/json" \
  -d '{"title": "새 게시물", "content": "게시물 내용입니다", "author": 1}'
```

#### 특정 사용자의 게시물 조회

```bash
curl http://127.0.0.1:8000/api/users/1/posts/
```

### 3. httpie로 테스트 (추천)

httpie를 설치하면 더 읽기 쉬운 출력을 볼 수 있습니다:

```bash
pip install httpie

# 사용자 목록
http GET http://127.0.0.1:8000/api/users/

# 사용자 생성
http POST http://127.0.0.1:8000/api/users/ username=bob email=bob@example.com

# 게시물 생성
http POST http://127.0.0.1:8000/api/posts/ title="제목" content="내용" author=1
```

---

## DRF 개발 흐름 정리 🔄

NestJS 개발자를 위한 DRF 개발 단계:

### 1️⃣ 모델 정의 (Entity 정의)

```python
# board/models.py
class User(models.Model):
    username = models.CharField(max_length=100)
    # ...
```

### 2️⃣ 마이그레이션 (DB 스키마 동기화)

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3️⃣ 시리얼라이저 생성 (DTO 정의)

```python
# board/serializers.py
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'
```

### 4️⃣ 뷰셋 생성 (Controller 정의)

```python
# board/views.py
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
```

### 5️⃣ URL 라우팅 (Router 설정)

```python
# board/urls.py
router = DefaultRouter()
router.register('users', UserViewSet)
```

### 6️⃣ 앱 등록 및 URL 연결

```python
# config/settings.py
INSTALLED_APPS = ['board']

# config/urls.py
path('api/', include('board.urls'))
```

---

## 핵심 정리 💡

### DRF의 강점

1. **빠른 개발**: ViewSet + Router로 CRUD 자동 생성
2. **Browsable API**: 별도 도구 없이 브라우저에서 API 테스트
3. **강력한 ORM**: Django ORM으로 복잡한 쿼리도 간단하게
4. **인증/권한**: 내장된 인증 시스템 (JWT, Session 등)
5. **방대한 생태계**: 수많은 서드파티 패키지

### NestJS 대비 특징

- **더 적은 보일러플레이트**: ViewSet 하나로 CRUD 완성
- **Python의 간결함**: 타입 안정성은 떨어지지만 빠른 프로토타이핑
- **ORM 내장**: 별도 ORM 설치 불필요
- **관리자 페이지**: `/admin`에서 GUI로 데이터 관리 가능

---

## 다음 단계 📖

1. **인증/인가**

   - Token 인증 (DRF Token, JWT)
   - Permission Classes
   - Custom Permissions

2. **필터링/정렬/페이지네이션**

   - django-filter
   - SearchFilter, OrderingFilter
   - PageNumberPagination

3. **관계 설정**

   - ForeignKey (1:N)
   - ManyToManyField (N:M)
   - Nested Serializers

4. **성능 최적화**

   - select_related() - JOIN 최적화
   - prefetch_related() - N+1 문제 해결
   - 쿼리셋 캐싱

5. **테스트**
   - APITestCase
   - Factory Pattern
   - Mocking

---

## 유용한 명령어 모음 📝

```bash
# 프로젝트 생성
django-admin startproject 프로젝트명

# 앱 생성
python manage.py startapp 앱명

# 마이그레이션
python manage.py makemigrations
python manage.py migrate

# 슈퍼유저 생성 (관리자 페이지 접근)
python manage.py createsuperuser

# 서버 실행
python manage.py runserver

# Django Shell (데이터 조작)
python manage.py shell

# 의존성 저장
pip freeze > requirements.txt
```
