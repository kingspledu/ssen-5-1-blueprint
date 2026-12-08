import html
import json
import os
import subprocess

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
EDGE_EXE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"


def esc(s: str) -> str:
    return html.escape(str(s))


def render_visual(v: dict) -> str:
    if not v:
        return ""
    cid = v.get("component_id")
    if cid == "CMP_MULTIPLE_TABLE":
        rows_html = "".join(
            f"<tr><td class='hdr'>{esc(r['header'])}</td>"
            + "".join(f"<td>{esc(c)}</td>" for c in r["cells"])
            + "</tr>"
            for r in v["rows"]
        )
        return f"<table class='math-table'>{rows_html}</table>"
    if cid == "CMP_NUMBER_CARD":
        items = " &nbsp;&nbsp;&nbsp; ".join(esc(x) for x in v["items"])
        return f"<div class='num-card {esc(v.get('style', 'gray_round'))}'>{items}</div>"
    if cid == "CMP_RULE_COND_BOX":
        items = "".join(f"<div>• {esc(i)}</div>" for i in v["items"])
        return f"<div class='rule-box'><span class='rule-pill'>{esc(v['label'])}</span>{items}</div>"
    if cid == "CMP_FILL_BLANK_EQ":
        rows = "".join(f"<div class='eq-row'>{esc(r)}</div>" for r in v["rows"])
        return f"<div class='eq-box'>{rows}</div>"
    if cid == "CMP_LADDER_DIVISION":
        steps_html = ""
        for st in v.get("steps", []):
            div = esc(st.get("divisor", ""))
            vals = " &nbsp;&nbsp; ".join(esc(x) for x in st.get("values", []))
            note = f"<span class='ladder-note'>{esc(st['note'])} → </span>" if st.get("note") else ""
            steps_html += f"<div class='ladder-row'>{note}<span class='ladder-div'>{div}</span><span class='ladder-vals'>{vals}</span></div>"
        q_html = ""
        if v.get("final_quotients"):
            qs = " &nbsp;&nbsp; ".join(esc(x) for x in v["final_quotients"])
            q_html = f"<div class='ladder-q'>{qs}</div>"
        box_cls = v.get("box_style")
        inner = f"<div class='ladder-box'>{steps_html}{q_html}</div>"
        return f"<div class='num-card {esc(box_cls)}'>{inner}</div>" if box_cls else inner
    if cid == "CMP_CHOICE_BOX":
        if "choices" in v:
            ch = " &nbsp;&nbsp; ".join(esc(c) for c in v["choices"])
            return f"<div class='num-card green_dashed'>{ch}</div>"
        if "subquestions" in v:
            out = ""
            for sq in v["subquestions"]:
                out += f"<div class='subq'>{esc(sq['no'])} {esc(sq['text'])}"
                if sq.get("choice_box"):
                    out += f"<div class='num-card orange_corner'>{esc(sq['choice_box'])}</div>"
                else:
                    out += "<div class='ans-bracket'>[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]</div>"
                out += "</div>"
            return out
    if cid == "CMP_STEPWISE_WRITING":
        out = "<div class='step-writing'>"
        for st in v["steps"]:
            lines = "<div class='write-line'></div>" * st["lines"]
            out += f"<div class='step-block'><span class='step-badge'>{esc(st['step'])}</span><span class='step-prompt'>{esc(st['prompt'])}</span>{lines}</div>"
        out += "<div class='step-final-ans'><span class='step-badge'>답</span> <span class='ans-underline'></span></div></div>"
        return out
    return ""


