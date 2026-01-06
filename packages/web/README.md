# Web Package

Nuxt 4 프론트엔드 애플리케이션

## 실행

```bash
pnpm install
pnpm dev
```

웹: http://localhost:3000

## 기능

- 프롬프트 입력 폼
- AI 생성 코드 표시
- iframe 미리보기
- 코드 복사

## 환경 설정

`nuxt.config.ts`에서 API 서버 주소 설정:

```ts
runtimeConfig: {
  public: {
    apiBase: "http://localhost:3001",
  },
},
```
