# TEXTBOOK BLUEPRINT — Great Writing Foundations (5th Ed.)

**AI 교재 역설계 및 동일 판본 재현을 위한 통합 레퍼런스 시스템**  
*Great Writing Foundations (Fifth Edition)* (Keith S. Folse, National Geographic Learning) 전체 **256페이지**를 전수 추출·구조화하여, 원본 PDF 없이도 동일한 판본 규격(`210 × 297 mm`)의 신규 교재를 생성·검증할 수 있도록 구축한 공개 아카이브입니다.

- **라이브 웹사이트 (GitHub Pages)**: https://kingspledu.github.io/great-writing-foundations-blueprint/
- **총 페이지**: `256` pages (`10,526` text blocks / `241,425` chars / JSON Schema 검증 오류 `0`)

---

## 전체 파일 디렉토리 바로가기

### 1. 원본 교재 데이터 (`data/original/`)
- [original_textbook_master.json](data/original/original_textbook_master.json) — 256페이지 전체 통합 원문 JSON
- [book_metadata.json](data/original/book_metadata.json) — 원본 PDF 메타데이터, 추출 통계, 페이지 유형 분포
- [text_index.json](data/original/text_index.json) — 256페이지 전수 검색 인덱스
- [pages/](data/original/pages/) — 개별 페이지 JSON 256개 (`page_001.json` ~ `page_256.json`)
- [units/](data/original/units/) — 단원/섹션별 JSON 17개 (`front_matter.json`, `unit_001.json` ~ `unit_014.json`, `writers_handbook.json`, `index.json`)

### 2. 교재 메타구조 (`data/architecture/`)
- [book_architecture.json](data/architecture/book_architecture.json) — 14개 단원 및 거시 구조 맵
- [page_templates.json](data/architecture/page_templates.json) — 12종 표준 페이지 템플릿 정의
- [component_tree.json](data/architecture/component_tree.json) — 교재-단원-섹션-컴포넌트 계층 트리
- [dependency_map.json](data/architecture/dependency_map.json) — 페이지/섹션 간 교육적 연계 규칙

### 3. 디자인 시스템 (`data/design/`)
- [design_tokens.json](data/design/design_tokens.json) — 용지·여백·색상·간격·선 굵기 토큰
- [typography.json](data/design/typography.json) — 서체 패밀리 및 12단계 타이포그래피 스케일
- [colors.json](data/design/colors.json) — 브랜드 컬러 팔레트 (Hex/RGB/역할)
- [grid_system.json](data/design/grid_system.json) — `210 × 297 mm` 그리드 및 영역 좌표
- [styles.json](data/design/styles.json) — 텍스트 블록별 스타일 ID 매핑

### 4. 컴포넌트 라이브러리 & 학습 구조 (`data/components/`, `data/learning/`)
- [components.json](data/components/components.json) — 12종 교재 핵심 컴포넌트(고정 속성 vs 가변 슬롯)
- [component_schemas.json](data/components/component_schemas.json) — 컴포넌트별 슬롯 제약 계약
- [learning_structure.json](data/learning/learning_structure.json) — 5단계 단원 학습 사이클 & CEFR A1–A2 난이도 체계
- [vocabulary_rules.json](data/learning/vocabulary_rules.json) — 14개 단원 모음 발음(Phonics) 커리큘럼 & 어휘 규칙
- [sentence_rules.json](data/learning/sentence_rules.json) — 문장 길이·절 구조·구두점 규칙
- [grammar_rules.json](data/learning/grammar_rules.json) — 14개 단원 문법 스코프 & 시퀀스
- [exercise_patterns.json](data/learning/exercise_patterns.json) — 연습문제 유형 패턴

### 5. JSON Schema & 신규 판본 재현 테스트 (`data/schemas/`, `data/reproduction/`)
- [original_textbook.schema.json](data/schemas/original_textbook.schema.json)
- [page.schema.json](data/schemas/page.schema.json)
- [component.schema.json](data/schemas/component.schema.json)
- [content.schema.json](data/schemas/content.schema.json)
- [sample_new_unit1.json](data/reproduction/sample_new_unit1.json) — 신규 테마(*Global Science, Nature & Everyday Discovery*) 동일 판본 재현 데이터

### 6. AI 레퍼런스 매뉴얼 (`ai-reference/`)
- [AI_MASTER_REFERENCE.md](ai-reference/AI_MASTER_REFERENCE.md)
- [BOOK_ARCHITECTURE.md](ai-reference/BOOK_ARCHITECTURE.md)
- [PAGE_SPECIFICATIONS.md](ai-reference/PAGE_SPECIFICATIONS.md)
- [DESIGN_GUIDELINES.md](ai-reference/DESIGN_GUIDELINES.md)
- [CONTENT_GENERATION.md](ai-reference/CONTENT_GENERATION.md)
- [VALIDATION_RULES.md](ai-reference/VALIDATION_RULES.md)

### 7. 웹사이트, 템플릿, 렌더링/검증 엔진 & 추출 스크립트
- 웹사이트: [index.html](index.html), [app.css](app.css), [app.js](app.js)
- 판본 CSS 템플릿: [templates/styles/edition.css](templates/styles/edition.css)
- 엔진: [engine/json-loader.js](engine/json-loader.js), [engine/renderer.js](engine/renderer.js), [engine/validator.js](engine/validator.js), [engine/preview.js](engine/preview.js)
- 원본 페이지 스캔 이미지 (256장): [assets/original_pages/](assets/original_pages/)
- 전수 추출·OCR·빌드 스크립트 & 원시 데이터: [scripts/01_extract_pages.py](scripts/01_extract_pages.py), [scripts/02_run_ocr.ps1](scripts/02_run_ocr.ps1), [scripts/03_build_database.py](scripts/03_build_database.py), [scripts/visual_meta.json](scripts/visual_meta.json), [scripts/ocr_raw.json](scripts/ocr_raw.json)