def render_block(b: dict) -> str:
    if b["component_id"] == "CMP_TYPE_CONCEPT_BOX":
        c = b["content"]
        body = ""
        if c.get("summary"):
            body += f"<div class='tc-summary'>• {esc(c['summary'])}</div>"
        if c.get("example_title"):
            body += f"<div class='tc-ex-title'><span class='ex-circle'>예</span> {esc(c['example_title'])}</div>"
        if c.get("example_box"):
            ann = f"<div class='tc-ann'>{esc(c['annotation'])}</div>" if c.get("annotation") else ""
            body += f"<div class='tc-ex-box'><span class='ex-circle'>예</span> {esc(c['example_box'])}{ann}</div>"
        if c.get("strategy"):
            body += f"<div class='tc-strategy'><span class='strat-pill'>공략 방법</span> {esc(c['strategy'])}</div>"
        if c.get("two_subcolumns"):
            sc = c["two_subcolumns"]
            l_lines = "".join(f"<div>{esc(x)}</div>" for x in sc["left_lines"])
            r_lines = "".join(f"<div>{esc(x)}</div>" for x in sc["right_lines"])
            body += f"<div class='tc-two-sub'><div><strong>{esc(sc['left_title'])}</strong>{l_lines}</div><div class='sub-r'><strong>{esc(sc['right_title'])}</strong>{r_lines}</div></div>"
        if c.get("lines"):
            body += "".join(f"<div class='tc-line'>· {esc(l)}</div>" for l in c["lines"])
        if c.get("steps"):
            body += "".join(f"<div class='tc-step'>{esc(s)}</div>" for s in c["steps"])
        if c.get("ladder"):
            body += render_visual(c["ladder"])
            if c["ladder"].get("result_text"):
                body += f"<div class='tc-concl'>➜ {esc(c['ladder']['result_text'])}</div>"
        if c.get("conclusion"):
            body += f"<div class='tc-concl'>➜ {esc(c['conclusion'])}</div>"

        tag_html = f"<div class='tc-special-row'><span class='tc-special-tag'>✦ {esc(b['special_tag'])}</span></div>" if b.get("special_tag") else ""
        return f"""
        <div class='type-wrap'>
          {tag_html}
          <div class='type-card'>
            <div class='type-head'>
              <span class='type-badge {esc(b['variant'])}'>유형 {esc(b['type_number'])}</span>
              <span class='type-title'>{esc(b['title'])}</span>
              <span class='type-ref'>{esc(b['concept_ref'])}</span>
            </div>
            <div class='type-body'>{body}</div>
          </div>
        </div>
        """

    diff = b["difficulty"]
    diff_cls = {"B-": "bm", "B0": "b0", "B+": "bp"}[diff]
    tags_html = ""
    for t in b.get("tags", []):
        if t == "대표 문제":
            tags_html += "<span class='tag-rep'>대표 문제</span>"
        else:
            tags_html += f"<span class='tag-desc'>✎ {esc(t)}</span>"

    slot = b["answer_slot"]
    slot_html = ""
    if slot["type"] == "labeled_two_line":
        slot_html = "".join(
            f"<div class='ans-bracket'>{esc(lb)} [ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]</div>"
            for lb in slot["labels"]
        )
    elif slot["type"] == "bracket_pair":
        slot_html = "<div class='ans-bracket'>[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; , &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]</div>"
    elif slot["type"] not in ("stepwise_descriptive", "subquestions_3", "inline_blank"):
        slot_html = "<div class='ans-bracket'>[ &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; ]</div>"

    return f"""
    <div class='prob-card'>
      <div class='prob-head'>
        <span class='diff-badge {diff_cls}'>{esc(diff)}</span>
        <span class='prob-num'>{b['problem_number']}</span>
        {tags_html}
      </div>
      <div class='prob-stem'>{esc(b['original_text'])}</div>
      {render_visual(b.get('visual'))}
      {slot_html}
    </div>
    """


