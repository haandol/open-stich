# Server Package Guide

## Overview

AWS Bedrock + Strands Agents 기반 UI 생성 서버 (헥사고날 아키텍처)

## Structure

```
src/
├── main.py                              # FastAPI 앱 진입점
├── ports/
│   └── interfaces/
│       └── ui_generator.py              # Port 인터페이스
└── adapters/
    ├── primary/
    │   └── design_ui_controller.py      # HTTP 컨트롤러
    └── secondary/
        └── bedrock_ui_generator.py      # Bedrock 구현체
```

## Technology

- Python 3.13+
- FastAPI + Uvicorn
- Strands Agents (Bedrock)
- Claude Sonnet 4.5

## Key Patterns

- 헥사고날 아키텍처 (Ports & Adapters)
- 의존성 주입 (main.py에서 조립)
- 스트리밍 응답

## Safe to Modify

- 프롬프트 내용 수정 (bedrock_ui_generator.py)
- 새 Port/Adapter 추가

## Approach with Caution

- Bedrock 모델 ID 변경
- AWS 리전 설정
