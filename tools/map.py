#!/usr/bin/env python3
"""Draw the dot map of Sweden from the city list below.

Run `python3 tools/map.py` after changing CITIES. It rewrites the map between
the `<!-- map:start -->` and `<!-- map:end -->` markers in index.html.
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


def main():
    page = ROOT / "index.html"
    html = page.read_text()
    block = f"<!-- map:start -->\n{build_map()}\n<!-- map:end -->"
    html, n = re.subn(r"<!-- map:start -->.*?<!-- map:end -->", lambda _: block, html, flags=re.S)
    if n != 1:
        raise SystemExit("index.html must contain exactly one map:start / map:end block")
    page.write_text(html)


if __name__ == "__main__":
    main()
