# Agentic Lean Prototyping Spec (ALPS)

## Section 1. Overview

### 1.1 Purpose

Google Stitch 서비스의 핵심 기능을 분석하고, Nuxt 4 + TailwindCSS 프론트엔드와 AWS Bedrock 백엔드를 활용하여 "스토리보드형 AI 콘텐츠 생성 UI" PoC를 구현하기 위한 명세서입니다.

### 1.2 Document Name

AI Storyboard Content Generator - ALPS 명세서

### 1.3 Target Users

- 디자이너: UI 프로토타입을 빠르게 생성하고자 하는 사용자
- 개발자: 코드 기반 UI 시안을 신속히 확보하고자 하는 사용자
- 기획자/마케터: 프레젠테이션 콘텐츠를 효율적으로 제작하고자 하는 사용자

### 1.4 Core Problem

- 디자인 아이디어를 실제 UI로 구현하는 데 많은 시간과 전문 지식 필요
- 텍스트 콘텐츠 요약, 어조 변경 등 반복적인 작업에 시간 소모
- 프로토타입용 이미지 에셋 확보의 어려움

### 1.5 Solution Strategy

- 자연어 프롬프트 기반 AI 콘텐츠 생성으로 진입 장벽 제거
- 스토리보드 형태의 직관적 UI로 콘텐츠 관리 용이성 제공
- AWS Bedrock의 다양한 AI 모델 통합으로 텍스트/이미지/코드 생성 원스톱 제공

### 1.6 Key Differentiators

- Google Stitch 대비 AWS 생태계 기반으로 기업 환경 친화적
- 텍스트 요약, 어조 변경, 이미지 생성, UI 코드 생성을 단일 플랫폼에서 제공
- 오픈소스 기반(Nuxt, TailwindCSS)으로 커스터마이징 용이

---

## Section 2. MVP Goals and Key Metrics

### 2.1 Purpose

자연어 프롬프트를 통해 텍스트 요약, 이미지 생성, 어조 변경, UI 디자인 생성 등 다양한 AI 콘텐츠를 스토리보드 형태로 생성하고 관리할 수 있는 도구를 제공하여, 디자이너와 개발자의 콘텐츠 제작 시간을 단축시킬 수 있는지 검증합니다.

### 2.2 Key Performance Indicators (KPIs)

- 콘텐츠 생성 요청 후 결과 반환까지 평균 응답 시간: 10초 이내
- 사용자당 일일 평균 슬라이드 생성 수: 5개 이상
- AI 생성 콘텐츠 수정 없이 사용 비율: 60% 이상
- 사용자 만족도 (5점 척도): 4.0 이상

---

## Section 3. Demo Scenario

1. 사용자가 Google 계정으로 웹앱에 로그인합니다.
2. 새 스토리보드 프로젝트를 생성하고 첫 번째 슬라이드를 추가합니다.
3. 슬라이드에 긴 텍스트를 붙여넣고 "요약 생성" 버튼을 클릭합니다.
4. AI가 텍스트를 요약하여 슬라이드 내용을 자동으로 채웁니다.
5. "이미지 생성" 버튼을 클릭하고 "밝은 색상의 추상 배경"이라는 프롬프트를 입력합니다.
6. AI가 이미지를 생성하여 슬라이드에 표시합니다.
7. "톤 바꾸기" 기능으로 요약된 텍스트를 "친근한 말투"로 변환합니다.
8. 새 슬라이드를 추가하고 "UI 생성" 프롬프트에 "모바일 쇼핑 앱 상품 목록 화면"을 입력합니다.
9. AI가 TailwindCSS 기반 HTML 코드를 생성하여 미리보기로 표시합니다.
10. 완성된 스토리보드를 HTML/CSS 코드로 내보내기합니다.

---

## Section 4. High-Level Architecture

### 4.1 System Diagram

```mermaid
C4Context
    title System Context Diagram for AI Storyboard Content Generator

    Person(user, "User", "디자이너/개발자/기획자")

    System_Ext(google_auth, "Google OAuth", "사용자 인증")
    System_Ext(bedrock, "AWS Bedrock", "AI 모델 서비스")
    System_Ext(s3, "AWS S3", "이미지 저장소")

    System(webapp, "AI Storyboard Generator", "스토리보드 기반 AI 콘텐츠 생성 웹앱")

    Rel(user, webapp, "Uses", "HTTPS")
    Rel(webapp, google_auth, "Authenticates", "OAuth 2.0")
    Rel(webapp, bedrock, "AI 요청", "HTTPS")
    Rel(webapp, s3, "이미지 저장/조회", "HTTPS")
```

