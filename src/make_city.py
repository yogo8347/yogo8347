"""Draw the last year of GitHub contributions as a night city in the jungle.

  python src/make_city.py            fetch live data, write src/city.svg
  python src/make_city.py --check    self-check of the parser, no network

Standard library only. Any fetch or parse problem raises before the old svg is touched.
"""
import math
import re
import sys
import urllib.request
from datetime import date
from pathlib import Path

USER = "yogo8347"
OUT = Path(__file__).with_name("city.svg")
W, H = 1200, 560
A, B = 17, 6.4            # half width and half height of one day tile
OX, OY = 150, 92          # where the first day sits
SKY = 215                 # height of the tallest tower


def parse(html):
    """[(date, count)] in order, from GitHub's public contribution calendar."""
    days = {}
    for tag in re.findall(r"<td[^>]*data-date=[^>]*>", html):
        days[re.search(r'\bid="([^"]+)"', tag)[1]] = re.search(r'data-date="([^"]+)"', tag)[1]
    counts = {i: 0 if n == "No" else int(n.replace(",", ""))
              for i, n in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>\s*(No|[\d,]+) contribution', html)}
    if len(days) < 300 or days.keys() - counts.keys():
        raise ValueError(f"calendar markup changed: {len(days)} days, {len(counts)} counts")
    return sorted((date.fromisoformat(d), counts[i]) for i, d in days.items())


def poly(pts, fill, extra=""):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}"{extra}/>'


