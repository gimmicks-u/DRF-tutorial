# 🚀 빠른 시작 가이드

DRF 프로젝트를 5분 안에 실행해보세요!

## 📋 사전 요구사항

- Python 3.8 이상
- pip (Python 패키지 관리자)

## ⚡️ 빠른 실행 (4단계)

### 1️⃣ 가상환경 활성화

```bash
cd /Users/ikssss/Projects/django/tutorial_sonnet
source venv/bin/activate
```

### 2️⃣ 테스트 데이터 생성 (이미 완료되어 있음)

```bash
python create_test_data.py
```

### 3️⃣ 서버 실행

```bash
python manage.py runserver
```

### 4️⃣ 브라우저로 확인

브라우저에서 다음 URL을 열어보세요:

- **사용자 목록**: http://127.0.0.1:8000/api/users/
- **게시물 목록**: http://127.0.0.1:8000/api/posts/

🎉 **성공!** DRF의 Browsable API가 보입니다!

---

## 🧪 빠른 테스트

### 터미널에서 테스트

새 터미널을 열고:

```bash
# 사용자 목록 조회
curl http://127.0.0.1:8000/api/users/

# 게시물 생성
curl -X POST http://127.0.0.1:8000/api/posts/ \
  -H "Content-Type: application/json" \
  -d '{"title": "테스트 게시물", "content": "내용입니다", "author": 1}'
```

---

## 📚 다음 단계

1. **코드 이해하기**

   - `board/models.py` - 데이터 모델 확인
   - `board/serializers.py` - Serializer 확인
   - `board/views.py` - ViewSet 확인
   - `board/urls.py` - URL 라우팅 확인

2. **문서 읽기**

   - `README.md` - DRF 전체 가이드
   - `API_EXAMPLES.md` - API 사용 예제

3. **직접 수정해보기**
   - 새로운 필드 추가
   - 커스텀 엔드포인트 추가
   - 필터링 기능 추가

---

## 🛠️ 유용한 명령어

```bash
# 서버 실행
python manage.py runserver

# Django Shell (데이터 조작)
python manage.py shell

# 테스트 데이터 재생성
python create_test_data.py

# 마이그레이션 (모델 수정 후)
python manage.py makemigrations
python manage.py migrate
```

---

## ❓ 문제 해결

### 포트가 이미 사용 중인 경우

```bash
python manage.py runserver 8080
```

### 가상환경이 활성화되지 않은 경우

```bash
source venv/bin/activate
```

### 데이터베이스 초기화

```bash
rm db.sqlite3
python manage.py migrate
python create_test_data.py
```

---

## 💡 NestJS 개발자를 위한 팁

| 하고 싶은 것      | NestJS              | DRF                   |
| ----------------- | ------------------- | --------------------- |
| 엔티티 정의       | `@Entity()`         | `models.Model`        |
| DTO 정의          | `class CreateDto`   | `ModelSerializer`     |
| 컨트롤러 만들기   | `@Controller()`     | `ViewSet`             |
| GET 엔드포인트    | `@Get()`            | ViewSet 자동 생성     |
| POST 엔드포인트   | `@Post()`           | ViewSet 자동 생성     |
| 커스텀 엔드포인트 | `@Get('custom')`    | `@action`             |
| DB 쿼리           | `repository.find()` | `Model.objects.all()` |

---

## 📖 더 알아보기

- **README.md**: DRF 전체 개념 설명 (NestJS 비교 포함)
- **API_EXAMPLES.md**: 실제 API 요청/응답 예제
- **코드 주석**: 각 파일에 자세한 설명 포함
