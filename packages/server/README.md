# Server Package

AWS Bedrock 기반 UI 생성 백엔드 (Python + Strands Agents)

## 실행

```bash
uv sync
uv run python src/main.py
```

서버: http://localhost:3001

## API

### GET /ping

Health check

```json
{ "status": "ok" }
```

### POST /api/design-ui

UI 코드 생성 (스트리밍)

```json
// Request
{ "prompt": "모바일 쇼핑 앱 상품 목록 화면" }

// Response: text/plain stream
```

## 요구사항

- AWS 자격 증명 (Bedrock 접근 권한)
- us-east-1 리전 사용
