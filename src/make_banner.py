"""Builds evidence-wall.png: an illustrated 'evidence wall' for the profile README.

Rendered with PyMuPDF (no gradients, so glows are stacked translucent shapes).
Run from the repo root:  python src/make_banner.py
"""
import random

import fitz

W, H = 1200, 400
o = []
a = o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a(f'<rect width="{W}" height="{H}" fill="#0b0f1a"/>')


def pool(cx, cy, r, color, peak, n=26):
    for i in range(n):
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*(1-i/n):.0f}" fill="{color}" fill-opacity="{peak/n:.4f}"/>')


pool(300, 140, 360, "#2f6bff", 0.30)
pool(1000, 320, 380, "#8b5cf6", 0.28)
pool(700, 20, 240, "#06b6d4", 0.14)

# pegboard dots
for gx in range(20, W, 22):
    for gy in range(20, H, 22):
        a(f'<rect x="{gx}" y="{gy}" width="1.8" height="1.8" fill="#8aa4d6" fill-opacity="0.14"/>')


def pin(x, y, color="#ff5d5d"):
    a(f'<circle cx="{x}" cy="{y+2}" r="7" fill="#000" fill-opacity="0.35"/>')
    a(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{color}"/>')
    a(f'<circle cx="{x-2}" cy="{y-2}" r="2" fill="#fff" fill-opacity="0.55"/>')


# ---------------- red strings (drawn first, under the paper) ----------------
a('<path d="M705 118 C 760 160, 790 220, 862 214" fill="none" stroke="#ff5d5d" stroke-width="2.6"/>')
a('<path d="M1024 266 C 990 300, 960 300, 930 272" fill="none" stroke="#ff5d5d" stroke-width="2.2" stroke-opacity="0.8"/>')

# ---------------- name card (left) ----------------
a('<g transform="rotate(-2 265 200)">')
a('<rect x="66" y="104" width="420" height="214" rx="12" fill="#000" fill-opacity="0.35"/>')
a('<rect x="60" y="96" width="420" height="214" rx="12" fill="#f4f1e8"/>')
a('<rect x="60" y="96" width="420" height="40" rx="12" fill="#1b2a4e"/><rect x="60" y="120" width="420" height="16" fill="#1b2a4e"/>')
a('<text x="82" y="122" font-family="Courier" font-size="15" font-weight="bold" fill="#9fb4e6">ANALYST ID  /  FINANCE + ML</text>')
a('<circle cx="448" cy="116" r="7" fill="#7ee787"/>')
a('<text x="80" y="198" font-family="Helvetica" font-size="62" font-weight="bold" fill="#14213d">Yojit Goyal</text>')
a('<rect x="82" y="212" width="120" height="5" rx="2.5" fill="#ffd33d"/><rect x="208" y="212" width="46" height="5" rx="2.5" fill="#ff5d5d"/><rect x="260" y="212" width="30" height="5" rx="2.5" fill="#2da44e"/>')
a('<text x="82" y="246" font-family="Courier" font-size="17" fill="#3a4a6b">data science · ML · LLM systems</text>')
a('<text x="82" y="270" font-family="Courier" font-size="17" fill="#3a4a6b">IIT Roorkee</text>')
a('<text x="82" y="298" font-family="Helvetica" font-size="15" font-style="italic" fill="#b3261e">every number comes with a receipt</text>')
random.seed(3)
bx = 352
for _ in range(22):
    wd = random.choice([1.5, 2, 3])
    a(f'<rect x="{bx}" y="262" width="{wd}" height="30" fill="#14213d"/>')
    bx += wd + 2
a('<path d="M96 88 v-26 a9 9 0 0 1 18 0 v40" fill="none" stroke="#9aa5b8" stroke-width="3.5"/>')
a('</g>')

# ---------------- pinned filing page (middle) ----------------
a('<g transform="rotate(2 645 190)">')
a('<rect x="526" y="52" width="250" height="300" rx="3" fill="#000" fill-opacity="0.35"/>')
a('<rect x="520" y="44" width="250" height="300" rx="3" fill="#fbfbf7"/>')
a('<text x="538" y="78" font-family="Courier" font-size="13" font-weight="bold" fill="#24292f">ACME CORP · FORM 10-K/A</text>')
a('<text x="538" y="96" font-family="Courier" font-size="11" fill="#6e7781">amended filing · page 3</text>')
a('<line x1="538" y1="106" x2="752" y2="106" stroke="#d0d7de"/>')
rows = [("Net sales", "1,180"), ("Cost of sales", "660"), ("Gross profit", "520"),
        ("Operating exp.", "240"), ("Interest", "18"), ("Net income", "215")]
for i, (lab, val) in enumerate(rows):
    y = 130 + i * 34
    if i % 2 == 1:
        a(f'<rect x="530" y="{y-17}" width="230" height="28" fill="#eef2fb"/>')
    a(f'<text x="538" y="{y}" font-family="Courier" font-size="13" fill="#24292f">{lab}</text>')
    a(f'<text x="752" y="{y}" font-family="Courier" font-size="14" fill="#24292f" text-anchor="end">{val}</text>')
a('<rect x="698" y="111" width="60" height="26" rx="3" fill="#ffd33d" fill-opacity="0.55"/>')
a('<rect x="696" y="109" width="64" height="30" rx="3" fill="none" stroke="#e5534b" stroke-width="2.6"/>')
a('<text x="538" y="330" font-family="Courier" font-size="10" fill="#8c959f">source: filing 0001-24-017 · p.3</text>')
pin(645, 52)
a('</g>')

# magnifier over the figure
a('<circle cx="722" cy="126" r="40" fill="#bcd0ff" fill-opacity="0.13" stroke="#d6e0ff" stroke-width="6"/>')
a('<circle cx="722" cy="126" r="40" fill="none" stroke="#000" stroke-opacity="0.25" stroke-width="2"/>')
a('<line x1="752" y1="157" x2="786" y2="196" stroke="#8b5a2b" stroke-width="11" stroke-linecap="round"/>')
a('<line x1="752" y1="157" x2="762" y2="169" stroke="#d6e0ff" stroke-width="9" stroke-linecap="round"/>')


# ---------------- sticky notes (right) ----------------
def sticky(x, y, w, h, color, rot, lines):
    cx, cy = x + w / 2, y + h / 2
    a(f'<g transform="rotate({rot} {cx} {cy})">')
    a(f'<rect x="{x+5}" y="{y+7}" width="{w}" height="{h}" fill="#000" fill-opacity="0.35"/>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="14" fill="#000" fill-opacity="0.07"/>')
    for i, (t, bold) in enumerate(lines):
        wt = "bold" if bold else "normal"
        a(f'<text x="{x+14}" y="{y+40+i*22}" font-family="Helvetica" font-size="16" font-weight="{wt}" font-style="italic" fill="#2b2b2b">{t}</text>')
    a('</g>')


sticky(830, 30, 156, 126, "#ffe27a", -4, [("latest filing", True), ("wins:", True), ("amendments", False), ("override", False)])
sticky(1008, 48, 156, 126, "#ffb3d1", 3, [("the model", False), ("only picks cells.", False), ("Python does", True), ("the math", True)])

# ---------------- answer card ----------------
a('<g transform="rotate(2 925 270)">')
a('<rect x="838" y="196" width="200" height="146" rx="6" fill="#000" fill-opacity="0.35" transform="translate(6,7)"/>')
a('<rect x="838" y="196" width="200" height="146" rx="6" fill="#f7f9ff"/>')
a('<rect x="838" y="196" width="200" height="34" rx="6" fill="#16213d"/><rect x="838" y="214" width="200" height="16" fill="#16213d"/>')
a('<text x="854" y="219" font-family="Courier" font-size="14" font-weight="bold" fill="#9fb4e6">ANSWER</text>')
a('<text x="854" y="278" font-family="Helvetica" font-size="52" font-weight="bold" fill="#14213d">1,180</text>')
a('<text x="854" y="304" font-family="Courier" font-size="13" fill="#2da44e">✓ page 3 · box attached</text>')
a('<text x="854" y="326" font-family="Courier" font-size="13" fill="#2da44e">✓ checked by Python</text>')
pin(938, 196, "#4f8cff")
a('</g>')

# ---------------- stamp ----------------
a('<g transform="rotate(-14 1124 304)">')
a('<circle cx="1124" cy="304" r="52" fill="none" stroke="#ff5d5d" stroke-width="5" stroke-opacity="0.9"/>')
a('<circle cx="1124" cy="304" r="43" fill="none" stroke="#ff5d5d" stroke-width="2" stroke-opacity="0.9"/>')
a('<text x="1124" y="302" font-family="Helvetica" font-size="14.5" font-weight="bold" fill="#ff5d5d" text-anchor="middle">GROUNDED</text>')
a('<text x="1124" y="320" font-family="Courier" font-size="11" font-weight="bold" fill="#ff5d5d" text-anchor="middle">EVIDENCE ✓</text>')
a('</g>')

# ---------------- skill chips ----------------
x = 66
for c in ["Python", "RAG", "XGBoost", "SHAP", "LLMs"]:
    wch = 14 + len(c) * 10
    a(f'<rect x="{x}" y="346" width="{wch}" height="28" rx="14" fill="#101a33" stroke="#3b5bdb" stroke-opacity="0.8"/>')
    a(f'<text x="{x+wch/2}" y="365" font-family="Courier" font-size="14" fill="#cfe0ff" text-anchor="middle">{c}</text>')
    x += wch + 10

a('</svg>')

svg = "\n".join(o)
open("src/banner.svg", "w", encoding="utf-8").write(svg)
page = fitz.open("src/banner.svg")[0]
page.get_pixmap(matrix=fitz.Matrix(2, 2)).save("evidence-wall.png")
print("ok")
