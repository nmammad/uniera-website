"""World map (Natural Earth via world-atlas, public domain) -> SVG paths, equirectangular, cropped to 75N..56S."""
import json
import pathlib

SRC = pathlib.Path(__file__).resolve().parent / "vendor" / "countries-110m.json"
W, H = 1000, 460
LAT_TOP, LAT_BOT = 78, -56

# Where our students come from (we support anywhere remotely; these are highlighted).
STUDENT_COUNTRIES = [
    "United States of America", "Canada", "Mexico", "Brazil", "Colombia", "United Kingdom", "Germany", "France",
    "Netherlands", "Italy", "Spain", "Poland", "Turkey", "Azerbaijan", "Georgia", "Armenia", "Kazakhstan",
    "Uzbekistan", "Kyrgyzstan", "Tajikistan", "Turkmenistan", "Russia", "Ukraine", "Moldova", "Belarus",
    "United Arab Emirates", "Saudi Arabia", "Qatar", "Kuwait", "Oman", "Egypt", "Morocco", "Nigeria", "Kenya",
    "Ghana", "India", "Pakistan", "Bangladesh", "Nepal", "Sri Lanka", "South Korea", "Japan", "China", "Mongolia",
    "Vietnam", "Thailand", "Indonesia", "Malaysia", "Philippines", "Australia",
]
# (label, lon, lat)
HQ = ("Chicago, USA", -87.63, 41.88)
FROM = [("Baku", 49.87, 40.41), ("Almaty", 76.95, 43.24), ("Tashkent", 69.24, 41.30), ("Seoul", 126.98, 37.57),
        ("Hanoi", 105.85, 21.03), ("Istanbul", 28.98, 41.01), ("Delhi", 77.21, 28.61), ("Lagos", 3.38, 6.52),
        ("São Paulo", -46.63, -23.55), ("Tbilisi", 44.79, 41.72), ("Moscow", 37.62, 55.76), ("Los Angeles", -118.24, 34.05)]
TO = [("Boston", -71.06, 42.36), ("Palo Alto", -122.14, 37.44), ("New York", -74.0, 40.71), ("London", -0.13, 51.51),
      ("Hong Kong", 114.17, 22.32), ("Toronto", -79.38, 43.65), ("Edinburgh", -3.19, 55.95), ("Chicago", -87.63, 41.88)]
ROUTES = [(0, 1), (1, 0), (2, 3), (3, 2), (4, 5), (5, 6), (6, 2), (7, 3), (8, 7), (9, 4), (10, 3), (11, 0), (0, 4), (3, 1)]


def xy(lon, lat):
    return (lon + 180) / 360 * W, (LAT_TOP - lat) / (LAT_TOP - LAT_BOT) * H


def _arcs(topo):
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    out = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx
            y += dy
            pts.append((x * sx + tx, y * sy + ty))
        out.append(pts)
    return out


def _ring(arcs, idx):
    pts = []
    for i in idx:
        a = arcs[i] if i >= 0 else list(reversed(arcs[~i]))
        pts.extend(a if not pts else a[1:])
    return pts


def _path(rings):
    d = []
    for r in rings:
        prev = None
        seg = []
        for lon, lat in r:
            if lat < LAT_BOT - 2:
                continue
            if prev is not None and abs(lon - prev) > 180:      # dateline: break the line
                d.append(seg)
                seg = []
            seg.append(xy(lon, max(min(lat, LAT_TOP), LAT_BOT)))
            prev = lon
        d.append(seg)
    return " ".join("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in s) + "Z" for s in d if len(s) > 2)


def svg() -> str:
    topo = json.loads(SRC.read_text(encoding="utf-8"))
    arcs = _arcs(topo)
    parts = []
    for g in topo["objects"]["countries"]["geometries"]:
        name = g["properties"]["name"]
        if name in ("Antarctica", "Fr. S. Antarctic Lands"):
            continue
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]] if g["type"] == "Polygon" else []
        rings = [_ring(arcs, r) for p in polys for r in p]
        cls = "c on" if name in STUDENT_COUNTRIES else "c"
        label = {"United States of America": "United States", "Turkey": "Türkiye"}.get(name, name)
        parts.append(f'<path class="{cls}" data-name="{label}" d="{_path(rings)}"/>')
    routes = []
    for i, (a, b) in enumerate(ROUTES):
        (_, x1, y1), (_, x2, y2) = FROM[a], TO[b]
        (x1, y1), (x2, y2) = xy(x1, y1), xy(x2, y2)
        mx, my = (x1 + x2) / 2, min(y1, y2) - abs(x2 - x1) * 0.22 - 20
        routes.append(f'<path class="route" style="animation-delay:{i * 0.55:.2f}s" d="M{x1:.1f},{y1:.1f} Q{mx:.1f},{my:.1f} {x2:.1f},{y2:.1f}"/>')
    dots = "".join(f'<circle class="city" cx="{xy(lo, la)[0]:.1f}" cy="{xy(lo, la)[1]:.1f}" r="2.6"/>' for _, lo, la in FROM + TO)
    hx, hy = xy(HQ[1], HQ[2])
    hq = (f'<g class="hq"><circle class="pulse" cx="{hx:.1f}" cy="{hy:.1f}" r="6"/><circle cx="{hx:.1f}" cy="{hy:.1f}" r="5"/>'
          f'<text x="{hx - 10:.1f}" y="{hy - 14:.1f}" text-anchor="end">HQ · Chicago</text></g>')
    return (f'<svg class="world" viewBox="0 0 {W} {H}" role="img" aria-label="World map of countries UniEra supports">'
            f'<g class="land">{"".join(parts)}</g><g class="routes">{"".join(routes)}</g>{dots}{hq}</svg>')


if __name__ == "__main__":
    s = svg()
    print(len(s), "bytes")
