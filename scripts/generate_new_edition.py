import copy
import json
import math
import os

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"


def lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b)


def main():
    master_path = os.path.join(BASE_DIR, "data/original/original_textbook_master.json")
    with open(master_path, "r", encoding="utf-8") as f:
        orig = json.load(f)

    new_ed = copy.deepcopy(orig)
    new_ed["book_id"] = "SSEN_ELEM_MATH_5_1_REMIX_V1"
    new_ed["book_title"] = "쎈 초등수학 5-1 (AI 신규 판본 데모)"

    # Replace representative pages/problems across all 3 type color categories
    # (Page 049 basic_green, Page 051 ladder/factorization, Page 052 literacy_purple + descriptive, Page 054 focus_orange)
    replacements = {
        "PROB_183": {
            "original_text": "빈칸에 가장 작은 수부터 써넣고, 3과 6의 공배수를 가장 작은 수부터 차례로 3개 쓰시오.",
            "visual": {
                "component_id": "CMP_MULTIPLE_TABLE",
                "rows": [
                    {"header": "3의 배수", "cells": ["", "", "", "", "", "", "..."]},
                    {"header": "6의 배수", "cells": ["", "", "", "", "", "", "..."]},
                ],
            },
            "verified_answer": {"final": ", ".join(str(lcm(3, 6) * i) for i in range(1, 4))},
        },
        "PROB_184": {
            "original_text": "8과 6의 공배수를 가장 작은 수부터 차례로 3개 쓰시오.",
            "verified_answer": {"final": ", ".join(str(lcm(8, 6) * i) for i in range(1, 4))},
        },
        "PROB_185": {
            "original_text": "20부터 70까지의 수 중에서 4와 6의 공배수는 모두 몇 개인지 구하시오.",
            "verified_answer": {
                "final": f"{len([x for x in range(20, 71) if x % lcm(4, 6) == 0])}개",
                "values": [x for x in range(20, 71) if x % lcm(4, 6) == 0],
            },
        },
        "PROB_186": {
            "original_text": "12와 18의 공배수 중에서 100보다 작은 수를 모두 구하시오.",
            "verified_answer": {
                "final": ", ".join(str(x) for x in range(1, 100) if x % lcm(12, 18) == 0)
            },
        },
        "PROB_187": {
            "original_text": "20과 15의 공배수 중에서 가장 작은 세 자리 수를 구하시오.",
            "verified_answer": {
                "final": str(min(x for x in range(100, 1000) if x % lcm(20, 15) == 0))
            },
        },
        "PROB_188": {
            "original_text": "두 수의 공배수를 가장 작은 수부터 차례로 3개 쓰고, 최소공배수를 구하시오.",
            "visual": {
                "component_id": "CMP_NUMBER_CARD",
                "style": "green_dashed",
                "items": ["12", "18"],
            },
            "verified_answer": {
                "공배수": ", ".join(str(lcm(12, 18) * i) for i in range(1, 4)),
                "최소공배수": str(lcm(12, 18)),
            },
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
            "verified_answer": {"final": str(lcm(18, 24))},
        },
        "PROB_201": {
            "original_text": "초콜릿 28개와 사탕 42개를 최대한 많은 친구들에게 남김없이 똑같이 나누어 주려고 합니다. 최대 몇 명에게 나누어 줄 수 있습니까?",
            "verified_answer": {"final": f"{math.gcd(28, 42)}명"},
        },
        "PROB_202": {
            "original_text": "길이가 각각 45 cm, 60 cm인 두 리본을 똑같은 길이로 남김없이 자르려고 합니다. 한 도막의 길이를 최대한 길게 자르면 자른 리본의 한 도막의 길이는 몇 cm가 되는지 구하시오.",
            "verified_answer": {"final": f"{math.gcd(45, 60)} cm"},
        },
        "PROB_203": {
            "original_text": "가로가 48 cm, 세로가 36 cm인 직사각형 모양의 도화지를 크기가 같은 정사각형 모양으로 남는 부분 없이 자르려고 합니다. 자를 수 있는 가장 큰 정사각형의 한 변의 길이는 몇 cm입니까?",
            "verified_answer": {"final": f"{math.gcd(48, 36)} cm"},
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
            "verified_answer": {
                "step1": f"30과 45의 최대공약수는 {math.gcd(30, 45)}이므로 {math.gcd(30, 45)}상자",
                "step2": f"4000 × {math.gcd(30, 45)} = {4000 * math.gcd(30, 45)}원",
                "final": f"{4000 * math.gcd(30, 45)}원",
            },
        },
        "PROB_205": {
            "original_text": "가로가 42 m, 세로가 30 m인 직사각형 모양의 꽃밭이 있습니다. 꽃밭의 가장자리를 따라 일정한 간격으로 화분을 놓으려고 합니다. 네 모퉁이에는 반드시 화분을 놓아야 하고, 화분은 가장 적게 사용하려고 할 때 필요한 화분은 모두 몇 개입니까?",
            "verified_answer": {
                "final": f"{((42 + 30) * 2) // math.gcd(42, 30)}개",
                "interval_m": math.gcd(42, 30),
            },
        },
        "PROB_211": {
            "original_text": "48과 72를 어떤 수로 나누면 두 수 모두 나누어떨어집니다. 어떤 수 중에서 가장 큰 수를 구하시오.",
            "verified_answer": {"final": str(math.gcd(48, 72))},
        },
        "PROB_215": {
            "original_text": "9로 나누어도, 15로 나누어도 나누어떨어지는 어떤 수가 있습니다. 어떤 수 중에서 가장 작은 수를 구하시오.",
            "verified_answer": {"final": str(lcm(9, 15))},
        },
        "PROB_219": {
            "original_text": "어떤 수와 36의 최대공약수는 12이고 최소공배수는 180입니다. 어떤 수를 구하시오.",
            "verified_answer": {"final": str((12 * 180) // 36)},
        },
    }

    replaced_count = 0
    for page in new_ed["pages"]:
        for blk in page["blocks"]:
            bid = blk["block_id"]
            if bid in replacements:
                blk.update(replacements[bid])
                blk["is_regenerated"] = True
                replaced_count += 1
            else:
                blk["is_regenerated"] = False

    out_path = os.path.join(BASE_DIR, "data/generated/new_edition_p49_55.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(new_ed, f, ensure_ascii=False, indent=2)

    print(f"Generated new edition with {replaced_count} mathematically verified replacement problems.")


if __name__ == "__main__":
    main()