def tower(x, y, h, seed, best):
    a, b = A * 0.86, B * 0.86
    left, right, roof = ("#8a5a12", "#c98a1c", "#ffd36b") if best else ("#0f4f5c", "#17788a", "#5eead4")
    s = [poly([(x - a, y), (x, y + b), (x, y + b - h), (x - a, y - h)], left),
         poly([(x, y + b), (x + a, y), (x + a, y - h), (x, y + b - h)], right),
         poly([(x - a, y - h), (x, y + b - h), (x + a, y - h), (x, y - b - h)], roof)]
    for r in range(int((h - 6) // 9)):
        top = y - h + 5 + r * 9
        for side in (-1, 1):
            for c in (0.22, 0.62):
                k = (seed * 31 + r * 17 + side * 7 + int(c * 10) * 13) % 11
                if k < 4:
                    continue                       # an unlit window
                x0, x1 = x + side * a * c, x + side * a * (c + 0.2)
                y0, y1 = top + b * (1 - c), top + b * (0.8 - c)
                blink = f' class="w" style="animation-delay:-{seed % 7 + r % 5}s"' if k == 4 else ""
                s.append(poly([(x0, y0), (x1, y1), (x1, y1 + 4), (x0, y0 + 4)], "#fff3c4", blink))
    return "".join(s)


def tree(x, y, k):
    h = 9 + k % 6
    return (poly([(x - 5, y), (x + 5, y), (x, y - h)], "#1f6b45")
            + poly([(x, y), (x + 5, y), (x, y - h)], "#154d33"))


def draw(days):
    first = days[0][0].toordinal()
    best_day, best = max(days, key=lambda d: d[1])
    total, active = sum(n for _, n in days), sum(n > 0 for _, n in days)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="Consolas,Menlo,monospace">'
         '<style>.w{animation:w 7s steps(1) infinite}.f{animation:f 5s ease-in-out infinite}'
         '@keyframes w{60%{opacity:.12}85%{opacity:1}}@keyframes f{50%{opacity:.1;transform:translate(9px,-12px)}}'
         '@media(prefers-reduced-motion:reduce){.w,.f{animation:none}}</style>'
         '<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#0b1030"/><stop offset="1" stop-color="#0b2a2c"/></linearGradient>'
         '<radialGradient id="moon"><stop stop-color="#fff6d6" stop-opacity=".35"/><stop offset="1" stop-color="#fff6d6" stop-opacity="0"/></radialGradient></defs>'
         f'<rect width="{W}" height="{H}" rx="14" fill="url(#sky)"/>']
    for i in range(90):
        s.append(f'<rect x="{(i * 137 + 40) % W}" y="{(i * 71 + 13) % 270}" width="2" height="2" fill="#dbe7ff" opacity="{.2 + i % 5 * .13:.2f}"/>')
    s.append('<circle cx="760" cy="92" r="95" fill="url(#moon)"/><circle cx="760" cy="92" r="30" fill="#fff1c9"/>'
             '<circle cx="751" cy="85" r="5" fill="#e8d6a2"/><circle cx="769" cy="100" r="7" fill="#e8d6a2"/>')

    def spot(week, dow):
        return OX + (week - dow) * A, OY + (week + dow) * B

    weeks = (days[-1][0].toordinal() - first) // 7 + 1
    # island under the city
    l, t, r, b = spot(-.8, 6.8), spot(-.8, -.8), spot(weeks - .2, -.8), spot(weeks - .2, 6.8)
    drop = 16
    s.append(poly([l, b, (b[0], b[1] + drop), (l[0], l[1] + drop)], "#0a2420"))
    s.append(poly([b, r, (r[0], r[1] + drop), (b[0], b[1] + drop)], "#0d302a"))
    s.append(poly([l, t, r, b], "#10392f"))

    label = ""
    # painter's order: far tiles first
    for d, n in sorted(days, key=lambda e: (sum(divmod(e[0].toordinal() - first, 7)), e[0])):
        i = d.toordinal() - first
        week, dow = divmod(i, 7)
        x, y = spot(week, dow)
        s.append(poly([(x - A * .9, y), (x, y + B * .9), (x + A * .9, y), (x, y - B * .9)], "#164a3b" if i % 2 else "#184f3f"))
        if n:
            h = 14 + (SKY - 14) * math.log1p(n) / math.log1p(best)
            s.append(f"<g><title>{d}: {n}</title>{tower(x, y, h, i, d == best_day)}</g>")
            if d == best_day:
                label = (f'<path d="M{x:.0f} {y - h - 8:.0f}v-20" stroke="#ffd36b" stroke-width="2"/>'
                         f'<text x="{x:.0f}" y="{y - h - 54:.0f}" text-anchor="middle" font-size="20" font-weight="bold" fill="#ffd36b">{n} in one day</text>'
                         f'<text x="{x:.0f}" y="{y - h - 35:.0f}" text-anchor="middle" font-size="15" fill="#c9d6f5">{d.day} {d:%b}</text>')
        elif i * 7919 % 13 < 3:
            s.append(tree(x, y, i))
        if d.day == 1:
            mx, my = spot(week, 7.6)
            s.append(f'<text x="{mx - 4:.0f}" y="{my + 26:.0f}" text-anchor="end" font-size="14" fill="#8fb8ac">{d:%b}</text>')
    s.append(label)
    for i in range(16):
        x, y = spot(i * 3.4, i * 5 % 7)
        s.append(f'<circle class="f" style="animation-delay:-{i * 1.3 % 5:.1f}s" cx="{x:.0f}" cy="{y - 24 - i % 4 * 9:.0f}" r="2.4" fill="#e4f56a"/>')
    s.append(f'<text x="48" y="414" font-size="52" font-weight="bold" fill="#f4f7ff">{total:,}</text>'
             '<text x="48" y="444" font-size="19" fill="#c9d6f5">contributions in the last year</text>'
             f'<text x="48" y="474" font-size="17" fill="#5eead4">{active} active days</text>'
             '<text x="48" y="520" font-size="14" fill="#8fb8ac">one tower per active day, height on a log scale</text></svg>')
    return "".join(s)


def check():
    cell = '<td data-date="{}" id="d{}" data-level="0"></td><tool-tip id="t" for="d{}" class="x">{} on x.</tool-tip>'
    words = {0: "1,204 contributions", 1: "1 contribution"}
    start = date(2026, 1, 1).toordinal()
    html = "".join(cell.format(date.fromordinal(start + i), i, i, words.get(i, "No contributions")) for i in range(365))
    days = parse(html)
    assert [n for _, n in days[:3]] == [1204, 1, 0] and len(days) == 365
    assert "1,205" in draw(days)
    draw([(d, 0) for d, _ in days])                # an empty year must not divide by zero
    try:
        parse("<html></html>")
    except ValueError:
        return print("ok")
    raise AssertionError("bad markup was accepted")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        with urllib.request.urlopen(f"https://github.com/users/{USER}/contributions", timeout=30) as r:
            svg = draw(parse(r.read().decode()))
        OUT.write_text(svg, encoding="utf-8", newline="\n")
        print(f"wrote {OUT}")
