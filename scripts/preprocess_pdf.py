import fitz
import json
import os
from PIL import Image

BASE_DIR = r"C:\Users\고보민\.gemini\antigravity\scratch\ssen-5-1-blueprint"
PDF_PATH = r"C:\Users\고보민\Downloads\쎈 초등수학 5-1 (1).pdf"

DIRS = [
    "docs",
    "data/original/pages",
    "data/original/units",
    "data/architecture",
    "data/design",
    "data/components",
    "data/learning",
    "data/schemas",
    "data/generated",
    "assets/original_pages",
    "assets/preview_pages",
    "ai-reference",
    "scripts",
    "web",
]


def sample_rgb_hex(img: Image.Image, x_ratio: float, y_ratio: float, r: int = 4) -> str:
    w, h = img.size
    cx, cy = int(w * x_ratio), int(h * y_ratio)
    pixels = []
    for dx in range(-r, r + 1):
        for dy in range(-r, r + 1):
            px, py = max(0, min(w - 1, cx + dx)), max(0, min(h - 1, cy + dy))
            pixels.append(img.getpixel((px, py)))
    avg = tuple(int(sum(c[i] for c in pixels) / len(pixels)) for i in range(3))
    return "#{:02X}{:02X}{:02X}".format(*avg)


def main():
    for d in DIRS:
        os.makedirs(os.path.join(BASE_DIR, d), exist_ok=True)

    doc = fitz.open(PDF_PATH)
    pages_info = []

    for p in range(48, 55):
        pnum = p + 1
        page = doc[p]
        rect = page.rect
        w_mm = round(rect.width * 25.4 / 72, 2)
        h_mm = round(rect.height * 25.4 / 72, 2)

        xref = page.get_images(full=True)[0][0]
        img_info = doc.extract_image(xref)
        ext = img_info["ext"]
        raw_rel = f"assets/original_pages/page_{pnum:03d}.{ext}"
        raw_path = os.path.join(BASE_DIR, raw_rel)
        with open(raw_path, "wb") as f:
            f.write(img_info["image"])

        prev_rel = f"assets/preview_pages/page_{pnum:03d}.png"
        prev_path = os.path.join(BASE_DIR, prev_rel)
        pix = page.get_pixmap(dpi=150)
        pix.save(prev_path)

        pages_info.append(
            {
                "page_id": f"PAGE_{pnum:03d}",
                "page_number": pnum,
                "side": "recto" if pnum % 2 == 1 else "verso",
                "width_pt": round(rect.width, 2),
                "height_pt": round(rect.height, 2),
                "width_mm": w_mm,
                "height_mm": h_mm,
                "scan_width_px": img_info["width"],
                "scan_height_px": img_info["height"],
                "px_per_mm_x": round(img_info["width"] / w_mm, 3),
                "px_per_mm_y": round(img_info["height"] / h_mm, 3),
                "raw_asset": raw_rel,
                "preview_asset": prev_rel,
            }
        )

    # Sample key badge colors from preview PNGs
    p49 = Image.open(os.path.join(BASE_DIR, "assets/preview_pages/page_049.png")).convert("RGB")
    p52 = Image.open(os.path.join(BASE_DIR, "assets/preview_pages/page_052.png")).convert("RGB")
    p54 = Image.open(os.path.join(BASE_DIR, "assets/preview_pages/page_054.png")).convert("RGB")

    sampled_colors = {
        "type_badge_green_p49": sample_rgb_hex(p49, 0.095, 0.098),
        "type_header_bg_p49": sample_rgb_hex(p49, 0.30, 0.098),
        "unit_tab_green_p49": sample_rgb_hex(p49, 0.96, 0.175),
        "type_badge_purple_p52": sample_rgb_hex(p52, 0.155, 0.101),
        "type_badge_orange_p54": sample_rgb_hex(p54, 0.155, 0.098),
        "table_header_blue_p49": sample_rgb_hex(p49, 0.11, 0.315),
    }

    meta = {
        "book_id": "SSEN_ELEM_MATH_5_1",
        "book_title": "쎈 초등수학 5-1",
        "publisher": "좋은책신사고",
        "subject": "초등학교 수학 5학년 1학기",
        "source": {
            "file_name": "쎈 초등수학 5-1 (1).pdf",
            "total_pages_in_pdf": len(doc),
            "slice_mode": True,
            "slice_page_range": [49, 55],
            "slice_page_count": 7,
            "pdf_type": "scanned_image_only",
            "dpi": 300,
            "producer": doc.metadata.get("producer", ""),
            "page_width_mm": pages_info[0]["width_mm"],
            "page_height_mm": pages_info[0]["height_mm"],
            "embedded_text_count": 0,
            "embedded_font_count": 0,
        },
        "slice_unit": {
            "unit_id": "UNIT_002",
            "unit_number": 2,
            "unit_title": "약수와 배수",
            "stage": "B단계 유형 뽀개기 [2]",
            "type_range": ["TYPE_040", "TYPE_049"],
            "problem_range": [183, 221],
            "problem_count": 39,
        },
        "sampled_colors": sampled_colors,
        "pages": pages_info,
    }

    with open(
        os.path.join(BASE_DIR, "data/original/book_metadata.json"),
        "w",
        encoding="utf-8",
    ) as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print("Preprocess complete. Sampled colors:", json.dumps(sampled_colors, indent=2))


if __name__ == "__main__":
    main()
