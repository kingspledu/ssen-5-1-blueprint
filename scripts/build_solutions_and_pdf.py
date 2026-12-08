import html
import json
import os
import subprocess

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

SOLUTIONS = {
    183: {
        "answer": "표: 3, 6, 9, 12, 15, 18 / 6, 12, 18, 24, 30, 36 · 공배수: 6, 12, 18",
        "steps": [
            "• 3의 배수: 3, 6, 9, 12, 15, 18, …",
            "• 6의 배수: 6, 12, 18, 24, 30, 36, …",
            "따라서 3과 6의 공배수를 가장 작은 수부터 차례로 3개 쓰면 6, 12, 18입니다.",
        ],
    },
    184: {
        "answer": "24, 48, 72",
        "steps": [
            "• 8의 배수: 8, 16, 24, 32, 40, 48, 56, 64, 72, …",
            "• 6의 배수: 6, 12, 18, 24, 30, 36, 42, 48, 54, 60, 66, 72, …",
            "따라서 8과 6의 공배수를 가장 작은 수부터 차례로 3개 쓰면 24, 48, 72입니다.",
        ],
    },
    185: {
        "answer": "4개",
        "steps": [
            "4와 6의 최소공배수는 12이므로 4와 6의 공배수는 12의 배수입니다.",
            "12의 배수: 12, 24, 36, 48, 60, 72, …",
            "이 중에서 20부터 70까지의 수는 24, 36, 48, 60으로 모두 4개입니다.",
        ],
    },
    186: {
        "answer": "36, 72",
        "steps": [
            "12와 18의 최소공배수는 36이므로 12와 18의 공배수는 36의 배수입니다.",
            "36의 배수: 36, 72, 108, …",
            "따라서 100보다 작은 공배수는 36, 72입니다.",
        ],
    },
    187: {
        "answer": "120",
        "steps": [
            "20과 15의 최소공배수는 60이므로 20과 15의 공배수는 60의 배수입니다.",
            "60의 배수: 60, 120, 180, …",
            "따라서 공배수 중에서 가장 작은 세 자리 수는 120입니다.",
        ],
    },
    188: {
        "answer": "공배수: 48, 96, 144 / 최소공배수: 48",
        "steps": [
            "• 12의 배수: 12, 24, 36, 48, 60, 72, 84, 96, …",
            "• 16의 배수: 16, 32, 48, 64, 80, 96, …",
            "따라서 공배수 3개는 48, 96, 144이고, 최소공배수는 48입니다.",
        ],
    },
    189: {
        "answer": "42",
        "steps": [
            "14와 21의 공배수 중에서 가장 작은 수는 두 수의 최소공배수입니다.",
            "14 = 7 × 2, 21 = 7 × 3이므로 최소공배수는 7 × 2 × 3 = 42입니다.",
        ],
    },
    190: {
        "answer": "18",
        "steps": [
            "만세를 부르면서 동시에 고개를 끄덕여야 하는 수는 6의 배수이면서 9의 배수, 즉 6과 9의 공배수입니다.",
            "처음으로 나오는 수는 6과 9의 최소공배수이므로 18입니다.",
        ],
    },
    191: {
        "answer": "공배수: 120, 240 / 최소공배수의 배수: 120, 240 / 관계: 같습니다.",
        "steps": [
            "40과 60의 최소공배수는 120입니다.",
            "• 40과 60의 공배수: 120, 240, …",
            "• 최소공배수인 120의 배수: 120, 240, …",
            "➜ 두 수의 공배수는 두 수의 최소공배수의 배수와 같습니다.",
        ],
    },
    192: {
        "answer": "4개",
        "steps": [
            "두 수의 공배수는 최소공배수인 24의 배수와 같습니다.",
            "24의 배수 중에서 두 자리 수는 24, 48, 72, 96으로 모두 4개입니다.",
        ],
    },
    193: {
        "answer": "108",
        "steps": [
            "두 수의 공배수는 최소공배수인 36의 배수와 같습니다.",
            "36의 배수: 36, 72, 108, 144, …",
            "따라서 가장 작은 세 자리 수는 108입니다.",
        ],
    },
    194: {
        "answer": "125",
        "steps": [
            "두 수의 공배수는 최소공배수인 25의 배수와 같습니다.",
            "네 번째보다 하나 더 큰 다섯 번째로 작은 수는 25 × 5 = 125입니다.",
        ],
    },
    195: {
        "answer": "36, 18, 12 / 60, 20, 12 / 12, 3, 5, 180",
        "steps": [
            "• 36 = 1 × 36, 36 = 2 × 18, 36 = 3 × 12",
            "• 60 = 1 × 60, 60 = 3 × 20, 60 = 5 × 12",
            "공통인 가장 큰 약수 12를 이용하면 36 = 3 × 12, 60 = 5 × 12이므로 최소공배수는 12 × 3 × 5 = 180입니다.",
        ],
    },
    196: {
        "answer": "2, 3, 5 / 3, 3, 5 / 2, 3, 3, 5, 90",
        "steps": [
            "• 30 = 2 × 3 × 5, 45 = 3 × 3 × 5",
            "공통으로 들어 있는 3 × 5에 남은 2와 3을 모두 곱하면 최소공배수는 2 × 3 × 3 × 5 = 90입니다.",
        ],
    },
    197: {
        "answer": "30, 42",
        "steps": [
            "㉠ = ■ × 5 × ▲, ㉡ = ■ × 7 × ▲에서 공통부분은 ■ × ▲입니다.",
            "최소공배수는 (■ × ▲) × 5 × 7 = (■ × ▲) × 35 = 210이므로 ■ × ▲ = 210 ÷ 35 = 6입니다.",
            "따라서 ㉠ = 6 × 5 = 30, ㉡ = 6 × 7 = 42입니다.",
        ],
    },
    198: {
        "answer": "72",
        "steps": [
            "18과 24를 공약수 2로 나누면 9와 12, 다시 3으로 나누면 3과 4입니다.",
            "따라서 최소공배수는 2 × 3 × 3 × 4 = 72입니다.",
        ],
    },
    199: {
        "answer": "㉡",
        "steps": [
            "• ㉠ 24와 36의 최소공배수: 12 × 2 × 3 = 72",
            "• ㉡ 18과 27의 최소공배수: 9 × 2 × 3 = 54",
            "• ㉢ 20과 35의 최소공배수: 5 × 4 × 7 = 140",
            "54 < 72 < 140이므로 최소공배수가 가장 작은 것은 ㉡입니다.",
        ],
    },
    200: {
        "answer": "105",
        "steps": [
            "최소공배수가 180이므로 □ × 5 × 3 × 4 = 180, □ × 60 = 180에서 □ = 3입니다.",
            "따라서 ㉠ = 3 × 15 = 45, ㉡ = 3 × 20 = 60입니다.",
            "구하는 두 수의 합은 45 + 60 = 105입니다.",
        ],
    },
    201: {
        "answer": "14명",
        "steps": [
            "최대한 많은 친구들에게 남김없이 똑같이 나누어 주려면 28과 42의 최대공약수를 구해야 합니다.",
            "28 = 14 × 2, 42 = 14 × 3이므로 최대공약수는 14입니다. 따라서 최대 14명에게 나누어 줄 수 있습니다.",
        ],
    },
    202: {
        "answer": "15 cm",
        "steps": [
            "두 리본을 남김없이 똑같은 길이로 최대한 길게 자르려면 45와 60의 최대공약수를 구해야 합니다.",
            "45 = 15 × 3, 60 = 15 × 4이므로 한 도막의 길이는 15 cm입니다.",
        ],
    },
    203: {
        "answer": "12 cm",
        "steps": [
            "자를 수 있는 가장 큰 정사각형의 한 변의 길이는 48과 36의 최대공약수입니다.",
            "48 = 12 × 4, 36 = 12 × 3이므로 가장 큰 정사각형의 한 변의 길이는 12 cm입니다.",
        ],
    },
    204: {
        "answer": "60000원",
        "rubric": "1단계(50%): 30과 45의 최대공약수 15상자 구하기 / 2단계(50%): 4000 × 15 = 60000원 구하기",
        "steps": [
            "[1단계] 나누어 담을 수 있는 최대 상자 수는 30과 45의 최대공약수입니다. 30 = 15 × 2, 45 = 15 × 3이므로 최대 15상자에 담을 수 있습니다.",
            "[2단계] 상자 한 개에 4000원이므로 전체 판매 금액은 4000 × 15 = 60000(원)입니다.",
        ],
    },
    205: {
        "answer": "24개",
        "steps": [
            "화분을 가장 적게 사용하려면 화분 사이의 간격이 가장 넓어야 하므로 42와 30의 최대공약수를 구합니다.",
            "42와 30의 최대공약수는 6이므로 6 m 간격으로 화분을 놓습니다.",
            "꽃밭의 둘레는 (42 + 30) × 2 = 144 (m)이므로 필요한 화분은 144 ÷ 6 = 24(개)입니다.",
        ],
    },
    206: {
        "answer": "18일 후",
        "steps": [
            "다음번에 두 서가를 동시에 정리하는 날은 9와 6의 최소공배수만큼 지난 뒤입니다.",
            "9와 6의 최소공배수는 18이므로 18일 후입니다.",
        ],
    },
    207: {
        "answer": "오후 3시 24분",
        "steps": [
            "두 사람이 출발점에서 다시 만나는 데 걸리는 시간은 6과 8의 최소공배수입니다.",
            "6과 8의 최소공배수는 24이므로 24분 후에 다시 만납니다.",
            "오후 3시에서 24분 후는 오후 3시 24분입니다.",
        ],
    },
    208: {
        "answer": "36 cm",
        "steps": [
            "만들 수 있는 가장 작은 정사각형의 한 변의 길이는 18과 12의 최소공배수입니다.",
            "18 = 6 × 3, 12 = 6 × 2이므로 최소공배수는 6 × 3 × 2 = 36 (cm)입니다.",
        ],
    },
    209: {
        "answer": "빨간색 스티커: 3개 / 초록색 스티커: 4개",
        "steps": [
            "두 스티커를 처음으로 같은 곳에 붙이는 지점은 시작점에서 12와 9의 최소공배수인 36 cm 떨어진 곳입니다.",
            "• 빨간색 스티커: 36 ÷ 12 = 3(개)",
            "• 초록색 스티커: 36 ÷ 9 = 4(개)",
        ],
    },
    210: {
        "answer": "3번",
        "rubric": "1단계(60%): 최소공배수 12일 및 5월 1, 13, 25일 구하기 / 2단계(40%): 총 3번 구하기",
        "steps": [
            "[1단계] 3과 4의 최소공배수는 12이므로 두 사람은 12일마다 같이 수영장에 갑니다. 5월은 31일까지이므로 같이 가는 날은 5월 1일, 13일, 25일입니다.",
            "[2단계] 따라서 5월 한 달 동안 두 사람은 수영장에 모두 3번 같이 가게 됩니다.",
        ],
    },
    211: {
        "answer": "24",
        "steps": [
            "48과 72를 모두 나누어떨어지게 하는 수는 48과 72의 공약수입니다.",
            "이 중에서 가장 큰 수는 48과 72의 최대공약수이므로 24입니다.",
        ],
    },
    212: {
        "answer": "5개",
        "rubric": "1단계(60%): 36과 60의 공약수 1, 2, 3, 4, 6, 12 모두 구하기 / 2단계(40%): 1보다 큰 수 5개 구하기",
        "steps": [
            "[1단계] 어떤 수가 될 수 있는 수는 36과 60의 공약수입니다. 두 수의 최대공약수는 12이므로 공약수는 12의 약수인 1, 2, 3, 4, 6, 12입니다.",
            "[2단계] 이 중에서 1보다 큰 수는 2, 3, 4, 6, 12로 모두 5개입니다.",
        ],
    },
    213: {
        "answer": "9",
        "steps": [
            "나머지가 3이므로 21 - 3 = 18과 30 - 3 = 27은 ㉠으로 나누어떨어집니다.",
            "18과 27의 공약수는 1, 3, 9이고, 나누는 수 ㉠은 나머지 3보다 커야 하므로 ㉠ = 9입니다.",
        ],
    },
    214: {
        "answer": "10, 20",
        "steps": [
            "44 - 4 = 40과 65 - 5 = 60은 어떤 수로 나누어떨어집니다.",
            "40과 60의 최대공약수는 20이므로 공약수는 1, 2, 4, 5, 10, 20입니다.",
            "나누는 수는 나머지 4와 5보다 커야 하므로 5보다 큰 수인 10, 20입니다.",
        ],
    },
    215: {
        "answer": "45",
        "steps": [
            "9로 나누어도, 15로 나누어도 나누어떨어지는 수는 9와 15의 공배수입니다.",
            "이 중에서 가장 작은 수는 9와 15의 최소공배수이므로 45입니다.",
        ],
    },
    216: {
        "answer": "168",
        "steps": [
            "6과 14의 최소공배수는 42이므로 6과 14로 모두 나누어떨어지는 수는 42의 배수입니다.",
            "42의 배수: 42, 84, 126, 168, 210, …",
            "이 중에서 150보다 크고 200보다 작은 수는 168입니다.",
        ],
    },
    217: {
        "answer": "(1) 공배수  (2) 48  (3) 51",
        "steps": [
            "(1) 어떤 수에서 3을 뺀 수는 12와 16으로 모두 나누어떨어지므로 12와 16의 공배수입니다.",
            "(2) 12와 16의 최소공배수는 48입니다.",
            "(3) 따라서 구하는 가장 작은 어떤 수는 48 + 3 = 51입니다.",
        ],
    },
    218: {
        "answer": "71",
        "steps": [
            "8로 나누면 나머지가 7(1 부족), 9로 나누면 나머지가 8(1 부족)이므로 어떤 수에 1을 더한 수는 8과 9의 공배수입니다.",
            "8과 9의 최소공배수는 72이므로 가장 작은 어떤 수는 72 - 1 = 71입니다.",
        ],
    },
    219: {
        "answer": "60",
        "steps": [
            "두 수의 곱은 (최대공약수) × (최소공배수)와 같습니다.",
            "(어떤 수) × 36 = 12 × 180 = 2160이므로 (어떤 수) = 2160 ÷ 36 = 60입니다.",
        ],
    },
    220: {
        "answer": "54",
        "steps": [
            "36 × (다른 한 수) = 18 × 108 = 1944이므로 (다른 한 수) = 1944 ÷ 36 = 54입니다.",
        ],
    },
    221: {
        "answer": "36, 48",
        "steps": [
            "최대공약수가 12이므로 두 수를 12 × ㉠, 12 × ㉡ (㉠, ㉡은 공약수가 1뿐인 자연수)이라고 하면 최소공배수는 12 × ㉠ × ㉡ = 144입니다.",
            "따라서 ㉠ × ㉡ = 144 ÷ 12 = 12이고, 공약수가 1뿐인 두 수의 쌍은 (1, 12)와 (3, 4)입니다.",
            "• (1, 12)일 때: 12와 144 (144는 세 자리 수이므로 제외)",
            "• (3, 4)일 때: 12 × 3 = 36, 12 × 4 = 48 (모두 두 자리 수)",
            "따라서 구하는 두 수는 36, 48입니다.",
        ],
    },
}


