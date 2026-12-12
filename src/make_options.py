"""Extra banner styles for comparison (rendered with PyMuPDF).

  python src/make_options.py <output_dir>
Writes option_isometric.png and option_terminal.png.
"""
import sys

import fitz

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
W, H = 1200, 400


def render(svg, name):
    path = f"{OUT}/{name}.svg"
    open(path, "w", encoding="utf-8").write(svg)
    fitz.open(path)[0].get_pixmap(matrix=fitz.Matrix(2, 2)).save(f"{OUT}/{name}.png")


def pool_svg(cx, cy, r, color, peak, n=26):
    return "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r*(1-i/n):.0f}" fill="{color}" fill-opacity="{peak/n:.4f}"/>' for i in range(n)
    )


def dots():
    return "".join(
        f'<rect x="{x}" y="{y}" width="1.8" height="1.8" fill="#8aa4d6" fill-opacity="0.12"/>'
        for x in range(20, W, 22) for y in range(20, H, 22)
    )


# ============================ Option: isometric pipeline ============================
def isometric():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#0a0e1c"/>',
         pool_svg(260, 150, 340, "#2f6bff", 0.30), pool_svg(980, 260, 360, "#8b5cf6", 0.30), dots()]
    # name block
    s.append('<text x="64" y="150" font-family="Helvetica" font-size="78" font-weight="bold" fill="#f4f7ff">Yojit</text>')
    s.append('<text x="64" y="228" font-family="Helvetica" font-size="78" font-weight="bold" fill="#f4f7ff">Goyal</text>')
    s.append('<rect x="66" y="250" width="110" height="6" rx="3" fill="#ffd33d"/><rect x="184" y="250" width="50" height="6" rx="3" fill="#ff5d5d"/><rect x="242" y="250" width="34" height="6" rx="3" fill="#7ee787"/>')
    s.append('<text x="66" y="296" font-family="Courier" font-size="19" fill="#9fb4e6">data science · ML · LLM systems</text>')
    s.append('<text x="66" y="324" font-family="Courier" font-size="17" fill="#6f86bf">IIT Roorkee</text>')
    s.append('<text x="66" y="356" font-family="Courier" font-size="17" fill="#7ee787">&gt; every number comes with a receipt</text>')

    def slab(ox, oy, body, label, glow=None):
        t = f'matrix(0.866 0.5 -0.866 0.5 {ox} {oy})'
        out = []
        if glow:
            out.append(pool_svg(ox + 12, oy + 56, 120, glow, 0.35, 16))
        # thickness + shadow
        out.append(f'<g transform="translate(0,16)" opacity="0.55"><g transform="{t}"><rect width="120" height="90" fill="#000"/></g></g>')
        out.append(f'<g transform="translate(0,9)"><g transform="{t}"><rect width="120" height="90" fill="#1b2750"/></g></g>')
        out.append(f'<g transform="{t}">{body}</g>')
        out.append(f'<text x="{ox+13}" y="{oy+136}" font-family="Courier" font-size="14" fill="#9fb4e6" text-anchor="middle">{label}</text>')
        return "".join(out)

    pdf = ('<rect width="120" height="90" fill="#f7f9ff"/><rect width="120" height="14" fill="#1b2a4e"/>'
           + "".join(f'<rect x="10" y="{24+i*10}" width="{70 if i%3 else 96}" height="3.5" fill="#c3cde6"/>' for i in range(6))
           + '<rect x="10" y="64" width="44" height="9" fill="#ffd33d" fill-opacity="0.8"/>')
    cells = '<rect width="120" height="90" fill="#101a33"/>'
    for r in range(4):
        for c in range(4):
            col = "#1c2b52"
            if (r, c) == (1, 2): col = "#ffd33d"
            if (r, c) == (1, 3): col = "#ff5d5d"
            cells += f'<rect x="{6+c*28}" y="{6+r*21}" width="24" height="17" rx="2" fill="{col}"/>'
    code = ('<rect width="120" height="90" fill="#0b1226"/>'
            '<text x="10" y="26" font-family="Courier" font-size="11" fill="#7ee787">c2 - c1</text>'
            '<text x="10" y="46" font-family="Courier" font-size="11" fill="#9fb4e6">safe_eval(expr)</text>'
            '<text x="10" y="66" font-family="Courier" font-size="11" fill="#d2a8ff">no model math</text>')
    ans = ('<rect width="120" height="90" fill="#12331f"/><rect x="3" y="3" width="114" height="84" fill="none" stroke="#7ee787" stroke-width="2"/>'
           '<text x="60" y="52" font-family="Helvetica" font-size="34" font-weight="bold" fill="#eafff0" text-anchor="middle">-20</text>'
           '<text x="60" y="74" font-family="Courier" font-size="10" fill="#7ee787" text-anchor="middle">+ evidence box</text>')
    xs = [560, 730, 900, 1070]
    ys = [190, 150, 190, 150]
    # arrows first (under slabs)
    for i in range(3):
        x1, y1 = xs[i] + 98, ys[i] + 60
        x2, y2 = xs[i + 1] - 66, ys[i + 1] + 52
        s.append(f'<path d="M{x1} {y1} C {x1+36} {y1-10}, {x2-36} {y2+10}, {x2} {y2}" fill="none" stroke="#58a6ff" stroke-width="2.4" stroke-dasharray="6 5"/>')
        s.append(f'<circle cx="{x2}" cy="{y2}" r="4.5" fill="#58a6ff"/>')
    s += [slab(xs[0], ys[0], pdf, "filing (PDF)"), slab(xs[1], ys[1], cells, "table cells"),
          slab(xs[2], ys[2], code, "python math"), slab(xs[3], ys[3], ans, "answer + proof", "#7ee787")]
    s.append('</svg>')
    return "".join(s)


