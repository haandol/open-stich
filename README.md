# Stich

AI 스토리보드 콘텐츠 생성기 PoC - Google Stitch 서비스 참고

## 기능

- 자연어 프롬프트로 TailwindCSS 기반 UI 코드 생성
- 실시간 미리보기
- 코드 복사

## 기술 스택

- **Frontend**: Nuxt 4, TailwindCSS
- **Backend**: Node.js, AWS Lambda
- **AI**: AWS Bedrock (Claude Sonnet)

## 실행 방법

```bash
# 의존성 설치
pnpm install

# 서버 실행 (터미널 1)
pnpm --filter server dev

# 웹 실행 (터미널 2)
pnpm --filter web dev
```

- 서버: http://localhost:3001
- 웹: http://localhost:3000

## 요구사항

- Node.js 18+
- pnpm
- AWS 자격 증명 (Bedrock 접근 권한)

## 프로젝트 구조

```
packages/
├── server/     # Lambda 백엔드
└── web/        # Nuxt 프론트엔드
```
