# TEXTBOOK BLUEPRINT — 쎈 초등수학 5-1 (49~55쪽)

300 DPI 스캔 이미지 기반 **쎈 초등수학 5-1** 2단원 `약수와 배수` — **B단계 유형 뽀개기 [2] (49~55쪽, 유형 040~049, 문항 183~221)**를 역설계하여, 원본 PDF 없이도 AI가 동일한 판본 규격의 신규 수학 교재를 재현할 수 있도록 구축한 통합 레퍼런스 시스템입니다.

- **라이브 웹페이지 (GitHub Pages)**: https://kingspledu.github.io/ssen-5-1-blueprint/
- **리소스 매니페스트 (AI 탐색용)**: https://kingspledu.github.io/ssen-5-1-blueprint/manifest.json
- **AI 마스터 지침서**: [ai-reference/AI_MASTER_REFERENCE.md](ai-reference/AI_MASTER_REFERENCE.md)
- **수학 교재 최적화 규격서**: [docs/writing-block-math-v2.md](docs/writing-block-math-v2.md)

## 포함 리소스 구성

- `index.html`, `blueprint_bundle.js`: 인터랙티브 AI 레퍼런스 웹앱 & 동일 판본 HTML/CSS·PDF 인쇄 렌더러
- `data/original/`: 통합 원문 JSON(`original_textbook_master.json`), 페이지별 JSON(`page_049.json`~`page_055.json`), 단원 슬라이스, 검색 인덱스, 메타데이터
- `data/architecture/`, `data/design/`, `data/components/`, `data/learning/`, `data/schemas/`: 2단 양면 그리드, 실측 HEX 컬러 토큰, 타이포그래피, 수학 전용 12종 컴포넌트, 출제 제약 규칙, JSON Schema
- `data/generated/new_edition_p49_55.json`: Python 수학 검산을 통과한 AI 신규 판본 데모(15개 대표 문항 교체)
- `assets/original_pages/`, `assets/preview_pages/`: 49~55쪽 원본 300 DPI JPEG 및 150 DPI PNG
- `scripts/`: 전처리·JSON 생성·구조/수학 전수 검산(`validate_all.py`)·신규 판본 생성·웹 번들링 스크립트

## 로컬 재현 및 검증 방법

```bash
# 1. 구조 및 39문항 수학 정합성 전수 검산
python scripts/validate_all.py

# 2. 신규 판본 재생성 및 웹 데이터 번들 갱신
python scripts/generate_new_edition.py
python scripts/bundle_web_data.py
```
