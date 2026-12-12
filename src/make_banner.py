"""Builds banner.png: an 'evidence board' for the profile README (rendered with PyMuPDF)."""
import random
import fitz

random.seed(7)
W, H = 1200, 400
o = []
a = o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a(f'<rect width="{W}" height="{H}" fill="#0b0f1a"/>')

# soft colour pools, stacked translucent circles
def pool(cx, cy, r, color, peak, n=26):
    for i in range(n):
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*(1-i/n):.0f}" fill="{color}" fill-opacity="{peak/n:.4f}"/>')
pool(240, 120, 330, "#2f6bff", 0.34)
pool(980, 330, 380, "#8b5cf6", 0.30)
pool(700, 40, 230, "#06b6d4", 0.16)

# dotted grid
for gx in range(20, W, 24):
    for gy in range(20, H, 24):
        a(f'<rect x="{gx}" y="{gy}" width="1.6" height="1.6" fill="#8aa4d6" fill-opacity="0.16"/>')

# ---- table (right) ----
tx, ty = 600, 34
cw, ch = 112, 38
cols = ["", "2020", "2021", "2022", "2023"]
rows = [
    ("Net sales",      ["1,020", "1,050", "1,200", "1,180"]),
    ("Cost of sales",  ["  560", "  590", "  640", "  660"]),
    ("Gross profit",   ["  460", "  460", "  560", "  520"]),
    ("Operating exp.", ["  205", "  210", "  230", "  240"]),
    ("Net income",     ["  178", "  190", "  230", "  215"]),
]
a(f'<rect x="{tx-14}" y="{ty-14}" width="{cw*5+28}" height="{ch*6+28}" rx="10" fill="#0f1628" fill-opacity="0.92" stroke="#2a3a66"/>')
for ci, c in enumerate(cols):
    anchor = "" if ci == 0 else 'text-anchor="end"'
    xx = tx + ci*cw + (12 if ci == 0 else cw-12)
    a(f'<text x="{xx}" y="{ty+25}" font-family="Courier" font-size="15" fill="#6f86bf" {anchor}>{c}</text>')
a(f'<line x1="{tx}" y1="{ty+ch}" x2="{tx+cw*5}" y2="{ty+ch}" stroke="#2a3a66"/>')
cell_pos = {}
for ri, (label, vals) in enumerate(rows):
    y = ty + ch*(ri+1)
    if ri % 2 == 1:
        a(f'<rect x="{tx}" y="{y}" width="{cw*5}" height="{ch}" fill="#16203a" fill-opacity="0.6"/>')
    a(f'<text x="{tx+12}" y="{y+25}" font-family="Courier" font-size="16" fill="#b6c4e6">{label}</text>')
    for vi, v in enumerate(vals):
        x = tx + (vi+1)*cw + cw - 12
        a(f'<text x="{x}" y="{y+25}" font-family="Courier" font-size="17" fill="#e8eefc" text-anchor="end">{v.strip()}</text>')
        cell_pos[(ri, vi)] = (tx+(vi+1)*cw+6, y+6, cw-12, ch-12)

def box(ri, vi, color, fill, width=2.5):
    x, y, w, h = cell_pos[(ri, vi)]
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" fill-opacity="0.28" stroke="{color}" stroke-width="{width}"/>')
    return (x, y, w, h)

# two picked cells (net sales 2022 -> 2023): highlighted, plus red evidence box on the answer cell
c1 = box(0, 2, "#ffd33d", "#ffd33d")
c2 = box(0, 3, "#ff5d5d", "#ff5d5d", 3)
# tags
a(f'<rect x="{c1[0]+c1[2]-34}" y="{c1[1]-12}" width="34" height="16" rx="8" fill="#ffd33d"/><text x="{c1[0]+c1[2]-17}" y="{c1[1]}" font-family="Helvetica" font-size="11" font-weight="bold" fill="#241a00" text-anchor="middle">c1</text>')
a(f'<rect x="{c2[0]+c2[2]-34}" y="{c2[1]-12}" width="34" height="16" rx="8" fill="#ff5d5d"/><text x="{c2[0]+c2[2]-17}" y="{c2[1]}" font-family="Helvetica" font-size="11" font-weight="bold" fill="#2a0000" text-anchor="middle">c2</text>')

# ---- calculation chip (bottom right) ----
cx, cy = tx + 40, ty + ch*6 + 40
a(f'<rect x="{cx}" y="{cy}" width="{cw*5-80}" height="52" rx="10" fill="#0f1628" stroke="#3b82f6" stroke-opacity="0.8"/>')
a(f'<text x="{cx+20}" y="{cy+22}" font-family="Courier" font-size="13" fill="#6f86bf">python</text>')
a(f'<text x="{cx+20}" y="{cy+43}" font-family="Courier" font-size="19" fill="#e8eefc">c2 - c1  =  <tspan fill="#7ee787" font-weight="bold">-20</tspan></text>')
a(f'<rect x="{cx+cw*5-80-190}" y="{cy+14}" width="170" height="24" rx="12" fill="#12331f" stroke="#7ee787" stroke-opacity="0.7"/>')
a(f'<text x="{cx+cw*5-80-105}" y="{cy+31}" font-family="Helvetica" font-size="12" font-weight="bold" fill="#7ee787" text-anchor="middle">EVIDENCE ATTACHED</text>')
# connector lines from cells to the chip
a(f'<path d="M{c1[0]+c1[2]/2} {c1[1]+c1[3]} V{cy-18} H{cx+60} V{cy}" fill="none" stroke="#ffd33d" stroke-width="2" stroke-dasharray="5 4"/>')
a(f'<path d="M{c2[0]+c2[2]/2} {c2[1]+c2[3]} V{cy-10} H{cx+90} V{cy}" fill="none" stroke="#ff5d5d" stroke-width="2" stroke-dasharray="5 4"/>')

# ---- name (left) ----
a('<text x="64" y="146" font-family="Helvetica" font-size="84" font-weight="bold" fill="#f4f7ff">Yojit</text>')
a('<text x="64" y="232" font-family="Helvetica" font-size="84" font-weight="bold" fill="#f4f7ff">Goyal</text>')
a('<rect x="66" y="256" width="150" height="6" rx="3" fill="#ffd33d"/><rect x="224" y="256" width="60" height="6" rx="3" fill="#ff5d5d"/><rect x="292" y="256" width="40" height="6" rx="3" fill="#7ee787"/>')
a('<text x="66" y="294" font-family="Courier" font-size="21" fill="#9fb4e6">data science · ML · LLM systems</text>')
a('<text x="66" y="326" font-family="Courier" font-size="19" fill="#6f86bf">IIT Roorkee</text>')
a('<text x="66" y="358" font-family="Courier" font-size="19" fill="#7ee787">&gt; every number comes with a receipt</text>')
a('</svg>')

svg = "\n".join(o)
open("src/banner.svg", "w", encoding="utf-8").write(svg)
page = fitz.open("src/banner.svg")[0]
page.get_pixmap(matrix=fitz.Matrix(2, 2)).save("evidence-banner.png")
print("ok")