def build_workbook_html(data: dict) -> str:
    pages_html = []
    for p in data["pages"]:
        by_id = {b["block_id"]: b for b in p["blocks"]}
        left_html = "".join(render_block(by_id[bid]) for bid in p["columns"]["left"])
        right_html = "".join(render_block(by_id[bid]) for bid in p["columns"]["right"])
        side = p["side"]
        if side == "recto":
            top_chrome = f"<div class='top-ref'>↩ {esc(p['frame']['top_right_ref'])}</div><div class='unit-tab'>2<br/><span>단원</span></div>"
            footer_chrome = f"<span></span><span>{esc(p['frame']['footer_unit_title'])} &nbsp;&nbsp;<span class='pnum'>{esc(p['frame']['footer_page_number'])}</span></span>"
            pad_cls = "recto"
        else:
            top_chrome = "<div class='verso-head'><span class='b-emblem'>B</span><span class='b-title'>유형 뽀개기 [2]</span></div>"
            footer_chrome = f"<span class='pnum'>{esc(p['frame']['footer_page_number'])}</span><span></span>"
            pad_cls = "verso"

        pages_html.append(f"""
        <section class='sheet {pad_cls}'>
          {top_chrome}
          <div class='cols'>
            <div class='col'>{left_html}</div>
            <div class='col'>{right_html}</div>
          </div>
          <footer class='sheet-footer'>{footer_chrome}</footer>
        </section>
        """)

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<title>쎈 초등수학 5-1 신규 판본 (49~55쪽)</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800&family=Noto+Serif+KR:wght@400;600;700&display=swap" rel="stylesheet" />
<style>
  @page {{ size: 217.77mm 296.69mm; margin: 0; }}
  * {{ box-sizing: border-box; -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }}
  body {{ margin: 0; padding: 0; background: #fff; font-family: 'Noto Serif KR', serif; color: #222; }}
  .sheet {{
    width: 217.77mm; height: 296.69mm; position: relative; overflow: hidden;
    page-break-after: always; break-after: page; display: flex; flex-direction: column;
  }}
  .sheet:last-child {{ page-break-after: auto; break-after: auto; }}
  .sheet.recto {{ padding: 11mm 18mm 12mm 12mm; }}
  .sheet.verso {{ padding: 11mm 12mm 12mm 18mm; }}

  .top-ref {{ text-align: right; font-family: 'Noto Sans KR', sans-serif; font-size: 7.5pt; color: #555; margin-bottom: 4.5mm; }}
  .verso-head {{ display: flex; align-items: center; gap: 2.5mm; margin-bottom: 4.5mm; font-family: 'Noto Sans KR', sans-serif; }}
  .b-emblem {{
    width: 9mm; height: 9mm; border-radius: 2mm; background: linear-gradient(135deg, #c6e656, #65a832);
    color: #fff; font-weight: 900; font-size: 16pt; display: inline-flex; align-items: center; justify-content: center;
    box-shadow: 0.7mm 0.7mm 0 #4a7c23;
  }}
  .b-title {{ font-size: 12.5pt; font-weight: 800; color: #3d4838; letter-spacing: -0.4px; }}
  .unit-tab {{
    position: absolute; right: 0; top: 44mm; width: 11mm; padding: 2.5mm 1mm;
    background: #c8de6a; color: #2e541c; border-radius: 3.5mm 0 0 3.5mm;
    text-align: center; font-family: 'Noto Sans KR', sans-serif; font-weight: 800; font-size: 11pt; line-height: 1.15;
  }}
  .unit-tab span {{ font-size: 6.8pt; font-weight: 700; }}

  .cols {{
    flex: 1; display: grid; grid-template-columns: 1fr 1fr; gap: 8mm; position: relative;
  }}
  .cols::after {{
    content: ""; position: absolute; top: 0; bottom: 0; left: 50%; width: 0.25mm; background: #a8a8a8;
  }}
  .col {{ display: flex; flex-direction: column; justify-content: flex-start; gap: 4.8mm; }}

  .sheet-footer {{
    margin-top: 3mm; display: flex; justify-content: space-between; align-items: center;
    font-family: 'Noto Sans KR', sans-serif; font-size: 8.5pt; color: #444;
  }}
  .sheet-footer .pnum {{ font-size: 11.5pt; font-weight: 800; color: #222; }}

  /* Type Concept Box */
  .type-wrap {{ display: flex; flex-direction: column; }}
  .tc-special-row {{ text-align: right; margin-bottom: 0.8mm; }}
  .tc-special-tag {{
    display: inline-block; font-family: 'Noto Sans KR', sans-serif;
    font-size: 7pt; font-weight: 800; color: #7b4064; background: #f3e8ef;
    padding: 0.3mm 2mm; border-radius: 99px;
  }}
  .type-card {{
    border: 0.3mm solid #8e8e8e; border-radius: 2.5mm; overflow: hidden;
    font-family: 'Noto Sans KR', sans-serif; font-size: 8.2pt; position: relative;
  }}
  .type-head {{ display: flex; align-items: center; background: #e6e6e7; padding-right: 2.2mm; }}
  .type-badge {{
    color: #fff; font-weight: 800; padding: 1.4mm 2.8mm; font-size: 9pt; border-radius: 2mm 0 2mm 0; white-space: nowrap;
  }}
  .type-badge.basic_green {{ background: #4e9a47; }}
  .type-badge.literacy_purple {{ background: #8e5278; }}
  .type-badge.focus_orange {{ background: #d86a43; }}
  .type-title {{ font-weight: 700; font-size: 9pt; margin-left: 2mm; flex: 1; color: #222; }}
  .type-ref {{ font-size: 6.8pt; color: #555; white-space: nowrap; }}
  .type-body {{ padding: 2.4mm 3mm; line-height: 1.48; }}
  .tc-summary {{ font-weight: 700; margin-bottom: 1mm; }}
  .tc-ex-title {{ margin-top: 1mm; font-weight: 600; }}
  .ex-circle {{
    display: inline-flex; align-items: center; justify-content: center; width: 3.8mm; height: 3.8mm;
    border-radius: 50%; background: #888; color: #fff; font-size: 6.5pt; font-weight: 700; margin-right: 1mm;
  }}
  .tc-ex-box {{ border: 0.25mm solid #bbb; border-radius: 1.8mm; padding: 1.8mm 2.2mm; margin: 1mm 0; background: #fcfcfc; }}
  .tc-ann {{ color: #c83e6b; font-size: 7.5pt; font-weight: 600; margin-top: 0.6mm; }}
  .tc-strategy {{ margin: 1.2mm 0; color: #b8451e; font-weight: 600; font-size: 7.8pt; }}
  .strat-pill {{ background: #d86a43; color: #fff; padding: 0.3mm 1.5mm; border-radius: 1mm; font-size: 7pt; margin-right: 1mm; }}
  .tc-line, .tc-step {{ padding-left: 1.5mm; font-size: 7.8pt; }}
  .tc-concl {{ margin-top: 1.2mm; font-weight: 700; color: #222; }}
  .tc-two-sub {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2mm; margin-top: 1mm; font-size: 7.4pt; }}
  .tc-two-sub .sub-r {{ border-left: 0.25mm dashed #bbb; padding-left: 2mm; }}

  /* Problem Card */
  .prob-card {{ flex: 1; display: flex; flex-direction: column; }}
  .prob-head {{ display: flex; align-items: center; gap: 1.5mm; margin-bottom: 1.2mm; font-family: 'Noto Sans KR', sans-serif; }}
  .diff-badge {{ font-size: 6.8pt; font-weight: 800; color: #fff; padding: 0.4mm 1.5mm; border-radius: 99px; }}
  .diff-badge.bm {{ background: #4ea9d1; }}
  .diff-badge.b0 {{ background: #7b8c68; }}
  .diff-badge.bp {{ background: #c95275; }}
  .prob-num {{ font-size: 13pt; font-weight: 800; color: #1f5c3a; line-height: 1; }}
  .tag-rep {{ background: #e57a3b; color: #fff; font-size: 7pt; font-weight: 700; padding: 0.4mm 1.6mm; border-radius: 1mm; }}
  .tag-desc {{ color: #5c4b99; font-size: 8.5pt; font-weight: 700; border-bottom: 0.3mm dashed #5c4b99; }}
  .prob-stem {{ font-size: 9.6pt; line-height: 1.58; margin-bottom: 2mm; word-break: keep-all; }}
  .ans-bracket {{ text-align: right; font-size: 9.5pt; color: #333; margin-top: 2mm; }}

  /* Visuals */
  .math-table {{ width: 100%; border-collapse: collapse; font-family: 'Noto Sans KR', sans-serif; font-size: 8.2pt; margin: 1.5mm 0; }}
  .math-table td {{ border: 0.25mm solid #888; text-align: center; height: 6.2mm; }}
  .math-table td.hdr {{ background: #b2d5f6; font-weight: 700; width: 18mm; }}
  .num-card {{
    margin: 1.8mm auto; padding: 2mm 4.5mm; border-radius: 2mm; text-align: center;
    font-weight: 700; font-size: 9.5pt; width: fit-content; min-width: 34mm;
  }}
  .num-card.green_dashed {{ background: #bfe5c8; border: 0.4mm dashed #5aa66c; }}
  .num-card.orange_corner {{ border: 0.4mm solid #f29c38; background: #fffdf9; }}
  .num-card.gray_round {{ border: 0.3mm solid #999; background: #fafafa; }}
  .num-card.coral_round {{ border: 0.4mm solid #e8a298; background: #fff9f8; }}
  .rule-box, .eq-box {{
    border: 0.3mm solid #999; border-radius: 2mm; padding: 2.2mm 3mm; margin: 1.5mm 0;
    font-size: 8.5pt; line-height: 1.55; font-family: 'Noto Sans KR', sans-serif;
  }}
  .rule-pill {{
    display: inline-block; background: #777; color: #fff; font-size: 7pt; font-weight: 700;
    padding: 0.3mm 2mm; border-radius: 99px; margin-bottom: 1mm;
  }}
  .eq-row {{ margin: 0.8mm 0; }}
  .ladder-box {{ font-family: 'Noto Sans KR', sans-serif; font-size: 9pt; margin: 1mm auto; width: fit-content; }}
  .ladder-row {{ display: flex; align-items: center; gap: 1.5mm; }}
  .ladder-note {{ font-size: 7pt; color: #c83e6b; }}
  .ladder-div {{ width: 5mm; text-align: right; font-weight: 700; color: #c83e6b; }}
  .ladder-vals {{ border-left: 0.4mm solid #333; border-bottom: 0.4mm solid #333; padding: 0.5mm 3mm; border-radius: 0 0 0 1.5mm; }}
  .ladder-q {{ padding-left: 8mm; font-weight: 700; margin-top: 0.6mm; }}
  .subq {{ font-size: 8.8pt; margin: 2mm 0; line-height: 1.5; }}
  .step-writing {{ margin-top: 2mm; font-family: 'Noto Sans KR', sans-serif; font-size: 8.2pt; }}
  .step-block {{ margin-bottom: 3.5mm; }}
  .step-badge {{ background: #e9d99b; padding: 0.4mm 1.8mm; border-radius: 1mm; font-weight: 700; margin-right: 1.5mm; }}
  .write-line {{ border-bottom: 0.25mm solid #aaa; height: 7.5mm; }}
  .step-final-ans {{ text-align: right; margin-top: 2mm; }}
  .ans-underline {{ display: inline-block; width: 32mm; border-bottom: 0.3mm solid #777; }}
</style>
</head>
<body>
{''.join(pages_html)}
</body>
</html>
"""


def build_answer_key_html(data: dict) -> str:
    rows = []
    for p in data["pages"]:
        for b in p["blocks"]:
            if b["component_id"] == "CMP_PROBLEM_CARD":
                ans = b["verified_answer"].get("final", str(b["verified_answer"]))
                rows.append(
                    f"<tr><td>{p['page_number']}쪽</td><td><strong>{b['problem_number']}</strong></td>"
                    f"<td>{esc(b['type_ref'])}</td><td>{esc(b['difficulty'])}</td><td>{esc(ans)}</td></tr>"
                )
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8" />
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700;800&display=swap" rel="stylesheet" />
<style>
  @page {{ size: A4; margin: 14mm; }}
  body {{ font-family: 'Noto Sans KR', sans-serif; color: #222; margin: 0; }}
  h1 {{ font-size: 15pt; margin: 0 0 2mm; color: #1f5c3a; }}
  p {{ font-size: 9pt; color: #555; margin: 0 0 5mm; }}
  table {{ width: 100%; border-collapse: collapse; font-size: 8.5pt; }}
  th, td {{ border: 0.25mm solid #bbb; padding: 1.4mm 2.5mm; text-align: left; }}
  th {{ background: #e8f3ea; font-weight: 700; }}
  tr:nth-child(even) {{ background: #fafafa; }}
</style></head><body>
  <h1>쎈 초등수학 5-1 신규 판본 (49~55쪽) — 빠른 정답표</h1>
  <p>출제 경향 동일 39문항 전면 교체본 · Python 수학 검산 39/39 통과</p>
  <table><thead><tr><th>쪽</th><th>번호</th><th>유형</th><th>난이도</th><th>검증 정답</th></tr></thead>
  <tbody>{''.join(rows)}</tbody></table>
</body></html>"""


def render_pdf(html_path: str, pdf_path: str):
    browser = CHROME_EXE if os.path.exists(CHROME_EXE) else EDGE_EXE
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        "file:///" + html_path.replace("\\", "/"),
    ]
    subprocess.run(cmd, check=True)


def main():
    with open(os.path.join(BASE_DIR, "data/generated/new_edition_p49_55.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    out_dir = os.path.join(BASE_DIR, "output")
    os.makedirs(out_dir, exist_ok=True)

    wb_html = os.path.join(out_dir, "ssen_5_1_new_edition_p49_55.html")
    wb_pdf = os.path.join(out_dir, "ssen_5_1_new_edition_p49_55.pdf")
    with open(wb_html, "w", encoding="utf-8") as f:
        f.write(build_workbook_html(data))

    ak_html = os.path.join(out_dir, "ssen_5_1_new_edition_p49_55_answers.html")
    ak_pdf = os.path.join(out_dir, "ssen_5_1_new_edition_p49_55_answers.pdf")
    with open(ak_html, "w", encoding="utf-8") as f:
        f.write(build_answer_key_html(data))

    render_pdf(wb_html, wb_pdf)
    render_pdf(ak_html, ak_pdf)
    print("Exported PDFs:", wb_pdf, ak_pdf)


if __name__ == "__main__":
    main()
