"""Build the two animated header images from jungle-monkey.jpg (needs Pillow).

  python src/make_hero.py
Writes src/desk.svg (the desk scene, alive) and src/hero.svg (3D name + ASCII portrait).
"""
import base64
from html import escape
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance

SRC = Path(__file__).parent
JPG = SRC.parent / "jungle-monkey.jpg"
MONO = 'font-family="Consolas,Menlo,monospace"'
FONT = {
    "Y": "10001 10001 01010 00100 00100 00100 00100", "O": "01110 10001 10001 10001 10001 10001 01110",
    "J": "00111 00010 00010 00010 00010 10010 01100", "I": "11111 00100 00100 00100 00100 00100 11111",
    "T": "11111 00100 00100 00100 00100 00100 00100", "G": "01110 10001 10000 10111 10001 10001 01110",
    "A": "01110 10001 10001 11111 10001 10001 10001", "L": "10000 10000 10000 10000 10000 10000 11111",
}


def save(name, svg):
    (SRC / name).write_text(svg, encoding="utf-8", newline="\n")
    print(name, len(svg) // 1024, "KB")


def desk():
    w, h = 1728, 576          # coordinates below are in this frame
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>'
         '.f{animation:f 6s ease-in-out infinite}.s{animation:s 5s ease-out infinite}.b{animation:b 3s ease-in-out infinite}.t{animation:b 4s steps(2) infinite}'
         '@keyframes f{0%,100%{opacity:.1}30%{opacity:1}60%{opacity:.5;transform:translate(16px,-20px)}}'
         '@keyframes s{0%{opacity:0;transform:translateY(12px)}40%{opacity:.5}100%{opacity:0;transform:translateY(-42px)}}'
         '@keyframes b{50%{opacity:.1}}'
         '@media(prefers-reduced-motion:reduce){.f,.s,.b,.t{animation:none}.s{opacity:0}}</style>'
         '<defs><radialGradient id="g"><stop stop-color="#f3ff8a"/><stop offset=".3" stop-color="#dcf25a" stop-opacity=".6"/><stop offset="1" stop-color="#dcf25a" stop-opacity="0"/></radialGradient></defs>'
         f'<image width="{w}" height="{h}" preserveAspectRatio="none" href="data:image/jpeg;base64,{base64.b64encode(JPG.read_bytes()).decode()}"/>']
    flies = [(40, 250), (95, 90), (150, 260), (215, 215), (262, 120), (285, 175), (350, 200), (20, 160),
             (1425, 130), (1470, 250), (1520, 120), (1545, 290), (1600, 250), (1640, 130), (1690, 220), (1440, 320)]
    for i, (x, y) in enumerate(flies):
        s.append(f'<circle class="f" style="animation-delay:-{i * 1.7 % 6:.1f}s" cx="{x}" cy="{y}" r="{8 + i % 3 * 2}" fill="url(#g)"/>')
    for i, (x, y) in enumerate([(455, 40), (520, 62), (610, 30), (655, 70), (745, 85), (800, 60), (965, 95)]):
        s.append(f'<rect class="t" style="animation-delay:-{i * .9 % 4:.1f}s" x="{x}" y="{y}" width="3" height="3" fill="#eaf1ff"/>')
    for i, x in enumerate((362, 382, 402)):
        s.append(f'<path class="s" style="animation-delay:-{i * 1.6:.1f}s" d="M{x} 428q-12-14 0-28t0-28" fill="none" stroke="#f1e6dc" stroke-width="5" stroke-linecap="round" opacity="0"/>')
    s.append('<g fill="none" stroke-width="4"><rect class="b" x="502" y="196" width="45" height="20" rx="5" stroke="#fff09a"/>'
             '<rect class="b" style="animation-delay:-1.5s" x="586" y="243" width="44" height="22" rx="5" stroke="#ff9aa8"/>'
             '<rect class="b" style="animation-delay:-.8s" x="726" y="207" width="109" height="82" rx="7" stroke="#a5fbff"/></g></svg>')
    save("desk.svg", "".join(s))


def wordmark(text, x, y, px):
    cells = [(x + (i * 6 + c) * px, y + r * px) for i, ch in enumerate(text)
             for r, row in enumerate(FONT[ch].split()) for c, bit in enumerate(row) if bit == "1"]
    layer = lambda off: "".join(f"M{cx + off} {cy + off}h{px}v{px}h-{px}z" for cx, cy in cells)
    depth = 9
    side = "".join(f'<path d="{layer(k)}" fill="{"#0c3f4a" if k > 5 else "#14788a"}"/>' for k in range(depth, 0, -1))
    return side + f'<path d="{layer(0)}" fill="url(#face)"/>'


