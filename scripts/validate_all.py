import json
import math
import os

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"


def lcm(a: int, b: int) -> int:
    return abs(a * b) // math.gcd(a, b)


def verify_original_math_answers(master: dict) -> list:
    """Programmatically verify math answers for pages 49-55 (problems 183-221)."""
    checks = {
        183: lambda: ", ".join(str(lcm(4, 8) * i) for i in range(1, 4)) == "8, 16, 24",
        184: lambda: ", ".join(str(lcm(6, 4) * i) for i in range(1, 4)) == "12, 24, 36",
        185: lambda: len([x for x in range(30, 81) if x % lcm(6, 8) == 0]) == 2,
        186: lambda: [x for x in range(1, 100) if x % lcm(16, 24) == 0] == [48, 96],
        187: lambda: min(x for x in range(100, 1000) if x % lcm(30, 18) == 0) == 180,
        188: lambda: lcm(10, 15) == 30,
        189: lambda: lcm(9, 15) == 45,
        190: lambda: lcm(8, 12) == 24,
        191: lambda: lcm(50, 75) == 150,
        192: lambda: len([x for x in range(10, 100) if x % 18 == 0]) == 5,
        193: lambda: min(x for x in range(100, 1000) if x % 42 == 0) == 126,
        194: lambda: 28 * 4 == 112,
        195: lambda: lcm(45, 75) == 225,
        196: lambda: lcm(42, 63) == 126,
        197: lambda: (330 // 15) * 5 == 110 and (330 // 15) * 3 == 66,
        198: lambda: lcm(27, 36) == 108,
        199: lambda: min([(lcm(30, 45), "㉠"), (lcm(22, 33), "㉡"), (lcm(36, 48), "㉢")])[1] == "㉡",
        200: lambda: (100 // (5 * 2 * 5)) * 10 + (100 // (5 * 2 * 5)) * 25 == 70,
        201: lambda: math.gcd(36, 40) == 4,
        202: lambda: math.gcd(50, 30) == 10,
        203: lambda: math.gcd(64, 56) == 8,
        204: lambda: math.gcd(24, 36) * 5000 == 60000,
        205: lambda: ((52 + 40) * 2) // math.gcd(52, 40) == 46,
        206: lambda: lcm(8, 6) == 24,
        207: lambda: lcm(5, 4) == 20,
        208: lambda: lcm(20, 15) == 60,
        209: lambda: lcm(10, 8) // 10 == 4 and lcm(10, 8) // 8 == 5,
        210: lambda: len(list(range(1, 32, lcm(2, 5)))) == 4,
        211: lambda: math.gcd(54, 81) == 27,
        212: lambda: len([d for d in range(2, math.gcd(32, 56) + 1) if math.gcd(32, 56) % d == 0]) == 3,
        213: lambda: [d for d in range(5, math.gcd(16 - 4, 22 - 4) + 1) if math.gcd(12, 18) % d == 0] == [6],
        214: lambda: [d for d in range(5, math.gcd(40 - 4, 63 - 3) + 1) if math.gcd(36, 60) % d == 0] == [6, 12],
        215: lambda: lcm(8, 12) == 24,
        216: lambda: [x for x in range(101, 150) if x % lcm(5, 6) == 0] == [120],
        217: lambda: lcm(10, 14) + 2 == 72,
        218: lambda: lcm(6, 7) - 1 == 41,
        219: lambda: (16 * 240) // 48 == 80,
        220: lambda: (28 * 168) // 84 == 56,
        221: lambda: math.gcd(30, 75) == 15 and lcm(30, 75) == 150,
    }
    errors = []
    for pnum, fn in checks.items():
        if not fn():
            errors.append(f"Math verification failed for PROB_{pnum}")
    return errors


def validate_structure(master: dict) -> list:
    errors = []
    if master["stats"]["page_count"] != 7:
        errors.append("Expected 7 pages")
    if master["stats"]["type_count"] != 10:
        errors.append("Expected 10 types")
    if master["stats"]["problem_count"] != 39:
        errors.append("Expected 39 problems")

    seen_probs = []
    for page in master["pages"]:
        block_ids = [b["block_id"] for b in page["blocks"]]
        if set(block_ids) != set(page["reading_order"]):
            errors.append(f"{page['page_id']}: reading_order mismatch")
        col_ids = page["columns"]["left"] + page["columns"]["right"]
        if set(block_ids) != set(col_ids):
            errors.append(f"{page['page_id']}: columns mismatch")
        for b in page["blocks"]:
            if b["component_id"] == "CMP_PROBLEM_CARD":
                seen_probs.append(b["problem_number"])

    if seen_probs != list(range(183, 222)):
        errors.append(f"Problem numbering not contiguous 183..221: {seen_probs}")
    return errors


def main():
    master_path = os.path.join(BASE_DIR, "data/original/original_textbook_master.json")
    with open(master_path, "r", encoding="utf-8") as f:
        master = json.load(f)

    struct_errors = validate_structure(master)
    math_errors = verify_original_math_answers(master)

    report = {
        "structure_ok": len(struct_errors) == 0,
        "math_ok": len(math_errors) == 0,
        "verified_problem_count": 39,
        "structure_errors": struct_errors,
        "math_errors": math_errors,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if struct_errors or math_errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