```mermaid
C4Container
    title Container Diagram for AI Storyboard Content Generator

    Person(user, "User", "디자이너/개발자/기획자")

    System_Boundary(webapp, "AI Storyboard Generator") {
        Container(frontend, "Frontend", "Nuxt 4, TailwindCSS", "스토리보드 UI 및 사용자 인터랙션")
        Container(api_gateway, "API Gateway", "AWS API Gateway", "API 라우팅 및 인증")
        Container(lambda_summarize, "Summarize Lambda", "Node.js", "텍스트 요약 처리")
        Container(lambda_rephrase, "Rephrase Lambda", "Node.js", "어조 변경 처리")
        Container(lambda_image, "Image Gen Lambda", "Node.js", "이미지 생성 처리")
        Container(lambda_ui, "UI Gen Lambda", "Node.js", "UI 코드 생성 처리")
    }

    System_Ext(bedrock_claude, "Claude Opus/Sonnet", "텍스트 처리 모델")
    System_Ext(bedrock_sd, "Stable Diffusion XL", "이미지 생성 모델")
    System_Ext(s3, "AWS S3", "이미지 저장소")

    Rel(user, frontend, "Uses", "HTTPS")
    Rel(frontend, api_gateway, "API 호출", "REST/JSON")
    Rel(api_gateway, lambda_summarize, "요약 요청")
    Rel(api_gateway, lambda_rephrase, "어조 변경 요청")
    Rel(api_gateway, lambda_image, "이미지 생성 요청")
    Rel(api_gateway, lambda_ui, "UI 생성 요청")
    Rel(lambda_summarize, bedrock_claude, "InvokeModel")
    Rel(lambda_rephrase, bedrock_claude, "InvokeModel")
    Rel(lambda_image, bedrock_sd, "InvokeModel")
    Rel(lambda_image, s3, "이미지 업로드")
    Rel(lambda_ui, bedrock_claude, "InvokeModel")
```

### 4.2 Technology Stack

- Frontend: Nuxt 4 (Vue 3), TailwindCSS, Pinia (상태관리)
- Backend: AWS Lambda (Node.js), API Gateway
- AI Models: Amazon Bedrock (Claude Opus 4.5, Claude Sonnet 4.5, Stable Diffusion XL)
- Storage: AWS S3 (이미지 저장)
- Authentication: Google OAuth 2.0
- Infrastructure: AWS (Lambda, API Gateway, S3), GitHub Actions (CI/CD)

---

## Section 5. Design Specification

### 5.1 User Flow and Page Structure

#### 5.1.1 Key Pages (Features)

- F1: 로그인 화면
- F2: 스토리보드 목록 화면
- F3: 스토리보드 편집 화면 (메인)
- F4: 텍스트 요약 기능
- F5: 이미지 생성 기능
- F6: 어조 변경 기능
- F7: UI 디자인 생성 기능
- F8: 내보내기 기능

#### 5.1.2 Page Navigation

```mermaid
flowchart TD
    A[로그인 화면] -->|로그인 성공| B[스토리보드 목록]
    B -->|새 프로젝트 생성| C[스토리보드 편집]
    B -->|기존 프로젝트 선택| C
    C -->|슬라이드 선택| D[슬라이드 편집 영역]
    D -->|요약 버튼| E[텍스트 요약 실행]
    D -->|이미지 생성 버튼| F[이미지 생성 모달]
    D -->|톤 변경 버튼| G[어조 변경 실행]
    D -->|UI 생성 버튼| H[UI 생성 모달]
    C -->|내보내기 버튼| I[코드 내보내기]
```

---

## Section 6. Requirements Summary

### 6.1 Core Features (Functional Requirements)

- F1: Google OAuth 로그인 [Must-Have]
- F2: 스토리보드 프로젝트 관리 (생성/조회/삭제) [Must-Have]
- F3: 슬라이드 관리 (추가/삭제/순서변경) [Must-Have]
- F4: 텍스트 요약 생성 [Must-Have]
- F5: AI 이미지 생성 [Must-Have]
- F6: 텍스트 어조 변경 [Should-Have]
- F7: UI 디자인 코드 생성 [Should-Have]
- F8: HTML/CSS 코드 내보내기 [Must-Have]

