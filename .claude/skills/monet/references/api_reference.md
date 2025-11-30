# MCP Server API Documentation

## 개요

MCP Server는 랜딩 페이지 컴포넌트 레지스트리를 제공하는 REST API 서버입니다. 컴포넌트 검색, 상세 조회, 코드 가져오기, 카테고리 탐색, 통계 정보 조회 등의 기능을 제공합니다.

## 기본 정보

- **Base URL**: `http://localhost:3001/api/v1`
- **Content-Type**: `application/json`
- **인증**: 별도 인증 필요 없음

## API 목록

### 1. 컴포넌트 검색 API

**엔드포인트**: `GET /api/v1/components/search`

**쿼리 파라미터**:

- `query` (string, 필수): 검색어
- `category` (string, 필수): 카테고리 필터

### 2. 컴포넌트 상세 정보 API

**엔드포인트**: `GET /api/v1/components/{id}`

**경로 파라미터**:

- `id` (string, 필수): 컴포넌트 ID

**쿼리 파라미터**:

- `include_similar` (boolean, 선택): 유사 컴포넌트 포함 여부 (기본값: true)

### 3. 컴포넌트 코드 API

**엔드포인트**: `GET /api/v1/components/{id}/code`

**경로 파라미터**:

- `id` (string, 필수): 컴포넌트 ID

**응답**:

- `component_id`: 컴포넌트 ID
- `code`: React/TypeScript 소스 코드
- `code_info`: 코드 정보 (라인 수, exports, imports 등)
- `dependencies`: NPM 패키지 의존성
- `integration_guide`: 통합 가이드

### 4. 카테고리 목록 API

**엔드포인트**: `GET /api/v1/categories`

**응답**:

- 사용 가능한 모든 카테고리 목록과 각 카테고리의 컴포넌트 수

### 5. 통계 정보 API

**엔드포인트**: `GET /api/v1/stats`

**쿼리 파라미터**:

- `include_examples` (boolean, 선택): 예시 컴포넌트 ID 포함 여부 (기본값: true)

**응답**:

- 전체 컴포넌트 수
- 카테고리별 통계
- 태그별 통계 (functional, style, layout, industry)
- 사용된 폰트 목록
- 검색 팁

## 사용 가능한 카테고리

- `hero`: Hero sections and landing page headers
- `stats`: Statistics and metrics displays
- `testimonial`: Customer testimonials and reviews
- `feature`: Feature showcases and benefit sections
- `pricing`: Pricing tables and payment components
- `cta`: Call-to-action sections
- `contact`: Contact forms and information
- `faq`: Frequently asked questions
- `how-it-works`: Process explanations and step-by-step guides
- `biography`: Team member profiles and bios
- `before-after`: Comparison sections
- `showcase`: Product or portfolio showcases

## 공통 태그 타입

### Functional Tags

컴포넌트의 기능적 특성: `cta`, `hero`, `pricing`, `form`, `navigation` 등

### Style Tags

디자인 스타일: `minimal`, `modern`, `dark-theme`, `gradient`, `glassmorphism` 등

### Layout Tags

레이아웃 구조: `centered`, `grid`, `full-width`, `split`, `cards` 등

### Industry Tags

산업 분야: `saas`, `ecommerce`, `landing`, `portfolio`, `agency` 등

## 에러 코드

- `INTERNAL_ERROR`: 서버 내부 오류
- `COMPONENT_NOT_FOUND`: 컴포넌트를 찾을 수 없음
- `CODE_NOT_FOUND`: 컴포넌트 코드를 찾을 수 없음
- `EMPTY_RESULTS`: 검색 결과가 없음
