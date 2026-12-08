import copy
import json
import math
import os

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"


def lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b)


def build_39_replacements():
    return {
        "PROB_183": {
            "original_text": "빈칸에 가장 작은 수부터 써넣고, 3과 6의 공배수를 가장 작은 수부터 차례로 3개 쓰시오.",
            "visual": {
                "component_id": "CMP_MULTIPLE_TABLE",
                "rows": [
                    {"header": "3의 배수", "cells": ["", "", "", "", "", "", "..."]},
                    {"header": "6의 배수", "cells": ["", "", "", "", "", "", "..."]},
                ],
            },
            "verified_answer": {"final": "6, 12, 18"},
            "check": lambda: [lcm(3, 6) * i for i in range(1, 4)] == [6, 12, 18],
        },
        "PROB_184": {
            "original_text": "8과 6의 공배수를 가장 작은 수부터 차례로 3개 쓰시오.",
            "verified_answer": {"final": "24, 48, 72"},
            "check": lambda: [lcm(8, 6) * i for i in range(1, 4)] == [24, 48, 72],
        },
        "PROB_185": {
            "original_text": "20부터 70까지의 수 중에서 4와 6의 공배수는 모두 몇 개인지 구하시오.",
            "verified_answer": {"final": "4개", "values": [24, 36, 48, 60]},
            "check": lambda: [x for x in range(20, 71) if x % lcm(4, 6) == 0] == [24, 36, 48, 60],
        },
        "PROB_186": {
            "original_text": "12와 18의 공배수 중에서 100보다 작은 수를 모두 구하시오.",
            "verified_answer": {"final": "36, 72"},
            "check": lambda: [x for x in range(1, 100) if x % lcm(12, 18) == 0] == [36, 72],
        },
        "PROB_187": {
            "original_text": "20과 15의 공배수 중에서 가장 작은 세 자리 수를 구하시오.",
            "verified_answer": {"final": "120"},
            "check": lambda: min(x for x in range(100, 1000) if x % lcm(20, 15) == 0) == 120,
        },
        "PROB_188": {
            "original_text": "두 수의 공배수를 가장 작은 수부터 차례로 3개 쓰고, 최소공배수를 구하시오.",
            "visual": {
                "component_id": "CMP_NUMBER_CARD",
                "style": "green_dashed",
                "items": ["12", "16"],
            },
            "verified_answer": {"공배수": "48, 96, 144", "최소공배수": "48", "final": "공배수: 48, 96, 144 / 최소공배수: 48"},
            "check": lambda: lcm(12, 16) == 48,
        },
        "PROB_189": {
            "original_text": "14와 21의 공배수 중에서 가장 작은 수를 구하시오.",
            "verified_answer": {"final": "42"},
            "check": lambda: lcm(14, 21) == 42,
        },
        "PROB_190": {
            "original_text": "지호는 1부터 60까지의 수를 차례로 말하면서 다음 규칙으로 놀이를 했습니다. 처음으로 만세를 부르면서 동시에 고개를 끄덕여야 하는 수를 구하시오.",
            "visual": {
                "component_id": "CMP_RULE_COND_BOX",
                "label": "규칙",
                "items": [
                    "6의 배수에서는 말하는 대신 만세를 부릅니다.",
                    "9의 배수에서는 말하는 대신 고개를 끄덕입니다.",
                ],
            },
            "verified_answer": {"final": "18"},
            "check": lambda: lcm(6, 9) == 18,
        },
        "PROB_191": {
            "original_text": "두 수의 공배수와 두 수의 최소공배수의 배수를 가장 작은 수부터 차례로 2개씩 쓰고, 그 관계를 쓰시오.",
            "visual": {
                "component_id": "CMP_NUMBER_CARD",
                "style": "orange_corner",
                "items": ["40", "60"],
            },
            "verified_answer": {
                "공배수": "120, 240",
                "최소공배수의 배수": "120, 240",
                "final": "120, 240 (같습니다)",
            },
            "check": lambda: lcm(40, 60) == 120,
        },
        "PROB_192": {
            "original_text": "다음 두 수의 최소공배수는 24입니다. 두 수의 공배수 중에서 두 자리 수는 모두 몇 개입니까?",
            "visual": {
                "component_id": "CMP_NUMBER_CARD",
                "style": "gray_round",
                "items": ["3", "■"],
            },
            "verified_answer": {"final": "4개", "values": [24, 48, 72, 96]},
            "check": lambda: [x for x in range(10, 100) if x % 24 == 0] == [24, 48, 72, 96],
        },
        "PROB_193": {
            "original_text": "어떤 두 수의 최소공배수가 36일 때 두 수의 공배수 중에서 가장 작은 세 자리 수를 구하시오.",
            "verified_answer": {"final": "108"},
            "check": lambda: min(x for x in range(100, 1000) if x % 36 == 0) == 108,
        },
        "PROB_194": {
            "original_text": "어떤 두 수의 최소공배수가 25일 때 두 수의 공배수 중에서 다섯 번째로 작은 수를 구하시오.",
            "verified_answer": {"final": "125"},
            "check": lambda: 25 * 5 == 125,
        },
        "PROB_195": {
            "original_text": "36과 60을 두 수의 곱으로 나타내어 최소공배수를 구하려고 합니다. □ 안에 알맞은 수를 써넣으시오.",
            "visual": {
                "component_id": "CMP_FILL_BLANK_EQ",
                "rows": [
                    "36 = 1 × □    36 = 2 × □    36 = 3 × □",
                    "60 = 1 × □    60 = 3 × □    60 = 5 × □",
                    "→ 최소공배수: □ × □ × □ = □",
                ],
            },
            "verified_answer": {"final": "36, 18, 12 / 60, 20, 12 / 12×3×5=180"},
            "check": lambda: lcm(36, 60) == 180 and 12 * 3 * 5 == 180,
        },
        "PROB_196": {
            "original_text": "30과 45를 여러 수의 곱으로 나타내어 최소공배수를 구하려고 합니다. □ 안에 1이 아닌 알맞은 수를 써넣으시오.",
            "visual": {
                "component_id": "CMP_FILL_BLANK_EQ",
                "rows": [
                    "30 = □ × □ × □ ,  45 = □ × □ × □",
                    "→ 최소공배수: □ × □ × □ × □ = □",
                ],
            },
            "verified_answer": {"final": "2×3×5, 3×3×5 / 2×3×3×5=90"},
            "check": lambda: lcm(30, 45) == 90 and 2 * 3 * 3 * 5 == 90,
        },
        "PROB_197": {
            "original_text": "㉠과 ㉡을 1이 아닌 여러 수의 곱으로 나타낸 것입니다. ㉠과 ㉡의 최소공배수가 210일 때 ㉠과 ㉡에 알맞은 수를 차례로 쓰시오. (단, 같은 모양은 같은 수를 나타냅니다.)",
            "visual": {
                "component_id": "CMP_NUMBER_CARD",
                "style": "gray_round",
                "items": ["㉠ = ■ × 5 × ▲", "㉡ = ■ × 7 × ▲"],
            },
            "verified_answer": {"final": "30, 42"},
            "check": lambda: lcm(30, 42) == 210 and 30 // 5 == 42 // 7 == 6,
        },
        "PROB_198": {
            "original_text": "두 수의 최소공배수를 구하시오.",
            "visual": {
                "component_id": "CMP_LADDER_DIVISION",
                "box_style": "orange_corner",
                "steps": [{"divisor": "", "values": ["18", "24"], "note": ""}],
                "final_quotients": [],
                "highlight_mode": "none",
            },
            "verified_answer": {"final": "72"},
            "check": lambda: lcm(18, 24) == 72,
        },
        "PROB_199": {
            "original_text": "두 수의 최소공배수가 가장 작은 것을 찾아 기호를 쓰시오.",
            "visual": {
                "component_id": "CMP_CHOICE_BOX",
                "style": "green_pill",
                "choices": ["㉠ (24, 36)", "㉡ (18, 27)", "㉢ (20, 35)"],
            },
            "verified_answer": {"final": "㉡"},
            "check": lambda: min([(lcm(24, 36), "㉠"), (lcm(18, 27), "㉡"), (lcm(20, 35), "㉢")])[1] == "㉡",
        },
        "PROB_200": {
            "original_text": "두 수 ㉠과 ㉡의 최소공배수가 180일 때 ㉠과 ㉡에 알맞은 수의 합을 구하시오.",
            "visual": {
                "component_id": "CMP_LADDER_DIVISION",
                "box_style": "coral_round",
                "steps": [
                    {"divisor": "□", "values": ["㉠", "㉡"], "note": ""},
                    {"divisor": "5", "values": ["15", "20"], "note": ""},
                ],
                "final_quotients": ["3", "4"],
                "highlight_mode": "none",
            },
            "verified_answer": {"final": "105"},
            "check": lambda: (180 // (5 * 3 * 4)) * (15 + 20) == 105,
        },
        "PROB_201": {
            "original_text": "초콜릿 28개와 사탕 42개를 최대한 많은 친구들에게 남김없이 똑같이 나누어 주려고 합니다. 최대 몇 명에게 나누어 줄 수 있습니까?",
            "verified_answer": {"final": "14명"},
            "check": lambda: math.gcd(28, 42) == 14,
        },
        "PROB_202": {
            "original_text": "길이가 각각 45 cm, 60 cm인 두 리본을 똑같은 길이로 남김없이 자르려고 합니다. 한 도막의 길이를 최대한 길게 자르면 자른 리본의 한 도막의 길이는 몇 cm가 되는지 구하시오.",
            "verified_answer": {"final": "15 cm"},
            "check": lambda: math.gcd(45, 60) == 15,
        },
        "PROB_203": {
            "original_text": "가로가 48 cm, 세로가 36 cm인 직사각형 모양의 도화지를 크기가 같은 정사각형 모양으로 남는 부분 없이 자르려고 합니다. 자를 수 있는 가장 큰 정사각형의 한 변의 길이는 몇 cm입니까?",
            "verified_answer": {"final": "12 cm"},
            "check": lambda: math.gcd(48, 36) == 12,
        },
        "PROB_204": {
            "original_text": "빵집에서 소보로빵 30개와 단팥빵 45개를 최대한 많은 상자에 남김없이 똑같이 나누어 담으려고 합니다. 상자 한 개에 4000원씩 받고 판다면 판매 금액은 모두 얼마인지 풀이 과정을 쓰고, 답을 구하시오.",
            "visual": {
                "component_id": "CMP_STEPWISE_WRITING",
                "steps": [
                    {"step": "1단계", "prompt": "나누어 담을 상자 수 구하기", "lines": 3},
                    {"step": "2단계", "prompt": "판매 금액 구하기", "lines": 2},
                ],
            },
            "verified_answer": {"step1": "15상자", "step2": "4000 × 15 = 60000원", "final": "60000원"},
            "check": lambda: math.gcd(30, 45) * 4000 == 60000,
        },
        "PROB_205": {
            "original_text": "가로가 42 m, 세로가 30 m인 직사각형 모양의 꽃밭이 있습니다. 꽃밭의 가장자리를 따라 일정한 간격으로 화분을 놓으려고 합니다. 네 모퉁이에는 반드시 화분을 놓아야 하고, 화분은 가장 적게 사용하려고 할 때 필요한 화분은 모두 몇 개입니까?",
            "verified_answer": {"final": "24개"},
            "check": lambda: ((42 + 30) * 2) // math.gcd(42, 30) == 24,
        },
        "PROB_206": {
            "original_text": "어느 도서관에서 ㉮ 서가는 9일마다, ㉯ 서가는 6일마다 정리를 합니다. 오늘 두 서가를 동시에 정리하였다면 다음번에 두 서가를 동시에 정리하는 날은 며칠 후입니까?",
            "verified_answer": {"final": "18일 후"},
            "check": lambda: lcm(9, 6) == 18,
        },
        "PROB_207": {
            "original_text": "서연이와 현우가 공원 산책로를 일정한 빠르기로 달리고 있습니다. 서연이는 6분마다, 현우는 8분마다 산책로를 한 바퀴 돕니다. 두 사람이 오후 3시에 출발점에서 같은 방향으로 동시에 출발할 때 다음번에 두 사람이 출발점에서 만나는 시각은 오후 몇 시 몇 분입니까?",
            "verified_answer": {"final": "오후 3시 24분"},
            "check": lambda: lcm(6, 8) == 24,
        },
        "PROB_208": {
            "original_text": "가로가 18 cm, 세로가 12 cm인 직사각형 모양의 타일을 겹치지 않게 빈틈없이 늘어놓아 정사각형 모양을 만들려고 합니다. 만들 수 있는 가장 작은 정사각형의 한 변의 길이는 몇 cm입니까?",
            "verified_answer": {"final": "36 cm"},
            "check": lambda: lcm(18, 12) == 36,
        },
        "PROB_209": {
            "original_text": "리본의 한쪽 끝을 시작점으로 하여 12 cm마다 빨간색 스티커를 붙이고, 9 cm마다 초록색 스티커를 붙였습니다. 두 색깔의 스티커를 처음으로 같은 곳에 붙일 때까지 빨간색 스티커와 초록색 스티커를 각각 몇 개 붙였는지 구하시오. (단, 시작점에는 붙이지 않습니다.)",
            "answer_slot": {
                "type": "labeled_two_line",
                "labels": ["빨간색 스티커", "초록색 스티커"],
            },
            "verified_answer": {"빨간색 스티커": "3개", "초록색 스티커": "4개", "final": "빨간색 3개, 초록색 4개"},
            "check": lambda: lcm(12, 9) // 12 == 3 and lcm(12, 9) // 9 == 4,
        },
        "PROB_210": {
            "original_text": "하윤이는 3일마다, 도윤이는 4일마다 수영장에 갑니다. 두 사람이 5월 1일에 같이 수영장에 갔다면 5월 한 달 동안 두 사람은 수영장에 모두 몇 번 같이 가게 되는지 풀이 과정을 쓰고, 답을 구하시오.",
            "visual": {
                "component_id": "CMP_STEPWISE_WRITING",
                "steps": [
                    {"step": "1단계", "prompt": "5월 한 달 동안 두 사람이 같이 수영장에 가는 날 모두 구하기", "lines": 3},
                    {"step": "2단계", "prompt": "5월 한 달 동안 두 사람은 수영장에 모두 몇 번 같이 가게 되는지 구하기", "lines": 2},
                ],
            },
            "verified_answer": {"step1": "5월 1일, 13일, 25일", "step2": "3번", "final": "3번"},
            "check": lambda: list(range(1, 32, lcm(3, 4))) == [1, 13, 25],
        },
        "PROB_211": {
            "original_text": "48과 72를 어떤 수로 나누면 두 수 모두 나누어떨어집니다. 어떤 수 중에서 가장 큰 수를 구하시오.",
            "verified_answer": {"final": "24"},
            "check": lambda: math.gcd(48, 72) == 24,
        },
        "PROB_212": {
            "original_text": "36과 60을 어떤 수로 나누면 두 수 모두 나누어떨어집니다. 어떤 수가 될 수 있는 수 중에서 1보다 큰 수는 모두 몇 개인지 풀이 과정을 쓰고, 답을 구하시오.",
            "verified_answer": {"step1": "1, 2, 3, 4, 6, 12", "step2": "5개", "final": "5개"},
            "check": lambda: len([d for d in range(2, math.gcd(36, 60) + 1) if math.gcd(36, 60) % d == 0]) == 5,
        },
        "PROB_213": {
            "original_text": "㉠에 알맞은 수를 구하시오.",
            "visual": {
                "component_id": "CMP_NUMBER_CARD",
                "style": "coral_round",
                "items": ["21 ÷ ㉠ = ■ … 3", "30 ÷ ㉠ = ▲ … 3"],
            },
            "verified_answer": {"final": "9"},
            "check": lambda: [d for d in range(4, math.gcd(21 - 3, 30 - 3) + 1) if math.gcd(18, 27) % d == 0] == [9],
        },
        "PROB_214": {
            "original_text": "어떤 수로 44를 나누면 나머지가 4이고, 65를 나누면 나머지가 5입니다. 어떤 수가 될 수 있는 수를 모두 구하시오.",
            "verified_answer": {"final": "10, 20"},
            "check": lambda: [d for d in range(6, math.gcd(44 - 4, 65 - 5) + 1) if math.gcd(40, 60) % d == 0] == [10, 20],
        },
        "PROB_215": {
            "original_text": "9로 나누어도, 15로 나누어도 나누어떨어지는 어떤 수가 있습니다. 어떤 수 중에서 가장 작은 수를 구하시오.",
            "verified_answer": {"final": "45"},
            "check": lambda: lcm(9, 15) == 45,
        },
        "PROB_216": {
            "original_text": "다음 조건을 모두 만족하는 수를 구하시오.",
            "visual": {
                "component_id": "CMP_RULE_COND_BOX",
                "label": "조건",
                "items": [
                    "150보다 크고 200보다 작은 수입니다.",
                    "6으로 나누어도, 14로 나누어도 나누어떨어집니다.",
                ],
            },
            "verified_answer": {"final": "168"},
            "check": lambda: [x for x in range(151, 200) if x % lcm(6, 14) == 0] == [168],
        },
        "PROB_217": {
            "original_text": "12로 나누어도, 16으로 나누어도 나머지가 3인 어떤 수가 있습니다. 어떤 수 중에서 가장 작은 두 자리 수를 구하시오.",
            "visual": {
                "component_id": "CMP_CHOICE_BOX",
                "style": "subquestions_with_choice",
                "subquestions": [
                    {
                        "no": "(1)",
                        "text": "알맞은 말에 ○표 하시오.",
                        "choice_box": "어떤 수에서 3을 뺀 수는 12와 16의 [ 공약수 , 공배수 ]입니다.",
                    },
                    {"no": "(2)", "text": "12와 16의 공배수 중에서 가장 작은 수를 구하시오."},
                    {"no": "(3)", "text": "어떤 수 중에서 가장 작은 수를 구하시오."},
                ],
            },
            "verified_answer": {"(1)": "공배수", "(2)": "48", "(3)": "51", "final": "(1) 공배수, (2) 48, (3) 51"},
            "check": lambda: lcm(12, 16) == 48 and lcm(12, 16) + 3 == 51,
        },
        "PROB_218": {
            "original_text": "어떤 수를 8로 나누면 나머지가 7이고, 9로 나누면 나머지가 8입니다. 어떤 수 중에서 가장 작은 수를 구하시오.",
            "verified_answer": {"final": "71"},
            "check": lambda: lcm(8, 9) - 1 == 71,
        },
        "PROB_219": {
            "original_text": "어떤 수와 36의 최대공약수는 12이고 최소공배수는 180입니다. 어떤 수를 구하시오.",
            "verified_answer": {"final": "60"},
            "check": lambda: (12 * 180) // 36 == 60 and math.gcd(60, 36) == 12 and lcm(60, 36) == 180,
        },
        "PROB_220": {
            "original_text": "최대공약수는 18이고 최소공배수는 108인 두 수가 있습니다. 두 수 중 한 수가 36일 때 다른 한 수를 구하시오.",
            "verified_answer": {"final": "54"},
            "check": lambda: (18 * 108) // 36 == 54 and math.gcd(36, 54) == 18 and lcm(36, 54) == 108,
        },
        "PROB_221": {
            "original_text": "최대공약수가 12이고 최소공배수가 144인 두 수를 각각 구하시오. (단, 두 수는 모두 두 자리 수입니다.)",
            "verified_answer": {"final": "36, 48"},
            "check": lambda: math.gcd(36, 48) == 12 and lcm(36, 48) == 144,
        },
    }


def main():
    master_path = os.path.join(BASE_DIR, "data/original/original_textbook_master.json")
    with open(master_path, "r", encoding="utf-8") as f:
        orig = json.load(f)

    new_ed = copy.deepcopy(orig)
    new_ed["book_id"] = "SSEN_ELEM_MATH_5_1_NEW_EDITION_V2"
    new_ed["book_title"] = "쎈 초등수학 5-1 (출제경향 동일 신규 판본)"

    reps = build_39_replacements()
    assert len(reps) == 39, f"Expected 39 replacements, got {len(reps)}"

    verified = 0
    for page in new_ed["pages"]:
        for blk in page["blocks"]:
            bid = blk["block_id"]
            if bid in reps:
                spec = dict(reps[bid])
                check_fn = spec.pop("check")
                assert check_fn(), f"Math check FAILED for {bid}"
                blk.update(spec)
                blk["is_regenerated"] = True
                verified += 1

    assert verified == 39, f"Expected 39 replaced problems, got {verified}"

    out_path = os.path.join(BASE_DIR, "data/generated/new_edition_p49_55.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(new_ed, f, ensure_ascii=False, indent=2)

    print(f"ALL {verified}/39 new trend-matched problems generated & mathematically verified!")


if __name__ == "__main__":
    main()