### 6.2 Non-Functional Requirements

- NF1: 보안 - JWT 기반 API 인증, HTTPS 통신
- NF2: 성능 - AI 응답 시간 30초 이내
- NF3: 가용성 - 99% 이상 uptime
- NF4: 확장성 - 동시 사용자 100명 지원
- NF5: 접근성 - WCAG 2.1 AA 준수

---

## Section 7. Feature-Level Specification

### 7.1 F1: Google OAuth 로그인

#### 7.1.1 User Story

- As a 사용자, I want to Google 계정으로 로그인, so that 별도 회원가입 없이 서비스를 이용할 수 있다.

#### 7.1.2 User Flow

1. 로그인 화면에 "Google로 로그인" 버튼 표시
2. 버튼 클릭 시 Google OAuth 인증 페이지로 리다이렉트
3. 인증 성공 시 스토리보드 목록 화면으로 이동
4. 인증 실패 시 에러 메시지 표시

#### 7.1.3 Technical Description

1. Google OAuth 2.0 설정
   - Google Cloud Console에서 OAuth 클라이언트 ID 발급
   - Nuxt auth 모듈 설정
2. 토큰 처리
   - 인증 성공 시 access_token 및 refresh_token 저장
   - JWT 토큰으로 API 요청 시 인증
3. 세션 관리
   - Pinia store에 사용자 정보 저장
   - 토큰 만료 시 자동 갱신
4. 에러 처리
   - 인증 실패 시 "로그인에 실패했습니다. 다시 시도해주세요." 메시지 표시
   - 네트워크 오류 시 재시도 버튼 제공

#### 7.1.4 Acceptance Criteria

- [ ] Google 로그인 버튼 클릭 시 OAuth 인증 페이지로 이동
- [ ] 인증 성공 시 스토리보드 목록 화면으로 리다이렉트
- [ ] 인증 실패 시 에러 메시지 표시
- [ ] 로그아웃 시 세션 정보 삭제 및 로그인 화면으로 이동

---

### 7.2 F2: 스토리보드 프로젝트 관리

#### 7.2.1 User Story

- As a 사용자, I want to 스토리보드 프로젝트를 생성/조회/삭제, so that 여러 콘텐츠를 체계적으로 관리할 수 있다.

#### 7.2.2 User Flow

1. 스토리보드 목록 화면에서 기존 프로젝트 카드 형태로 표시
2. "+ 새 프로젝트" 버튼 클릭 시 프로젝트명 입력 모달 표시
3. 프로젝트 카드 클릭 시 해당 스토리보드 편집 화면으로 이동
4. 삭제 버튼 클릭 시 확인 후 프로젝트 삭제

#### 7.2.3 Technical Description

1. 프로젝트 데이터 구조

   ```typescript
   interface Project {
     id: string;
     name: string;
     userId: string;
     slides: Slide[];
     createdAt: Date;
     updatedAt: Date;
   }
   ```

2. LocalStorage 또는 IndexedDB에 프로젝트 데이터 저장 (MVP 단계)
3. CRUD 작업은 Pinia store actions로 구현
4. 에러 처리
   - 프로젝트명 미입력 시 "프로젝트명을 입력해주세요" 표시
   - 저장 실패 시 "저장에 실패했습니다" 메시지 및 재시도 옵션

#### 7.2.4 Acceptance Criteria

- [ ] 프로젝트 목록이 카드 형태로 표시됨
- [ ] 새 프로젝트 생성 시 프로젝트명 입력 필수
- [ ] 프로젝트 클릭 시 편집 화면으로 이동
- [ ] 삭제 시 확인 다이얼로그 표시 후 삭제 실행

---

### 7.3 F3: 슬라이드 관리

#### 7.3.1 User Story

- As a 사용자, I want to 슬라이드를 추가/삭제/순서변경, so that 스토리보드 구성을 자유롭게 편집할 수 있다.

#### 7.3.2 User Flow

1. 좌측 패널에 슬라이드 썸네일 목록 표시
2. "+ 새 슬라이드" 버튼으로 슬라이드 추가
3. 드래그 앤 드롭으로 슬라이드 순서 변경
4. 슬라이드 선택 시 우측 편집 영역에 상세 내용 표시
5. 삭제 버튼으로 슬라이드 제거

#### 7.3.3 Technical Description

