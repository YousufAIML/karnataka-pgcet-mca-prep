#!/usr/bin/env python3
"""Generate a KEA-style PGCET MCA practice OMR sheet (100 questions).

Layout is based on what the official documents in this repo actually say:

* PGCET 2025 and 2026 Information Bulletins (Chapter II):
  - top portion = candidate particulars (Name, PGCET/Register Number,
    Version Code, booklet serial number); bottom portion = answers and
    signatures of the candidate and room invigilator
  - square blocks filled in capitals/numbers, with circles to shade
  - subject is pre-marked
  - blue or black ballpoint pen only; stray dots count as answers
  - 100 questions x 4 options, one mark each, no negative marking
* PGCET 2026 MCA booklet cover:
  - "MENTION YOUR REGISTER NUMBER" has 9 boxes
  - Version Code is A1 (the key's four columns are A1, B1, C1, D1)
  - booklet Serial Number is 6 digits (e.g. 203445)
  - options in the paper and the "correct method" diagram are numbered 1-4
* Official 2026 answer key: version columns are A1, B1, C1, D1.

This is an UNOFFICIAL practice replica for personal exam preparation. It
does not use KEA/Government emblems or logos and is not an official answer
sheet. Print on A4 portrait at 100% (actual size), single-sided.

Output (default): templates/PGCET-MCA-OMR-100Q-practice.pdf
Requires: pymupdf (already in tools/requirements.txt).
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pymupdf

MM = 72.0 / 25.4
PAGE_W, PAGE_H = 210.0, 297.0

# Colours (print well in black & white)
INK = (0.08, 0.09, 0.11)
DARK = (0.10, 0.12, 0.14)
GRAY = (0.33, 0.36, 0.40)
MID_GRAY = (0.55, 0.58, 0.62)
LIGHT_LINE = (0.72, 0.75, 0.78)
LIGHT_FILL = (0.89, 0.91, 0.93)
ROW_TINT = (0.965, 0.970, 0.975)
WHITE = (1.0, 1.0, 1.0)

HELV = "helv"
HELV_B = "hebo"
HELV_I = "heit"

# Content box
XL, XR = 11.0, 199.0
CW = XR - XL  # 188 mm

# Vertical anchors (mm from top)
TITLE_Y0, TITLE_Y1 = 14.0, 27.5
PANEL_Y0, PANEL_Y1 = 32.0, 92.0
INSTR_Y0, INSTR_Y1 = 94.0, 110.3
GRID_Y0 = 112.5
GRID_HEADER_H = 5.2
GRID_ROWS = 25
GRID_ROW_H = 6.05
GRID_BOTTOM = GRID_Y0 + GRID_HEADER_H + GRID_ROWS * GRID_ROW_H  # 268.95
SIG_Y0, SIG_Y1 = 271.8, 283.8
FOOTER_BASELINE = 289.4

# Horizontal blocks in the particulars panel
LEFT_DIVIDER_X = 120.5
RIGHT_X0 = 122.5


# --------------------------------------------------------------------------
# Small drawing helpers (all positions in mm, font sizes in pt)
# --------------------------------------------------------------------------
def P(v_mm: float) -> float:
    return v_mm * MM


def Rect(x: float, y: float, w: float, h: float) -> pymupdf.Rect:
    return pymupdf.Rect(P(x), P(y), P(x + w), P(y + h))


def rect(page, x, y, w, h, stroke=None, fill=None, width=0.6, radius=None):
    if radius:
        page.draw_rect(Rect(x, y, w, h), color=stroke, fill=fill, width=width,
                       radius=radius)
    else:
        page.draw_rect(Rect(x, y, w, h), color=stroke, fill=fill, width=width)


def line(page, x1, y1, x2, y2, color=INK, width=0.5, dashes=None):
    page.draw_line(pymupdf.Point(P(x1), P(y1)), pymupdf.Point(P(x2), P(y2)),
                   color=color, width=width, dashes=dashes)


def circle(page, cx, cy, r, stroke=INK, fill=None, width=0.6):
    page.draw_circle(pymupdf.Point(P(cx), P(cy)), P(r), color=stroke, fill=fill,
                     width=width)


def text_width(s: str, fs: float, font: str = HELV) -> float:
    return pymupdf.get_text_length(s, fontname=font, fontsize=fs) / MM


def text(page, x, y, s, fs=8.0, font=HELV, color=INK, align="left"):
    """Draw text with baseline at y (mm). align: left | center | right."""
    w = text_width(s, fs, font)
    if align == "center":
        x -= w / 2.0
    elif align == "right":
        x -= w
    page.insert_text(pymupdf.Point(P(x), P(y)), s, fontsize=fs, fontname=font,
                     color=color)
    return w


def text_in_box_c(page, cx, cy, s, fs, font=HELV, color=INK, cap_ratio=0.36):
    """Centre text on (cx, cy): horizontal centre, visually centred vertically."""
    y = cy + fs * 0.3528 * cap_ratio
    text(page, cx, y, s, fs=fs, font=font, color=color, align="center")


def wrap(s: str, max_w: float, fs: float, font: str = HELV) -> list[str]:
    words = s.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if text_width(trial, fs, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def bullet_list(page, x, y, max_w, items, fs=6.0, line_h=2.35, gap=0.75,
                color=INK, bullet_r=0.42, indent=2.6):
    """Draw bullet items from top baseline y; returns the next free baseline y."""
    cur_y = y
    for item in items:
        lines = wrap(item, max_w - indent, fs, HELV)
        circle(page, x + 0.55, cur_y - fs * 0.3528 * 0.36, bullet_r,
               stroke=None, fill=color)
        for ln in lines:
            text(page, x + indent, cur_y, ln, fs=fs, font=HELV, color=color)
            cur_y += line_h
        cur_y += gap
    return cur_y


# --------------------------------------------------------------------------
# Sheet sections
# --------------------------------------------------------------------------
def draw_registration_marks(page):
    s = 5.0
    for (x, y) in [(6.0, 6.0), (PAGE_W - 6.0 - s, 6.0),
                   (6.0, PAGE_H - 6.0 - s), (PAGE_W - 6.0 - s, PAGE_H - 6.0 - s)]:
        rect(page, x, y, s, s, fill=DARK)


def draw_header(page):
    # Title bar
    rect(page, XL, TITLE_Y0, 138.0, TITLE_Y1 - TITLE_Y0, fill=DARK)
    text(page, XL + 4.5, 21.4, "PGCET - MCA  |  OMR ANSWER SHEET", fs=14.5,
         font=HELV_B, color=WHITE)
    text(page, XL + 4.5, 25.2,
         "KEA-STYLE PRACTICE REPLICA  |  100 QUESTIONS x 4 OPTIONS (1-4)  |  100 MARKS  |  120 MIN",
         fs=5.9, font=HELV, color=(0.90, 0.92, 0.94))

    # Pre-marked subject box
    rect(page, 151.0, TITLE_Y0, 48.0, TITLE_Y1 - TITLE_Y0, stroke=INK, fill=WHITE,
         width=0.9)
    text(page, 175.0, 18.4, "SUBJECT (PRE-MARKED)", fs=5.4, font=HELV, color=GRAY,
         align="center")
    text(page, 175.0, 24.7, "MCA", fs=14.0, font=HELV_B, color=INK, align="center")

    text(page, XL, 30.2,
         "UNOFFICIAL PRACTICE SHEET - NOT A KEA DOCUMENT  |  Fields and rules from the KEA PGCET 2025-2026 Information Bulletin and 2026 booklet cover",
         fs=6.1, font=HELV, color=GRAY)


def draw_particulars(page):
    y0, y1 = PANEL_Y0, PANEL_Y1
    rect(page, XL, y0, CW, y1 - y0, stroke=INK, fill=WHITE, width=0.9)
    line(page, LEFT_DIVIDER_X, y0, LEFT_DIVIDER_X, y1, color=INK, width=0.7)

    # ---------------- Candidate's name: 2 rows x 21 boxes ----------------
    text(page, XL + 1.5, 35.8, "CANDIDATE'S NAME (IN BLOCK LETTERS ONLY)",
         fs=6.8, font=HELV_B, color=INK)
    box_w, box_h = 5.0, 5.2
    name_x0 = XL + 1.5
    name_n = 21
    for row in (0, 1):
        by = 36.8 + row * 5.7
        for i in range(name_n):
            rect(page, name_x0 + i * box_w, by, box_w, box_h, stroke=MID_GRAY,
                 fill=WHITE, width=0.55)

    # ---------------- Register number: 9 boxes + 0-9 circles ----------------
    text(page, XL + 1.5, 51.6, "REGISTER NUMBER (PGCET No.) - 9 DIGITS",
         fs=6.8, font=HELV_B, color=INK)
    d_w, d_h = 7.2, 5.4
    dx0 = XL + 1.5
    dig_y = 52.8
    for i in range(9):
        bx = dx0 + i * d_w
        rect(page, bx, dig_y, d_w, d_h, stroke=INK, fill=WHITE, width=0.65)
        cx = bx + d_w / 2.0
        for d in range(10):
            cy = 61.7 + d * 2.9
            circle(page, cx, cy, 1.33, stroke=INK, fill=WHITE, width=0.55)
            text_in_box_c(page, cx, cy, str(d), 5.6, HELV, GRAY)

    # ---------------- Marking guide (beside register number) ----------------
    gx, gy, gw, gh = 79.0, 49.8, 39.5, 40.4
    rect(page, gx, gy, gw, gh, stroke=LIGHT_LINE, fill=WHITE, width=0.55)
    text(page, gx + 2.0, 53.4, "MARKING GUIDE", fs=6.4, font=HELV_B, color=INK)

    # Correct example: fully darkened bubble with white digit
    text(page, gx + 2.0, 58.7, "CORRECT", fs=6.0, font=HELV_B, color=INK)
    ccx, ccy = 111.5, 57.4
    circle(page, ccx, ccy, 1.8, stroke=INK, fill=DARK, width=0.6)
    text_in_box_c(page, ccx, ccy, "2", 6.0, HELV_B, WHITE)

    # Wrong examples
    text(page, gx + 2.0, 64.6, "WRONG", fs=6.0, font=HELV_B, color=INK)
    r = 1.6
    cy = 63.6
    centers = [gx + 15.5, gx + 22.5, gx + 29.5, gx + 36.5]
    caps = ["half", "tick", "cross", "dot"]

    # half-filled
    cx = centers[0]
    circle(page, cx, cy, r, stroke=INK, fill=DARK, width=0.55)
    rect(page, cx, cy - r - 0.3, r + 0.35, 2 * r + 0.6, stroke=None, fill=WHITE)
    circle(page, cx, cy, r, stroke=INK, fill=None, width=0.55)

    # tick inside
    cx = centers[1]
    circle(page, cx, cy, r, stroke=INK, fill=WHITE, width=0.55)
    line(page, cx - 0.75, cy + 0.05, cx - 0.2, cy + 0.65, color=INK, width=0.95)
    line(page, cx - 0.2, cy + 0.65, cx + 0.85, cy - 0.7, color=INK, width=0.95)

    # cross inside
    cx = centers[2]
    circle(page, cx, cy, r, stroke=INK, fill=WHITE, width=0.55)
    line(page, cx - 0.65, cy - 0.65, cx + 0.65, cy + 0.65, color=INK, width=0.85)
    line(page, cx - 0.65, cy + 0.65, cx + 0.65, cy - 0.65, color=INK, width=0.85)

    # dot only
    cx = centers[3]
    circle(page, cx, cy, r, stroke=INK, fill=WHITE, width=0.55)
    circle(page, cx, cy, 0.55, stroke=None, fill=DARK)

    for cx, cap in zip(centers, caps):
        text(page, cx, 67.4, cap, fs=4.9, font=HELV, color=GRAY, align="center")

    line(page, gx + 1.8, 69.3, gx + gw - 1.8, 69.3, color=LIGHT_LINE, width=0.45)

    rules = [
        "Darken the whole bubble.",
        "One bubble per question.",
        "Multiple marks = no marks.",
        "Stray dots count as answers.",
        "Blue or black ballpoint pen only.",
    ]
    ry = 72.9
    for rule in rules:
        lines = wrap(rule, gw - 4.2, 5.9, HELV)
        for ln in lines:
            text(page, gx + 2.0, ry, ln, fs=5.9, font=HELV, color=INK)
            ry += 2.55
        ry += 0.55

    # ---------------- Right side: Version code ----------------
    text(page, RIGHT_X0, 36.6, "VERSION CODE", fs=7.2, font=HELV_B, color=INK)
    text(page, RIGHT_X0, 39.6, "shade the code printed on your booklet",
         fs=5.7, font=HELV, color=GRAY)
    v_codes = ["A1", "B1", "C1", "D1"]
    v_x0 = RIGHT_X0
    v_w = (XR - 1.0 - v_x0) / 4.0  # 18.875 mm per option
    for i, code in enumerate(v_codes):
        cx = v_x0 + (i + 0.5) * v_w
        text(page, cx, 44.1, code, fs=7.8, font=HELV_B, color=INK, align="center")
        circle(page, cx, 47.7, 2.25, stroke=INK, fill=WHITE, width=0.7)

    line(page, RIGHT_X0, 51.5, XR - 1.0, 51.5, color=INK, width=0.55)

    # ---------------- Right side: Booklet serial number ----------------
    text(page, RIGHT_X0, 55.5,
         "BOOKLET SERIAL NUMBER (6 digits)",
         fs=6.3, font=HELV_B, color=INK)
    s_w, s_h = 6.7, 5.4
    sx0 = RIGHT_X0
    sy = 56.8
    for i in range(6):
        bx = sx0 + i * s_w
        rect(page, bx, sy, s_w, s_h, stroke=INK, fill=WHITE, width=0.65)
        cx = bx + s_w / 2.0
        for d in range(10):
            cy = 65.4 + d * 2.66
            circle(page, cx, cy, 1.2, stroke=INK, fill=WHITE, width=0.5)
            text_in_box_c(page, cx, cy, str(d), 5.2, HELV, GRAY)

    # ---------------- Right side: check-twice box ----------------
    ckx, cky, ckw, ckh = 166.0, 53.3, 32.0, 37.0
    rect(page, ckx, cky, ckw, ckh, stroke=LIGHT_LINE, fill=WHITE, width=0.55)
    text(page, ckx + 1.8, 57.0, "CHECK TWICE", fs=6.4, font=HELV_B, color=INK)
    checks = [
        "Register No. boxes and shaded circles match",
        "Version Code shaded = code on booklet",
        "Serial No. copied from the cover",
        "Name in block letters",
    ]
    cy_text = 60.3
    for item in checks:
        rect(page, ckx + 1.9, cy_text - 2.0, 2.2, 2.2, stroke=INK, fill=WHITE,
             width=0.55)
        lines = wrap(item, ckw - 6.6, 5.7, HELV)
        for ln in lines:
            text(page, ckx + 5.0, cy_text, ln, fs=5.7, font=HELV, color=INK)
            cy_text += 2.35
        cy_text += 1.05


def draw_instructions(page):
    y0, y1 = INSTR_Y0, INSTR_Y1
    rect(page, XL, y0, CW, y1 - y0, stroke=INK, fill=WHITE, width=0.85)
    label_w = 39.0
    rect(page, XL, y0, label_w, y1 - y0, stroke=None, fill=DARK)
    text(page, XL + label_w / 2.0, y0 + 6.1, "INSTRUCTIONS", fs=9.0, font=HELV_B,
         color=WHITE, align="center")
    text(page, XL + label_w / 2.0, y0 + 9.8, "KEA 2025-2026 rules", fs=5.6,
         font=HELV, color=(0.90, 0.92, 0.94), align="center")
    text(page, XL + label_w / 2.0, y0 + 13.0, "100 Q | 100 marks | 120 min", fs=5.6,
         font=HELV, color=(0.90, 0.92, 0.94), align="center")

    col_a_x, col_a_w = XL + label_w + 2.6, 71.5
    col_b_x, col_b_w = 127.5, 70.0
    items_a = [
        "Blue or black ballpoint pen only. Darken one bubble fully.",
        "No negative marking (2025-2026): attempt all 100. Multiple marks = no marks.",
        "Check Register No. boxes + circles; shade Version Code A1/B1/C1/D1.",
    ]
    items_b = [
        "Fill one block of 10 answers, then check the question numbers.",
        "Stray ink dots are read as answers. No whitener, no eraser, no folding.",
        "Rough work on the question paper only. Sign at the bottom.",
    ]
    bullet_list(page, col_a_x, y0 + 3.5, col_a_w, items_a, fs=5.9, line_h=2.35,
                gap=0.65)
    bullet_list(page, col_b_x, y0 + 3.5, col_b_w, items_b, fs=5.9, line_h=2.35,
                gap=0.65)


def draw_answer_grid(page):
    col_gap = 2.0
    col_w = (CW - 3 * col_gap) / 4.0  # 45.5 mm
    q_w = 8.8
    opt_w = (col_w - q_w) / 4.0  # 9.175 mm
    header_h = GRID_HEADER_H
    row_h = GRID_ROW_H
    y0 = GRID_Y0
    body_y0 = y0 + header_h
    bottom = GRID_BOTTOM
    r_bubble = 1.8

    for c in range(4):
        cx0 = XL + c * (col_w + col_gap)
        # Header
        rect(page, cx0, y0, col_w, header_h, stroke=INK, fill=LIGHT_FILL, width=0.9)
        text_in_box_c(page, cx0 + q_w / 2.0, y0 + header_h / 2.0, "Q.NO", 6.5, HELV_B)
        for o in range(4):
            ocx = cx0 + q_w + (o + 0.5) * opt_w
            text_in_box_c(page, ocx, y0 + header_h / 2.0, str(o + 1), 8.2, HELV_B)

        # Body rows
        for r in range(GRID_ROWS):
            ry = body_y0 + r * row_h
            if r % 2 == 1:
                rect(page, cx0, ry, col_w, row_h, stroke=None, fill=ROW_TINT)
            if r > 0:
                line(page, cx0, ry, cx0 + col_w, ry, color=LIGHT_LINE, width=0.3)

            qno = c * 25 + r + 1
            cy = ry + row_h / 2.0
            text_in_box_c(page, cx0 + q_w / 2.0, cy, f"{qno:02d}", 7.5, HELV_B)
            for o in range(4):
                ocx = cx0 + q_w + (o + 0.5) * opt_w
                circle(page, ocx, cy, r_bubble, stroke=INK, fill=WHITE, width=0.6)
                text_in_box_c(page, ocx, cy, str(o + 1), 6.2, HELV, GRAY)

            # Timing marks on both edges, aligned to the row
            mh = 1.25
            rect(page, 6.0, cy - mh / 2.0, 2.8, mh, stroke=None, fill=DARK)
            rect(page, 201.2, cy - mh / 2.0, 2.8, mh, stroke=None, fill=DARK)

        # Grid borders and separator
        line(page, cx0 + q_w, body_y0, cx0 + q_w, bottom, color=LIGHT_LINE,
             width=0.45)
        line(page, cx0, body_y0, cx0 + col_w, body_y0, color=INK, width=0.9)
        rect(page, cx0, body_y0, col_w, bottom - body_y0, stroke=INK, fill=None,
             width=0.9)


def draw_signatures(page):
    y0, y1 = SIG_Y0, SIG_Y1
    boxes = [
        (XL, 58.0, "CANDIDATE'S SIGNATURE", "(sign after checking every entry)"),
        (71.0, 64.0, "INVIGILATOR'S SIGNATURE", "(room invigilator)"),
        (137.0, 62.0, "OFFICIAL USE: MARKS / EVALUATION", ""),
    ]
    for x, w, label, hint in boxes:
        rect(page, x, y0, w, y1 - y0, stroke=INK, fill=WHITE, width=0.85)
        text(page, x + 2.5, y0 + 3.7, label, fs=6.5, font=HELV_B, color=INK)
        if hint:
            text(page, x + 2.5, y1 - 1.9, hint, fs=5.5, font=HELV, color=GRAY)


def draw_footer(page):
    text(page, PAGE_W / 2.0, FOOTER_BASELINE,
         "Practice OMR v1  |  100 Q x 4 options (1-4)  |  A4 portrait  |  print at 100% (actual size), single-sided  |  Unofficial replica - not affiliated with KEA",
         fs=5.8, font=HELV, color=GRAY, align="center")


def build_pdf(out_path: Path) -> Path:
    doc = pymupdf.open()
    page = doc.new_page(width=P(PAGE_W), height=P(PAGE_H))
    # White page background
    rect(page, 0, 0, PAGE_W, PAGE_H, stroke=None, fill=WHITE)
    draw_registration_marks(page)
    draw_header(page)
    draw_particulars(page)
    draw_instructions(page)
    draw_answer_grid(page)
    draw_signatures(page)
    draw_footer(page)

    doc.set_metadata({
        "title": "PGCET MCA practice OMR sheet (KEA-style, unofficial) - 100 questions",
        "author": "PGCET MCA prep kit contributors",
        "subject": "Unofficial KEA-style OMR practice sheet for Karnataka PGCET MCA: 100 Q x 4 options, A4, print at 100%",
        "keywords": "PGCET, MCA, Karnataka, OMR, practice sheet, answer sheet, KEA",
        "creator": "tools/make_omr.py (PyMuPDF)",
    })
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out_path, garbage=4, deflate=True)
    doc.close()
    return out_path


def main():
    repo_root = Path(__file__).resolve().parent.parent
    default_out = repo_root / "templates" / "PGCET-MCA-OMR-100Q-practice.pdf"
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("-o", "--output", type=Path, default=default_out,
                    help=f"output PDF (default: {default_out})")
    args = ap.parse_args()
    out = build_pdf(args.output.resolve())
    print(f"wrote {out}")
    print("page: A4 portrait (210 x 297 mm), 1 page")
    print("layout: 100 Q x 4 options (1-4), 9-digit Register No., Version Code A1/B1/C1/D1, "
          "6-digit booklet serial, candidate + invigilator signatures")
    print("print advice: A4 portrait, 100% / actual size, single-sided, black & white is fine")


if __name__ == "__main__":
    main()
