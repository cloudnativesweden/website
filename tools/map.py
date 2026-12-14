#!/usr/bin/env python3
"""Draw the dot map of Sweden and the logo from the city list below.

Run `python3 tools/map.py` after changing CITIES. It rewrites the map between
the `<!-- map:start -->` and `<!-- map:end -->` markers in index.html, and
writes assets/logo.svg.
"""
import json
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# id, label, latitude, longitude, label side
CITIES = [
    ("umea", "Umeå", 63.8258, 20.2630, "right"),
    ("vasteras", "Västerås", 59.6099, 16.5448, "above"),
    ("karlstad", "Karlstad", 59.4022, 13.5115, "left"),
    ("stockholm", "Stockholm", 59.3293, 18.0686, "right"),
    ("goteborg", "Göteborg", 57.7089, 11.9746, "left"),
    ("malmo", "Malmö", 55.6050, 13.0038, "left"),
]
ROUTE = ["umea", "stockholm", "vasteras", "karlstad", "goteborg", "malmo"]

LON0, LAT0, SCALE = 10.9, 69.15, 50.0
SQUASH = math.cos(math.radians(62.5))
STEP = 10.5


def project(lon, lat):
    return (lon - LON0) * SQUASH * SCALE, (LAT0 - lat) * SCALE


def inside(x, y, ring):
    hit = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit


def dots(rings):
    xs = [x for r in rings for x, _ in r]
    ys = [y for r in rings for _, y in r]
    row_h = STEP * math.sqrt(3) / 2
    out = []
    row = 0
    y = min(ys)
    while y <= max(ys):
        x = min(xs) + (STEP / 2 if row % 2 else 0)
        while x <= max(xs):
            if any(inside(x, y, r) for r in rings):
                out.append((x, y))
            x += STEP
        y += row_h
        row += 1
    return out


def label(x, y, text, side):
    if side == "right":
        return f'<text x="{x + 15:.0f}" y="{y + 6:.0f}">{text}</text>'
    if side == "left":
        return f'<text x="{x - 15:.0f}" y="{y + 6:.0f}" text-anchor="end">{text}</text>'
    return f'<text x="{x:.0f}" y="{y - 16:.0f}" text-anchor="middle">{text}</text>'


def build_map():
    rings = [[project(lon, lat) for lon, lat in r] for r in json.loads((ROOT / "tools/sweden.json").read_text())["rings"]]
    land = "".join(f"M{x:.1f} {y:.1f}h0" for x, y in dots(rings))
    pos = {cid: project(lon, lat) for cid, _, lat, lon, _ in CITIES}
    route = "M" + "L".join(f"{pos[c][0]:.1f} {pos[c][1]:.1f}" for c in ROUTE)
    nodes = []
    for cid, name, lat, lon, side in CITIES:
        x, y = pos[cid]
        nodes.append(
            f'<a href="#{cid}" aria-label="{name}"><circle class="halo" cx="{x:.1f}" cy="{y:.1f}" r="13"/>'
            f'<circle class="node" cx="{x:.1f}" cy="{y:.1f}" r="6.5"/>{label(x, y, name, side)}</a>'
        )
    return (
        '<svg class="map" viewBox="-84 -8 412 716" role="img" aria-label="Map of Sweden with the six cities that have a cloud native group">\n'
        f'<path class="land" d="{land}"/>\n'
        f'<path class="route" d="{route}"/>\n' + "\n".join(nodes) + "\n</svg>"
    )


def build_logo():
    pts = {cid: project(lon, lat) for cid, _, lat, lon, _ in CITIES}
    xs = [p[0] for p in pts.values()]
    ys = [p[1] for p in pts.values()]
    k = 66 / (max(ys) - min(ys))
    off_x = 50 - k * (min(xs) + max(xs)) / 2
    off_y = 50 - k * (min(ys) + max(ys)) / 2
    at = {c: (k * x + off_x, k * y + off_y) for c, (x, y) in pts.items()}
    route = "M" + "L".join(f"{at[c][0]:.1f} {at[c][1]:.1f}" for c in ROUTE)
    nodes = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.6"/>' for x, y in at.values())
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Cloud Native Sweden">'
        '<rect width="100" height="100" rx="24" fill="#006aa7"/>'
        f'<path d="{route}" fill="none" stroke="#fecc02" stroke-width="3.4" stroke-linejoin="round" opacity="0.75"/>'
        f'<g fill="#fecc02">{nodes}</g></svg>\n'
    )


def main():
    page = ROOT / "index.html"
    html = page.read_text()
    block = f"<!-- map:start -->\n{build_map()}\n<!-- map:end -->"
    html, n = re.subn(r"<!-- map:start -->.*?<!-- map:end -->", lambda _: block, html, flags=re.S)
    if n != 1:
        raise SystemExit("index.html must contain exactly one map:start / map:end block")
    page.write_text(html)
    (ROOT / "assets/logo.svg").write_text(build_logo())


if __name__ == "__main__":
    main()