# ============================ Option: terminal ============================
def terminal():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
         f'<rect width="{W}" height="{H}" fill="#070a14"/>',
         pool_svg(220, 120, 360, "#2f6bff", 0.26), pool_svg(1000, 300, 380, "#8b5cf6", 0.26), dots()]
    s.append('<rect x="60" y="40" width="1080" height="320" rx="12" fill="#000" fill-opacity="0.45" transform="translate(8,10)"/>')
    s.append('<rect x="60" y="40" width="1080" height="320" rx="12" fill="#0d1322" stroke="#26345c"/>')
    s.append('<rect x="60" y="40" width="1080" height="38" rx="12" fill="#151d36"/><rect x="60" y="64" width="1080" height="14" fill="#151d36"/>')
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        s.append(f'<circle cx="{86+i*24}" cy="59" r="7" fill="{c}"/>')
    s.append('<text x="600" y="64" font-family="Courier" font-size="14" fill="#6f86bf" text-anchor="middle">yojit@roorkee: ~/grounded-financial-rag</text>')
    L = [
        (110, "#7ee787", "$", "#e8eefc", "whoami"),
        (138, None, "", "#ffd33d", "Yojit Goyal  ·  IIT Roorkee  ·  data science, ML, LLM systems"),
        (176, "#7ee787", "$", "#e8eefc", 'python run.py --q "how did net sales change in 2023?"'),
        (204, None, "", "#9fb4e6", "[1/4] table engine      parsed 10-K/A  →  1,200 (2022)   1,180 (2023)"),
        (228, None, "", "#9fb4e6", "[2/4] LLM picks cells   c1 = net sales 2022   c2 = net sales 2023"),
        (252, None, "", "#9fb4e6", "[3/4] python            c2 - c1 = -20          (no model arithmetic)"),
        (276, None, "", "#9fb4e6", "[4/4] evidence          page 3  ·  box attached  ·  injection check passed"),
        (314, None, "", "#7ee787", "answer: -20          ✓ grounded"),
    ]
    for y, pc, p, col, txt in L:
        x = 90
        if p:
            s.append(f'<text x="{x}" y="{y}" font-family="Courier" font-size="19" font-weight="bold" fill="{pc}">{p}</text>'); x += 28
        big = y == 314
        weight = 'font-weight="bold"' if big else ""
        s.append(f'<text x="{x}" y="{y}" font-family="Courier" font-size="{21 if big else 18}" {weight} fill="{col}">{txt}</text>')
    s.append('<rect x="90" y="332" width="12" height="20" fill="#7ee787"/>')
    s.append('<rect x="930" y="290" width="170" height="46" rx="23" fill="#12331f" stroke="#7ee787" stroke-opacity="0.8"/>')
    s.append('<text x="1020" y="320" font-family="Helvetica" font-size="17" font-weight="bold" fill="#7ee787" text-anchor="middle">GROUNDED  ✓</text>')
    s.append('</svg>')
    return "".join(s)


render(isometric(), "option_isometric")
render(terminal(), "option_terminal")
print("ok")
