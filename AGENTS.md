# Stich Project Guide

This file acts as a living wiki for the repository.

## Overview

Stich는 Google Stitch 서비스를 참고한 AI 스토리보드 콘텐츠 생성기 PoC입니다.
자연어 프롬프트를 통해 텍스트 요약, 이미지 생성, 어조 변경, UI 디자인 생성 등 다양한 AI 콘텐츠를 스토리보드 형태로 생성하고 관리합니다.

## Repository Structure

### Core Packages

- **`packages/web`** – Nuxt 4 프론트엔드 애플리케이션
  - 스토리보드 UI 및 사용자 인터랙션
  - Google OAuth 로그인
  - AI 콘텐츠 생성 요청 및 결과 표시
  - Technology: Nuxt 4, TypeScript, TailwindCSS, Pinia

- **`packages/server`** – AWS Lambda 백엔드 서비스
  - 텍스트 요약 (Summarize Lambda)
  - 어조 변경 (Rephrase Lambda)
  - 이미지 생성 (Image Gen Lambda)
  - UI 코드 생성 (UI Gen Lambda)
  - Technology: Node.js, AWS Lambda, API Gateway

### Documentation

- `ALPS_Stitch_Clone.md` – 프로젝트 명세서 (기능 요구사항, 아키텍처, 데모 시나리오)

## Technology Stack

### Frontend (Web)

- **Framework**: Nuxt 4 (Vue 3)
- **Language**: TypeScript
- **Styling**: TailwindCSS
- **State Management**: Pinia
- **Authentication**: Google OAuth 2.0

### Backend (Server)

- **Runtime**: Node.js
- **Deployment**: AWS Lambda
- **API**: AWS API Gateway
- **AI Services**: AWS Bedrock (Claude Opus 4.5, Claude Sonnet 4.5, Stable Diffusion XL)
- **Storage**: AWS S3 (이미지 저장)

### Infrastructure

- **Package Manager**: pnpm (workspace)
- **CI/CD**: GitHub Actions

## Development Commands

```bash
# Install dependencies
pnpm install

# Web development
pnpm --filter web dev

# Server development
pnpm --filter server dev
```

## Code Style & Conventions

### General

- Prettier for code formatting
- TypeScript for type safety
- Package manager: pnpm (workspace)

### Web Package

- Vue 3 Composition API
- TailwindCSS utilities
- Component organization by feature
- Pinia stores for state management

### Server Package

- AWS Lambda handler patterns
- Proper error handling and logging
- Environment variables for configuration

## Agent-specific Instructions

### Safe to Modify

- Component files in package directories
- Utility functions and helpers
- Documentation files
- Styling and UI components

### Approach with Caution

- Authentication flows (Google OAuth)
- AWS Bedrock API integration
- Lambda function configurations
- Environment variable references

### Key Patterns to Follow

- Follow existing code organization
- Implement proper TypeScript typing
- Add appropriate error handling
- Use environment variables for secrets
- Maintain accessibility compliance

## Security Considerations

- Environment variables for sensitive configuration
- Google OAuth for authentication
- No hardcoded secrets in codebase
- S3 presigned URLs for image access
- Input validation and sanitization

## Further Reading

- `ALPS_Stitch_Clone.md` – 상세 기능 명세 및 아키텍처