1. 슬라이드 데이터 구조

   ```typescript
   interface Slide {
     id: string;
     title: string;
     content: string;
     imageUrl?: string;
     generatedHtml?: string;
     order: number;
   }
   ```

2. Vue Draggable 라이브러리로 드래그 앤 드롭 구현
3. 슬라이드 상태는 Pinia store에서 중앙 관리
4. 에러 처리
   - 최소 1개 슬라이드 유지 (마지막 슬라이드 삭제 불가)
   - 드래그 실패 시 원래 위치로 복원

#### 7.3.4 Acceptance Criteria

- [ ] 슬라이드 추가 버튼 클릭 시 새 슬라이드 생성
- [ ] 드래그 앤 드롭으로 순서 변경 가능
- [ ] 슬라이드 선택 시 편집 영역에 내용 표시
- [ ] 슬라이드 삭제 시 확인 후 제거 (최소 1개 유지)

---

### 7.4 F4: 텍스트 요약 생성

#### 7.4.1 User Story

- As a 사용자, I want to 긴 텍스트를 AI로 요약, so that 핵심 내용만 빠르게 추출할 수 있다.

#### 7.4.2 User Flow

1. 슬라이드 편집 영역에서 원본 텍스트 입력
2. "요약 생성" 버튼 클릭
3. 로딩 스피너 표시
4. AI 응답 수신 후 요약 결과를 슬라이드 내용에 반영
5. 원본과 요약 비교 표시 (선택사항)

#### 7.4.3 Technical Description

1. API 엔드포인트: `POST /api/summarize`
2. 요청 페이로드

   ```json
   {
     "text": "원본 텍스트",
     "length": "short" | "medium" | "long"
   }
   ```

3. Lambda 함수에서 Bedrock Claude Opus 4.5 호출
4. 프롬프트 설계

   ```
   System: 당신은 전문 요약가입니다. 주어진 텍스트를 핵심 내용 중심으로 간결하게 요약하세요.
   User: {원본 텍스트}
   ```

5. 응답: `{ "summary": "요약된 텍스트" }`
6. 에러 처리
   - 빈 텍스트 입력 시 "요약할 텍스트를 입력해주세요" 표시
   - API 타임아웃(30초) 시 "요청 시간이 초과되었습니다. 다시 시도해주세요" 표시
   - Bedrock 오류 시 "AI 서비스 오류가 발생했습니다" 표시

#### 7.4.4 Acceptance Criteria

- [ ] 텍스트 입력 후 요약 버튼 클릭 시 로딩 스피너 표시
- [ ] 요약 결과가 슬라이드 내용에 반영됨
- [ ] 빈 텍스트 입력 시 에러 메시지 표시
- [ ] API 오류 시 적절한 에러 메시지 표시

---

### 7.5 F5: AI 이미지 생성

#### 7.5.1 User Story

- As a 사용자, I want to 텍스트 프롬프트로 이미지 생성, so that 슬라이드에 적합한 비주얼을 빠르게 만들 수 있다.

#### 7.5.2 User Flow

1. "이미지 생성" 버튼 클릭
2. 프롬프트 입력 모달 표시 (스타일 옵션 포함)
3. "생성" 버튼 클릭 후 로딩 표시
4. 생성된 이미지를 슬라이드에 표시
5. 마음에 들지 않으면 재생성 가능

#### 7.5.3 Technical Description

1. API 엔드포인트: `POST /api/generate-image`
2. 요청 페이로드

   ```json
   {
     "prompt": "이미지 설명",
     "style": "photographic" | "digital-art" | "anime",
     "width": 512,
     "height": 512
   }
   ```

3. Lambda 함수에서 Bedrock Stable Diffusion XL 호출
4. 생성된 이미지를 S3에 업로드
5. Presigned URL 발급하여 응답

   ```json
   {
     "imageUrl": "https://s3.../presigned-url"
   }
   ```

6. 에러 처리
   - 빈 프롬프트 입력 시 "이미지 설명을 입력해주세요" 표시
   - 이미지 생성 실패 시 "이미지 생성에 실패했습니다. 다시 시도해주세요" 표시
   - S3 업로드 실패 시 재시도 로직 구현

#### 7.5.4 Acceptance Criteria

- [ ] 프롬프트 입력 모달에서 스타일 옵션 선택 가능
- [ ] 생성 버튼 클릭 시 로딩 표시
- [ ] 생성된 이미지가 슬라이드에 표시됨
- [ ] 재생성 버튼으로 새 이미지 생성 가능

