import json
import os

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"


def save_json(rel_path: str, payload: dict):
    path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def main():
    # 1. Book Architecture
    save_json(
        "data/architecture/book_architecture.json",
        {
            "book_id": "SSEN_ELEM_MATH_5_1",
            "title": "쎈 초등수학 5-1",
            "total_pages_in_pdf": 272,
            "active_slice": {
                "unit_id": "UNIT_002",
                "unit_title": "2. 약수와 배수",
                "stage_id": "STAGE_B2",
                "stage_title": "B 유형 뽀개기 [2]",
                "page_range": [49, 55],
                "page_count": 7,
                "type_count": 10,
                "problem_count": 39,
            },
            "spread_symmetry": {
                "verso_even": ["PAGE_050", "PAGE_052", "PAGE_054"],
                "recto_odd": ["PAGE_049", "PAGE_051", "PAGE_053", "PAGE_055"],
            },
            "pedagogical_progression": [
                {"phase": "기본 개념·계산", "types": ["TYPE_040", "TYPE_041", "TYPE_042", "TYPE_043", "TYPE_044"], "badge_variant": "basic_green"},
                {"phase": "문해력 실생활 활용", "types": ["TYPE_045", "TYPE_046"], "badge_variant": "literacy_purple"},
                {"phase": "집중 공략 조건 추론", "types": ["TYPE_047", "TYPE_048", "TYPE_049"], "badge_variant": "focus_orange"},
            ],
        },
    )

    # 2. Page Templates
    save_json(
        "data/architecture/page_templates.json",
        {
            "page_size_mm": {"width": 217.77, "height": 296.69},
            "templates": [
                {
                    "template_id": "TPL_RECTO_2COL",
                    "side": "recto",
                    "applies_to": ["PAGE_049", "PAGE_051", "PAGE_053", "PAGE_055"],
                    "margins_mm": {"top": 14.0, "bottom": 16.0, "inner_left": 11.5, "outer_right": 20.5},
                    "columns": {
                        "count": 2,
                        "divider_x_mm": 106.5,
                        "left_col_x_mm": [11.5, 101.0],
                        "right_col_x_mm": [107.5, 197.0],
                    },
                    "fixed_chrome": ["top_right_answer_ref", "right_edge_unit_tab", "bottom_right_unit_and_page", "center_vertical_rule"],
                },
                {
                    "template_id": "TPL_VERSO_2COL",
                    "side": "verso",
                    "applies_to": ["PAGE_050", "PAGE_052", "PAGE_054"],
                    "margins_mm": {"top": 12.0, "bottom": 16.0, "outer_left": 20.5, "inner_right": 10.0},
                    "columns": {
                        "count": 2,
                        "divider_x_mm": 115.0,
                        "left_col_x_mm": [20.5, 110.5],
                        "right_col_x_mm": [116.5, 206.0],
                    },
                    "fixed_chrome": ["top_left_stage_emblem", "bottom_left_page_number", "center_vertical_rule"],
                },
            ],
        },
    )

    # 3. Design Tokens, Colors, Typography, Grid
    save_json(
        "data/design/colors.json",
        {
            "palette": {
                "paper_bg": "#FFFFFF",
                "ink_primary": "#222222",
                "ink_secondary": "#555555",
                "rule_divider": "#9E9E9E",
                "type_green_badge": "#4E9A47",
                "type_green_pill_bg": "#A6D9B5",
                "type_purple_badge": "#8E5278",
                "type_orange_badge": "#D86A43",
                "type_header_strip_bg": "#E6E6E7",
                "unit_tab_lime": "#C8DE6A",
                "badge_b_minus": "#4EA9D1",
                "badge_b_zero": "#7B8C68",
                "badge_b_plus": "#C95275",
                "badge_representative": "#E57A3B",
                "badge_step_yellow": "#E9D99B",
                "highlight_pink_text": "#C83E6B",
                "highlight_pink_fill": "#F8D5DE",
                "table_header_blue": "#B2D5F6",
                "box_border_gray": "#8D8D8D",
                "box_accent_orange": "#F29C38",
                "box_accent_coral": "#E8A298",
            }
        },
    )

    save_json(
        "data/design/typography.json",
        {
            "font_substitution_policy": "PDF has 0 embedded fonts (300dpi scan); mapped to visually matched Korean educational web fonts.",
            "families": {
                "body_serif": "'KoPubWorld Batang', 'Noto Serif KR', Georgia, serif",
                "ui_sans": "'Pretendard', 'Noto Sans KR', sans-serif",
                "math": "'KaTeX_Main', 'STIX Two Math', 'Noto Serif KR', serif",
                "handwriting_tag": "'Nanum Pen Script', 'Noto Sans KR', cursive",
            },
            "scale_pt": {
                "type_badge_num": {"size_pt": 11.5, "weight": 800, "family": "ui_sans"},
                "type_title": {"size_pt": 10.5, "weight": 700, "family": "ui_sans"},
                "type_concept_body": {"size_pt": 9.0, "weight": 400, "line_height": 1.55, "family": "ui_sans"},
                "problem_number": {"size_pt": 13.5, "weight": 800, "family": "ui_sans"},
                "problem_stem": {"size_pt": 10.2, "weight": 400, "line_height": 1.62, "family": "body_serif"},
                "problem_stem_bold": {"size_pt": 10.2, "weight": 700, "family": "body_serif"},
                "running_ref": {"size_pt": 7.5, "weight": 500, "family": "ui_sans"},
                "footer_page_num": {"size_pt": 11.0, "weight": 800, "family": "ui_sans"},
            },
        },
    )

    save_json(
        "data/design/grid_system.json",
        {
            "unit": "mm",
            "page_width": 217.77,
            "page_height": 296.69,
            "columns": 2,
            "column_width": 89.5,
            "column_gap": 6.5,
            "center_divider_width_pt": 0.6,
            "problem_vertical_rhythm_mm": {"compact": 32, "medium": 46, "tall_visual": 68, "descriptive_2step": 122},
        },
    )

    save_json(
        "data/design/design_tokens.json",
        {
            "version": "2.0-ssen-math",
            "radius_mm": {"type_box": 2.5, "type_badge": 2.0, "number_card": 2.2, "pill_badge": 4.0},
            "border_pt": {"type_box": 0.75, "number_card": 0.8, "table_cell": 0.5, "writing_line": 0.5},
            "spacing_mm": {"type_box_padding": 3.5, "problem_header_gap": 2.0, "answer_slot_top_gap": 4.5},
        },
    )

    # 4. Component Library (12 math components)
    save_json(
        "data/components/components.json",
        {
            "component_count": 12,
            "components": [
                {"id": "CMP_PAGE_FRAME_RECTO", "name": "홀수(오른면) 프레임", "fixed": True},
                {"id": "CMP_PAGE_FRAME_VERSO", "name": "짝수(왼면) 프레임", "fixed": True},
                {"id": "CMP_TYPE_CONCEPT_BOX", "name": "유형 개념 박스", "variants": ["basic_green", "literacy_purple", "focus_orange"]},
                {"id": "CMP_PROBLEM_CARD", "name": "수학 문항 카드", "difficulty_badges": ["B-", "B0", "B+"], "optional_tags": ["대표 문제", "서술형"]},
                {"id": "CMP_LADDER_DIVISION", "name": "연제법(L자 나눗셈) 도식", "highlight_modes": ["none", "gcd", "lcm"]},
                {"id": "CMP_NUMBER_CARD", "name": "숫자·수식 카드 박스", "styles": ["green_dashed", "orange_corner", "gray_round", "coral_round"]},
                {"id": "CMP_MULTIPLE_TABLE", "name": "배수 채우기 표", "grid": "2x7"},
                {"id": "CMP_FILL_BLANK_EQ", "name": "빈칸(□) 곱셈식 박스", "blank_symbol": "□"},
                {"id": "CMP_RULE_COND_BOX", "name": "규칙/조건 박스", "labels": ["규칙", "조건"]},
                {"id": "CMP_CHOICE_BOX", "name": "보기/선택 박스", "styles": ["green_pill", "subquestions_with_choice"]},
                {"id": "CMP_STEPWISE_WRITING", "name": "서술형 1·2단계 필기란", "default_lines": [3, 2]},
                {"id": "CMP_ANSWER_SLOT", "name": "답란 7종 규격", "types": ["bracket_single", "bracket_pair", "labeled_two_line", "table_and_bracket", "inline_blank", "subquestions_3", "stepwise_descriptive"]},
            ],
        },
    )

    # 5. Learning & Math Generation Rules
    save_json(
        "data/learning/math_concept_rules.json",
        {
            "unit": "2. 약수와 배수",
            "grade_level": "초등 5학년 1학기",
            "types": [
                {"type_id": "TYPE_040", "concept": "공배수 구하기", "operation": "common_multiples", "difficulty_dist": {"B-": 1, "B0": 3, "B+": 1}},
                {"type_id": "TYPE_041", "concept": "최소공배수 구하기(공배수 이용)", "operation": "lcm_by_listing", "difficulty_dist": {"B-": 1, "B0": 1, "B+": 1}},
                {"type_id": "TYPE_042", "concept": "공배수와 최소공배수의 관계", "operation": "multiples_of_lcm", "difficulty_dist": {"B0": 3, "B+": 1}},
                {"type_id": "TYPE_043", "concept": "최소공배수 구하기(곱셈식 이용)", "operation": "lcm_by_factorization", "difficulty_dist": {"B0": 2, "B+": 1}},
                {"type_id": "TYPE_044", "concept": "최소공배수 구하기(나눗셈 이용)", "operation": "lcm_by_ladder", "difficulty_dist": {"B0": 2, "B+": 1}},
                {"type_id": "TYPE_045", "concept": "최대공약수의 활용", "operation": "gcd_word_problem", "difficulty_dist": {"B0": 3, "B+": 2}},
                {"type_id": "TYPE_046", "concept": "최소공배수의 활용", "operation": "lcm_word_problem", "difficulty_dist": {"B0": 3, "B+": 2}},
                {"type_id": "TYPE_047", "concept": "어떤 수 구하기(공약수)", "operation": "find_divisor_with_remainder", "difficulty_dist": {"B0": 2, "B+": 2}},
                {"type_id": "TYPE_048", "concept": "어떤 수 구하기(공배수)", "operation": "find_multiple_with_remainder", "difficulty_dist": {"B0": 2, "B+": 2}},
                {"type_id": "TYPE_049", "concept": "어떤 수 구하기(최대공약수, 최소공배수)", "operation": "gcd_lcm_product_relation", "difficulty_dist": {"B0": 2, "B+": 1}},
            ],
        },
    )

    save_json(
        "data/learning/number_constraint_rules.json",
        {
            "curriculum": "2022 개정 초등 5-1 약수와 배수",
            "global_constraints": {
                "domain": "positive_integers",
                "max_input_number": 100,
                "max_lcm_value": 500,
                "gcd_must_be_gt_1_for_non_coprime_types": True,
                "answer_uniqueness": "required",
            },
            "type_specific_constraints": {
                "TYPE_045_gcd_word": "두 수의 최대공약수가 3~15 범위의 자연수여야 함",
                "TYPE_046_lcm_word": "두 수의 최소공배수가 12~120 범위이며 시각/일수/길이 단위가 현실적이어야 함",
                "TYPE_047_remainder": "나누는 수(공약수)는 반드시 나머지보다 커야 하며, 조건을 만족하는 해가 1개 또는 명시된 소수 개수로 확정되어야 함",
                "TYPE_049_gcd_lcm": "A × B = GCD × LCM 성립, 몫 a와 b는 서로소(gcd(a,b)=1)여야 함",
            },
        },
    )

    print("Built architecture, design, component, and learning JSONs.")


if __name__ == "__main__":
    main()
