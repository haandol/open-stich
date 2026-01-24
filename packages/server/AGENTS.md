# Server Package Guide

## Overview

AWS Bedrock + Strands Agents 기반 UI 생성 서버 (헥사고날 아키텍처)

## Structure

```
src/
├── main.py                              # FastAPI 앱 진입점
├── di/
│   └── container.py                     # DI Container
├── ports/
│   ├── dto/                             # Request/Response DTO
│   │   ├── ping.py
│   │   └── design_ui.py
│   └── interfaces/
│       └── ui_generator.py              # Port 인터페이스
└── adapters/
    ├── primary/
    │   ├── router.py                    # 중앙 라우터
    │   ├── ping/
    │   │   └── ping_controller.py       # Health check
    │   └── design_ui/
    │       └── design_ui_controller.py  # UI 생성 컨트롤러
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
- DI Container (di/container.py)
- 클래스 기반 컨트롤러
- 중앙 라우터 (adapters/primary/router.py)

## Safe to Modify

- 프롬프트 내용 수정 (bedrock_ui_generator.py)
- 새 Port/Adapter 추가

## Approach with Caution

- Bedrock 모델 ID 변경
- AWS 리전 설정