---

### 7.6 F6: 텍스트 어조 변경

#### 7.6.1 User Story

- As a 사용자, I want to 텍스트의 어조를 변경, so that 대상 독자에 맞는 문체로 콘텐츠를 조정할 수 있다.

#### 7.6.2 User Flow

1. 슬라이드 텍스트 선택
2. "톤 바꾸기" 드롭다운에서 원하는 어조 선택 (격식체/친근한/유머러스 등)
3. 변환 실행 후 로딩 표시
4. 변환된 텍스트로 교체 또는 비교 표시

#### 7.6.3 Technical Description

1. API 엔드포인트: `POST /api/rephrase`
2. 요청 페이로드

   ```json
   {
     "text": "원본 텍스트",
     "tone": "casual" | "formal" | "humorous" | "professional"
   }
   ```

3. Lambda 함수에서 Bedrock Claude Opus 4.5 호출
4. 프롬프트 설계

   ```
   System: 다음 글을 {tone}한 톤으로 다시 작성하세요. 의미는 유지하되 문체만 변경합니다.
   User: {원본 텍스트}
   ```

5. 응답: `{ "revisedText": "변환된 텍스트" }`
6. 에러 처리
   - 텍스트 미선택 시 "변환할 텍스트를 선택해주세요" 표시
   - API 오류 시 "어조 변환에 실패했습니다" 표시

#### 7.6.4 Acceptance Criteria

- [ ] 어조 옵션 드롭다운에서 선택 가능
- [ ] 변환 실행 시 로딩 표시
- [ ] 변환된 텍스트로 교체됨
- [ ] 실행 취소(Undo)로 원본 복원 가능

---

### 7.7 F7: UI 디자인 코드 생성

#### 7.7.1 User Story

- As a 사용자, I want to 자연어로 UI 디자인 코드 생성, so that 빠르게 UI 프로토타입을 만들 수 있다.

#### 7.7.2 User Flow

1. "UI 생성" 버튼 클릭
2. UI 설명 프롬프트 입력 모달 표시
3. "생성" 버튼 클릭 후 로딩 표시
4. 생성된 HTML/CSS를 iframe 또는 미리보기 영역에 렌더링
5. 코드 탭에서 생성된 코드 확인 및 복사 가능

#### 7.7.3 Technical Description

1. API 엔드포인트: `POST /api/design-ui`
2. 요청 페이로드

   ```json
   {
     "prompt": "모바일 쇼핑 앱 상품 목록 화면, 그리드 2열, 이미지와 상품명, 하단 장바구니 버튼"
   }
   ```

3. Lambda 함수에서 Bedrock Claude Sonnet 4.5 호출
4. 프롬프트 설계

   ```
   System: 주어진 설명에 따라 TailwindCSS를 사용한 반응형 HTML 코드를 출력하세요.
   CDN 링크를 포함한 완전한 HTML 문서를 생성하세요.
   User: {UI 설명}
   ```

5. 응답: `{ "html": "<html>...</html>" }`
6. 프론트엔드에서 sandbox iframe에 렌더링
7. 에러 처리
   - 빈 프롬프트 입력 시 "UI 설명을 입력해주세요" 표시
   - 생성된 HTML 유효성 검사 실패 시 "유효하지 않은 코드가 생성되었습니다. 다시 시도해주세요" 표시
   - API 오류 시 "UI 생성에 실패했습니다" 표시

#### 7.7.4 Acceptance Criteria

- [ ] UI 설명 프롬프트 입력 모달 표시
- [ ] 생성된 HTML이 미리보기 영역에 렌더링됨
- [ ] 코드 탭에서 생성된 코드 확인 가능
- [ ] 코드 복사 버튼으로 클립보드에 복사 가능

---

### 7.8 F8: HTML/CSS 코드 내보내기

#### 7.8.1 User Story

- As a 사용자, I want to 생성된 콘텐츠를 코드로 내보내기, so that 실제 개발에 활용할 수 있다.

#### 7.8.2 User Flow

1. "내보내기" 버튼 클릭
2. 내보내기 옵션 선택 (전체 HTML / 개별 슬라이드)
3. 코드 미리보기 모달 표시
4. "복사" 또는 "다운로드" 버튼으로 코드 획득

#### 7.8.3 Technical Description