def esc(s: str) -> str:
    return html.escape(str(s))


def build_combined_answers_html(data: dict) -> str:
    # Part 1: Compact 3-column Quick Answer Table (fits cleanly on page 1)
    probs = []
    for p in data["pages"]:
        for b in p["blocks"]:
            if b["component_id"] == "CMP_PROBLEM_CARD":
                pnum = b["problem_number"]
                probs.append((p["page_number"], b, SOLUTIONS[pnum]))

    rows_per_col = 13  # 39 / 3 = 13 exact!
    quick_cols = []
    for c in range(3):
        chunk = probs[c * rows_per_col : (c + 1) * rows_per_col]
        trs = "".join(
            f"<tr><td class='q-num'>{b['problem_number']}</td>"
            f"<td class='q-pg'>{pg}쪽</td>"
            f"<td class='q-ans'>{esc(b['verified_answer'].get('final', sol['answer']))}</td></tr>"
            for pg, b, sol in chunk
        )
        quick_cols.append(f"<table class='quick-tbl'><thead><tr><th>번호</th><th>쪽</th><th>빠른 정답</th></tr></thead><tbody>{trs}</tbody></table>")

    # Part 2: Detailed Solutions grouped by Page & Type
    sol_blocks = []
    current_page = None
    for pg, b, sol in probs:
        if pg != current_page:
            current_page = pg
            sol_blocks.append(f"<div class='sol-page-divider'>본책 {pg:03d}쪽</div>")
        diff = b["difficulty"]
        diff_cls = {"B-": "bm", "B0": "b0", "B+": "bp"}[diff]
        tags = "".join(
            f"<span class='sol-tag'>{'대표' if t == '대표 문제' else t}</span>"
            for t in b.get("tags", [])
        )
        steps_html = "".join(f"<div class='sol-step'>{esc(st)}</div>" for st in sol["steps"])
        rubric_html = f"<div class='sol-rubric'><strong>채점 기준</strong> {esc(sol['rubric'])}</div>" if sol.get("rubric") else ""
        sol_blocks.append(f"""
        <article class='sol-item'>
          <div class='sol-head'>
            <span class='diff-badge {diff_cls}'>{esc(diff)}</span>
            <span class='sol-num'>{b['problem_number']}</span>
            {tags}
            <span class='sol-ans-pill'>답 {esc(sol['answer'])}</span>
          </div>
          <div class='sol-body'>
            {steps_html}
            {rubric_html}
          </div>
        </article>
        """)

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<title>쎈 초등수학 5-1 신규 판본 (49~55쪽) — 정답 및 풀이</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&display=swap" rel="stylesheet" />
<style>
  @page {{ size: 217.77mm 296.69mm; margin: 13mm 14mm 14mm 14mm; }}
  * {{ box-sizing: border-box; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }}
  body {{ margin: 0; font-family: 'Noto Sans KR', sans-serif; color: #222; background: #fff; }}

  .banner {{
    background: linear-gradient(135deg, #2f7d4a, #4e9a47); color: #fff;
    padding: 4.5mm 6mm; border-radius: 3mm; margin-bottom: 5mm;
    display: flex; justify-content: space-between; align-items: center;
  }}
  .banner h1 {{ margin: 0; font-size: 15pt; font-weight: 800; }}
  .banner p {{ margin: 1mm 0 0; font-size: 8.5pt; opacity: 0.92; }}
  .banner .pill {{ background: rgba(255,255,255,0.2); padding: 1.5mm 3.5mm; border-radius: 99px; font-size: 8.5pt; font-weight: 700; }}

  .sec-title {{
    font-size: 11.5pt; font-weight: 800; color: #1f5c3a;
    border-left: 1.4mm solid #4e9a47; padding-left: 2.5mm; margin: 0 0 3.5mm;
  }}

  /* Page 1: Quick Answers */
  .quick-page {{ page-break-after: always; break-after: page; }}
  .quick-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 3.5mm; }}
  .quick-tbl {{ width: 100%; border-collapse: collapse; font-size: 8pt; }}
  .quick-tbl th {{ background: #e8f3ea; color: #1f5c3a; font-weight: 800; padding: 1.6mm 1.5mm; border: 0.25mm solid #b7d2bc; }}
  .quick-tbl td {{ padding: 1.5mm 1.5mm; border: 0.25mm solid #d5dce0; vertical-align: middle; }}
  .quick-tbl tr:nth-child(even) {{ background: #f9fbfa; }}
  .q-num {{ font-weight: 800; color: #1f5c3a; text-align: center; width: 10mm; }}
  .q-pg {{ color: #666; text-align: center; width: 10mm; font-size: 7.2pt; }}
  .q-ans {{ font-weight: 600; color: #222; word-break: keep-all; }}
  .quick-note {{
    margin-top: 5mm; padding: 3mm 4mm; background: #f4f7f5; border: 0.25mm solid #cfe0d3;
    border-radius: 2mm; font-size: 8pt; color: #445; line-height: 1.55;
  }}

  /* Page 2+: Detailed Solutions (2-column) */
  .sol-columns {{ column-count: 2; column-gap: 7mm; column-rule: 0.25mm solid #cccccc; }}
  .sol-page-divider {{
    background: #2b3a4a; color: #fff; font-size: 8.5pt; font-weight: 800;
    padding: 1.2mm 3mm; border-radius: 1.5mm; margin: 2.5mm 0 2.5mm;
    break-after: avoid; page-break-after: avoid;
  }}
  .sol-item {{
    break-inside: avoid; page-break-inside: avoid;
    margin-bottom: 3.8mm; padding-bottom: 2.8mm; border-bottom: 0.2mm dashed #d8d8d8;
  }}
  .sol-head {{ display: flex; flex-wrap: wrap; align-items: center; gap: 1.5mm; margin-bottom: 1.2mm; }}
  .diff-badge {{ font-size: 6.5pt; font-weight: 800; color: #fff; padding: 0.3mm 1.4mm; border-radius: 99px; }}
  .diff-badge.bm {{ background: #4ea9d1; }}
  .diff-badge.b0 {{ background: #7b8c68; }}
  .diff-badge.bp {{ background: #c95275; }}
  .sol-num {{ font-size: 11pt; font-weight: 800; color: #1f5c3a; }}
  .sol-tag {{ background: #e57a3b; color: #fff; font-size: 6.5pt; font-weight: 700; padding: 0.3mm 1.4mm; border-radius: 1mm; }}
  .sol-ans-pill {{
    margin-left: auto; background: #fdf0f4; color: #b82d59; border: 0.25mm solid #ebb9c8;
    font-size: 7.8pt; font-weight: 800; padding: 0.4mm 2mm; border-radius: 1.2mm;
  }}
  .sol-body {{ font-size: 8.2pt; line-height: 1.55; color: #2b2b2b; }}
  .sol-step {{ margin-bottom: 0.6mm; word-break: keep-all; }}
  .sol-rubric {{
    margin-top: 1.2mm; padding: 1.2mm 2mm; background: #fff9e6; border-left: 0.8mm solid #e0b84c;
    font-size: 7.5pt; color: #5c4610;
  }}
</style>
</head>
<body>
  <section class="quick-page">
    <div class="banner">
      <div>
        <h1>쎈 초등수학 5-1 신규 판본 — 정답 및 풀이</h1>
        <p>2단원 약수와 배수 · B단계 유형 뽀개기 [2] (본책 49~55쪽 · 183~221번)</p>
      </div>
      <div class="pill">빠른 정답 + 자세한 풀이</div>
    </div>
    <h2 class="sec-title">1. 빠른 정답 (39문항 전수 검산 완료)</h2>
    <div class="quick-grid">{''.join(quick_cols)}</div>
    <div class="quick-note">
      <strong>안내:</strong> 본 정답 및 풀이집은 출제 경향 동일 신규 판본(<code>ssen_5_1_new_edition_p49_55.pdf</code>)의 183~221번 전 문항에 대해
      Python(<code>gcd</code>/<code>lcm</code>) 자동 검산을 통과한 정답과 초등 5학년 수준 단계별 해설, 서술형 문항(204, 210, 212번) 채점 기준을 수록했습니다.
    </div>
  </section>

  <section class="detail-pages">
    <h2 class="sec-title">2. 자세한 풀이 (183~221번 전 문항 해설집)</h2>
    <div class="sol-columns">
      {''.join(sol_blocks)}
    </div>
  </section>
</body>
</html>
"""


def main():
    gen_path = os.path.join(BASE_DIR, "data/generated/new_edition_p49_55.json")
    with open(gen_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Attach detailed solution into JSON as well
    for p in data["pages"]:
        for b in p["blocks"]:
            if b["component_id"] == "CMP_PROBLEM_CARD":
                pnum = b["problem_number"]
                b["detailed_solution"] = SOLUTIONS[pnum]

    with open(gen_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    out_dir = os.path.join(BASE_DIR, "output")
    ak_html = os.path.join(out_dir, "ssen_5_1_new_edition_p49_55_answers.html")
    ak_pdf = os.path.join(out_dir, "ssen_5_1_new_edition_p49_55_answers.pdf")
    with open(ak_html, "w", encoding="utf-8") as f:
        f.write(build_combined_answers_html(data))

    browser = CHROME_EXE if os.path.exists(CHROME_EXE) else EDGE_EXE
    subprocess.run(
        [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={ak_pdf}",
            "file:///" + ak_html.replace("\\", "/"),
        ],
        check=True,
    )
    print("Built combined Answer + Solution Manual PDF:", ak_pdf)


if __name__ == "__main__":
    main()
