# AI MASTER REFERENCE — 쎈 초등수학 5-1 (49~55쪽)

> 이 문서는 원본 PDF를 열람할 수 없는 외부 AI 에이전트가 **JSON 데이터와 본 지침서만으로 `쎈 초등수학 5-1` 49~55쪽과 동일한 판본 규격의 신규 수학 교재를 생성**할 수 있도록 작성된 마스터 레퍼런스입니다.

## 1. 참조 데이터 맵
- 통합 원문: `data/original/original_textbook_master.json`
- 페이지별 설계: `data/original/pages/page_049.json` ~ `page_055.json`
- 아키텍처: `data/architecture/book_architecture.json`, `page_templates.json`
- 디자인 시스템: `data/design/colors.json`, `typography.json`, `grid_system.json`, `design_tokens.json`
- 컴포넌트 명세: `data/components/components.json`
- 수학 생성 규칙: `data/learning/math_concept_rules.json`, `number_constraint_rules.json`

## 2. 절대 고정 규칙 (판본 불변 조건)
1. **용지 및 2단 분할**: `217.77 × 296.69 mm`, 중앙 세로 구분선(홀수면 `106.5 mm`, 짝수면 `115.0 mm`), 2단 구성.
2. **홀/짝수 양면 프레임**:
   - 홀수면(`049, 051, 053, 055`): 우상단 `빠른 정답 / 자세한 풀이` 참조, 우측 `2단원` 연두 탭, 우하단 `2. 약수와 배수 0XX`.
   - 짝수면(`050, 052, 054`): 좌상단 `B 유형 뽀개기 [2]` 엠블럼, 좌하단 `0XX`.
3. **유형 박스 3색 체계**:
   - `유형 040~044`: 초록 배지 (`#4E9A47`) — 기본 개념·계산
   - `유형 045~046`: 보라 배지 (`#8E5278`) + `문해력` 태그 — 실생활 활용
   - `유형 047~049`: 주황 배지 (`#D86A43`) + `집중 공략` 태그 + `공략 방법` / `[1단계]/[2단계]`
4. **문항 수량·배지 고정**: 총 39문항(`183~221`), 각 페이지의 문항 수·난이도 배지(`B-`/`B0`/`B+`)·태그(`대표 문제`, `서술형`)·답란 유형을 변경하지 않는다.

## 3. 신규 콘텐츠 생성 규칙
1. **수치 교체 제약**: 초등 5-1 교육과정 자연수 범위(`≤ 100`, 최소공배수 `≤ 500`)를 준수하며, 반드시 Python `math.gcd`/`math.lcm`으로 정답 유일성과 조건 성립 여부를 검증한다.
2. **문장제 소재 교체**: `유형 045~046`의 소재(연필/공책, 철사, 사과/배, 목장 말뚝, 기계 점검, 운동장 달리기, 점 찍기, 운동 날짜)를 새로운 일상 소재로 교체하되, 문장 길이는 원본의 `±15%` 이내로 유지하여 2단 컬럼 넘침을 방지한다.
3. **연제법·표·서술형 유지**: `CMP_LADDER_DIVISION`, `CMP_MULTIPLE_TABLE`, `CMP_FILL_BLANK_EQ`, `CMP_STEPWISE_WRITING` 슬롯은 반드시 구조화 JSON 필드(`steps`, `final_quotients`, `rows`)로 출력하며, 렌더링은 고정 템플릿 엔진에 위임한다.