1. 클라이언트 사이드에서 슬라이드 데이터를 HTML 템플릿으로 변환
2. TailwindCSS CDN 링크 포함
3. Blob API로 파일 다운로드 구현
4. 클립보드 API로 코드 복사 기능 구현
5. 에러 처리
   - 빈 스토리보드 내보내기 시 "내보낼 콘텐츠가 없습니다" 표시
   - 다운로드 실패 시 "다운로드에 실패했습니다" 표시

#### 7.8.4 Acceptance Criteria

- [ ] 내보내기 옵션 선택 가능 (전체/개별)
- [ ] 코드 미리보기 모달에서 내용 확인 가능
- [ ] 복사 버튼 클릭 시 클립보드에 복사됨
- [ ] 다운로드 버튼 클릭 시 HTML 파일 다운로드됨

---

## Section 8. MVP Metrics

### 8.1 측정 항목 및 수집 방법

| 지표                       | 관련 기능 | 수집 방법              | 성공 임계값          |
| -------------------------- | --------- | ---------------------- | -------------------- |
| 로그인 성공률              | F1        | 로그인 이벤트 로깅     | 95% 이상             |
| 프로젝트 생성 수           | F2        | DB/LocalStorage 카운트 | 사용자당 일 1개 이상 |
| 슬라이드 생성 수           | F3        | 이벤트 로깅            | 사용자당 일 5개 이상 |
| 텍스트 요약 요청 수        | F4        | API 호출 로깅          | 일 100회 이상        |
| 텍스트 요약 평균 응답 시간 | F4        | API 응답 시간 측정     | 10초 이내            |
| 이미지 생성 요청 수        | F5        | API 호출 로깅          | 일 50회 이상         |
| 이미지 생성 평균 응답 시간 | F5        | API 응답 시간 측정     | 15초 이내            |
| 어조 변경 요청 수          | F6        | API 호출 로깅          | 일 30회 이상         |
| UI 생성 요청 수            | F7        | API 호출 로깅          | 일 20회 이상         |
| 내보내기 실행 수           | F8        | 이벤트 로깅            | 일 10회 이상         |
| API 에러율                 | NF1       | CloudWatch 로그        | 5% 미만              |
| 평균 API 응답 지연 시간    | NF2       | CloudWatch 메트릭      | 30초 이내            |
| 시스템 가동 시간           | NF3       | CloudWatch 알람        | 99% 이상             |

### 8.2 KPI 검증 방법

- **응답 시간 10초 이내**: CloudWatch에서 API Gateway 지연 시간 P95 모니터링
- **일일 슬라이드 생성 5개 이상**: 일별 사용자 활동 로그 집계
- **AI 생성 콘텐츠 수정 없이 사용 60%**: 생성 후 편집 이벤트 발생 여부 추적
- **사용자 만족도 4.0 이상**: MVP 테스트 후 설문조사 실시

---

## Section 9. Out-of-Scope

### 9.1 MVP 제외 기능

- Figma 연동 (Copy to Figma)
- 실시간 협업 기능
- 버전 관리 및 히스토리
- 다국어 지원
- 모바일 앱 (네이티브)
- 결제 및 구독 시스템
- 고급 이미지 편집 기능
- 주석(Annotate) 기능 (이미지 위에 직접 그려서 수정 요청)
- Interactive 모드 (화면 간 전환 시뮬레이션)
- Firebase Studio 연동
- React/Vue 컴포넌트 코드 변환
- 사용자 정의 테마 저장

### 9.2 향후 개선 계획 (Roadmap)

| 우선순위 | 기능                                    | 예상 시기 |
| -------- | --------------------------------------- | --------- |
| 1        | Figma 연동                              | Phase 2   |
| 2        | Interactive 모드 (화면 전환 시뮬레이션) | Phase 2   |
| 3        | 버전 관리 및 히스토리                   | Phase 2   |
| 4        | 주석(Annotate) 기능                     | Phase 3   |
| 5        | 실시간 협업                             | Phase 3   |
| 6        | React/Vue 컴포넌트 변환                 | Phase 3   |

### 9.3 알려진 기술 부채

- LocalStorage 기반 데이터 저장 → Phase 2에서 서버 DB로 마이그레이션 필요
- 단일 사용자 환경 → 멀티테넌시 지원 필요
- 이미지 Presigned URL 만료 → 영구 저장 및 CDN 연동 필요
- 프롬프트 하드코딩 → 프롬프트 관리 시스템 구축 필요