# outline of the monkey in the 1728-wide frame, so the monitor behind it drops out
HEAD = [(1050, 158), (1085, 144), (1130, 153), (1165, 178), (1177, 203), (1192, 206), (1196, 235), (1180, 270),
        (1235, 292), (1258, 330), (1268, 372), (1000, 372), (1040, 338), (1032, 334), (1002, 328), (990, 305),
        (1000, 280), (1014, 256), (1002, 236), (1004, 212), (1022, 185)]


def portrait(x, y, cols, cw, lh):
    im = Image.open(JPG).convert("RGB")
    k = im.width / 1728
    box = [round(v * k) for v in (975, 134, 1265, 372)]
    mask = Image.new("L", im.size)
    ImageDraw.Draw(mask).polygon([(px * k, py * k) for px, py in HEAD], fill=255)
    im = im.point([round(255 * (v / 255) ** 0.55) for v in range(256)] * 3)      # lift the dark fur
    im = Image.composite(im, Image.new("RGB", im.size), mask).crop(box)
    rows = round(cols * cw * im.height / im.width / lh)
    im = ImageEnhance.Color(im).enhance(1.5).resize((cols, rows), Image.LANCZOS)
    ramp = " .:-=+*#%@"
    pal = im.quantize(24)
    rgb = pal.convert("RGB")
    out = []
    for r in range(rows):
        c = 0
        while c < cols:
            start, key = c, pal.getpixel((c, r))
            chars = ""
            while c < cols and pal.getpixel((c, r)) == key:
                chars += ramp[min(9, int(sum(im.getpixel((c, r))) / 765 * 11))]
                c += 1
            if chars.strip():
                col = "#%02x%02x%02x" % tuple(min(255, int(v * 1.15) + 18) for v in rgb.getpixel((start, r)))
                # textLength pins the grid whatever monospace font the viewer has
                out.append(f'<text x="{x + start * cw:.1f}" y="{y + r * lh:.1f}" textLength="{len(chars) * cw:.1f}" lengthAdjust="spacingAndGlyphs" fill="{col}">{escape(chars)}</text>')
    return f'<g font-size="{lh * 1.08:.1f}" font-weight="bold" xml:space="preserve">{"".join(out)}</g>', rows * lh


def hero():
    w, h = 1200, 430
    art, art_h = portrait(706, 34, 88, 5.1, 9)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {MONO}><style>'
         '.c{animation:c 1.1s steps(1) infinite}.l{animation:l 7s linear infinite}'
         '@keyframes c{50%{opacity:0}}@keyframes l{from{transform:translateY(-40px)}to{transform:translateY(430px)}}'
         '@media(prefers-reduced-motion:reduce){.c,.l{animation:none}.l{opacity:0}}</style><defs>'
         '<linearGradient id="face" gradientUnits="userSpaceOnUse" x1="56" y1="60" x2="480" y2="270"><stop stop-color="#e9fffb"/><stop offset=".55" stop-color="#5eead4"/><stop offset="1" stop-color="#ffd36b"/></linearGradient>'
         '<linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0b1030"/><stop offset="1" stop-color="#0b2a2c"/></linearGradient>'
         '<linearGradient id="scan" x2="0" y2="1"><stop stop-color="#5eead4" stop-opacity="0"/><stop offset="1" stop-color="#5eead4" stop-opacity=".22"/></linearGradient>'
         f'<clipPath id="clip"><rect x="700" y="24" width="460" height="{h - 48}"/></clipPath></defs>'
         f'<rect width="{w}" height="{h}" rx="14" fill="url(#bg)"/>',
         wordmark("YOJIT", 56, 56, 13), wordmark("GOYAL", 56, 176, 13),
         f'<text x="56" y="328" font-size="21" fill="#f4f7ff">IIT Roorkee · Data Science · ML · LLM Systems</text>'
         '<text x="56" y="366" font-size="18" fill="#5eead4">&gt; every answer shows its proof</text>'
         '<rect class="c" x="362" y="350" width="10" height="20" fill="#5eead4"/>',
         art, '<g clip-path="url(#clip)"><rect class="l" x="700" width="460" height="40" fill="url(#scan)"/></g></svg>']
    print("portrait height", art_h)
    save("hero.svg", "".join(s))


desk()
hero()
