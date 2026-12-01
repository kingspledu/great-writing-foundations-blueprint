# TEXTBOOK BLUEPRINT — Great Writing Series (Foundations · Book 1 · Book 2)

**AI 교재 역설계 및 동일 판본 재현을 위한 통합 시리즈 레퍼런스 시스템**  
National Geographic Learning *Great Writing* 시리즈 3권 총 **864페이지**를 전수 추출·구조화하여, 원본 PDF 없이도 동일한 판본 규격의 신규 교재를 생성·검증할 수 있도록 구축한 공개 아카이브입니다.

- **라이브 멀티북 웹사이트 (GitHub Pages)**: https://kingspledu.github.io/great-writing-foundations-blueprint/
- **시리즈 카탈로그**: [books/catalog.json](books/catalog.json)

| 교재 | 판본 | 페이지 | 단원 | 데이터 루트 |
|---|---|---|---|---|
| **Great Writing Foundations** | 5th Edition | 256 pp. | 14 Units | [data/](data/) · [assets/original_pages/](assets/original_pages/) |
| **Great Writing 1: Great Sentences for Great Paragraphs** | 4th Edition | 286 pp. | 8 Units | [books/book-1/data/](books/book-1/data/) · [books/book-1/assets/original_pages/](books/book-1/assets/original_pages/) |
| **Great Writing 2: Great Paragraphs** | 4th Edition | 322 pp. | 11 Units | [books/book-2/data/](books/book-2/data/) · [books/book-2/assets/original_pages/](books/book-2/assets/original_pages/) |

---

## 주요 디렉토리 바로가기

### Great Writing Foundations (5th Ed., 256 pp.)
- 원문 통합/개별/단원 JSON: [data/original/original_textbook_master.json](data/original/original_textbook_master.json), [data/original/pages/](data/original/pages/), [data/original/units/](data/original/units/)
- 메타구조·디자인·컴포넌트·학습규칙: [data/architecture/](data/architecture/), [data/design/](data/design/), [data/components/](data/components/), [data/learning/](data/learning/)

### Great Writing 1 (4th Ed., 286 pp.)
- 원문 통합/개별/단원 JSON: [books/book-1/data/original/original_textbook_master.json](books/book-1/data/original/original_textbook_master.json), [books/book-1/data/original/pages/](books/book-1/data/original/pages/), [books/book-1/data/original/units/](books/book-1/data/original/units/)
- 메타구조·디자인·학습규칙: [books/book-1/data/architecture/](books/book-1/data/architecture/), [books/book-1/data/design/](books/book-1/data/design/), [books/book-1/data/learning/](books/book-1/data/learning/)

### Great Writing 2 (4th Ed., 322 pp.)
- 원문 통합/개별/단원 JSON: [books/book-2/data/original/original_textbook_master.json](books/book-2/data/original/original_textbook_master.json), [books/book-2/data/original/pages/](books/book-2/data/original/pages/), [books/book-2/data/original/units/](books/book-2/data/original/units/)
- 메타구조·디자인·학습규칙: [books/book-2/data/architecture/](books/book-2/data/architecture/), [books/book-2/data/design/](books/book-2/data/design/), [books/book-2/data/learning/](books/book-2/data/learning/)

### 공통 AI 레퍼런스 · 스키마 · 엔진 · 추출 스크립트
- AI 레퍼런스 매뉴얼 (6종): [ai-reference/](ai-reference/)
- JSON Schema (4종): [data/schemas/](data/schemas/)
- 웹사이트 & 렌더러/검증기: [index.html](index.html), [app.js](app.js), [engine/](engine/), [templates/styles/edition.css](templates/styles/edition.css)
- 추출·OCR·빌드 스크립트: [scripts/](scripts/)
