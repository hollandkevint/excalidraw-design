#!/usr/bin/env python3
"""Validate a Diagram Spec and render native Excalidraw, HTML, SVG and PNG."""

import argparse
import html
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path
from urllib.parse import urlsplit

from profiles import ROLES, SKILL, read_profile

BOXES = {"rect", "roundRect", "ellipse", "diamond"}
PATHS = {"line", "arrow"}
ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,79}")
TITLE = "__claim"
PADDING = 32
HTML_START = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Diagram</title></head>'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def value_between(value, minimum, maximum):
    return type(value) in {float, int} and minimum <= value <= maximum


def identifier(value):
    return isinstance(value, str) and ID.fullmatch(value)


def estimate_text(line, font):
    # Native fonts vary by host. A visual review remains necessary.
    def weight(char):
        if char in "il.,:;'!| ":
            return .28
        if char in "MW@%":
            return .86
        return .57 if ord(char) < 128 else 1
    return sum(map(weight, line)) * font


def check_text(value, width, height, font, label):
    require(isinstance(value, str) and value.strip(), f"{label} needs text.")
    lines = value.split("\n")
    require(len(lines) * font * 1.25 <= height + 1, f"{label} needs more height or fewer lines.")
    require(max(estimate_text(line, font) for line in lines) <= width + 2,
            f"{label} needs more width or shorter lines.")


def bounds(item):
    if "points" in item:
        xs, ys = zip(*item["points"])
        return min(xs), min(ys), max(xs), max(ys)
    x, y = item["x"], item["y"]
    return x, y, x + item["width"], y + item["height"]


def hits(points, box, clearance=2):
    """Clip every segment to the interior of a rectangle."""
    left, top, right, bottom = bounds(box)
    left += clearance
    right -= clearance
    top += clearance
    bottom -= clearance
    if left >= right or top >= bottom:
        return False
    for (x, y), (end_x, end_y) in zip(points, points[1:]):
        start, end = 0, 1
        for position, delta, minimum, maximum in [(x, end_x-x, left, right), (y, end_y-y, top, bottom)]:
            if delta == 0:
                if not minimum < position < maximum:
                    break
            else:
                low, high = sorted(((minimum-position)/delta, (maximum-position)/delta))
                start, end = max(start, low), min(end, high)
        else:
            if start < end:
                return True
    return False


def catalog():
    return json.loads((SKILL / "references" / "catalog.json").read_text(encoding="utf-8"))


def validate(spec):
    require(isinstance(spec, dict) and type(spec.get("version")) is int and spec["version"] == 1,
            "The spec must be a JSON object with version 1.")
    kind = spec.get("type")
    require(isinstance(kind, str) and kind in catalog(), f"Unknown diagram type {kind!r}.")
    claim = spec.get("claim")
    require(isinstance(claim, str) and 1 <= len(claim.strip()) <= 105 and "\n" not in claim,
            "Use one single-line claim of at most 105 characters.")
    mode = spec.get("mode", "light")
    require(mode in ("light", "dark"), "Mode must be light or dark.")
    profile = read_profile(spec.get("profile", "neutral"), mode)
    if "source" in spec:
        source = spec["source"]
        require(isinstance(source, dict) and all(isinstance(source.get(k), str) and source[k].strip()
                                                  for k in ("url", "title")),
                "Source needs a URL and title.")
        url = urlsplit(source["url"])
        require(url.scheme == "https" and url.hostname and not url.username and not url.password,
                "Source must be a public HTTPS URL.")

    elements = spec.get("elements")
    require(isinstance(elements, list) and 1 <= len(elements) <= 600, "Supply 1–600 elements.")
    by_id = {}
    for item in elements:
        require(isinstance(item, dict), "Each element must be an object.")
        key = item.get("id")
        require(identifier(key) and key not in by_id, f"Invalid or duplicate element ID {key!r}.")
        by_id[key] = item
        shape = item.get("type")
        require(isinstance(shape, str) and shape in BOXES | PATHS | {"text"}, f"{key}: unknown element type.")
        for field in ("role", "fill", "stroke"):
            if field in item:
                require(isinstance(item[field], str) and item[field] in ROLES, f"{key}: invalid {field}.")
        require(value_between(item.get("strokeWidth", 2), 0, 12), f"{key}: invalid stroke width.")
        require(item.get("align", "left") in ("left", "center", "right"), f"{key}: invalid text alignment.")
        require(value_between(item.get("fontSize", 17), 12, 48), f"{key}: font size must be 12–48.")
        for flag in ("dash", "closed"):
            if flag in item:
                require(type(item[flag]) is bool, f"{key}: {flag} must be true or false.")
        if shape in PATHS:
            require("label" not in item, f"{key}: add a separate text element to label a path.")
            points = item.get("points")
            require(isinstance(points, list) and 2 <= len(points) <= 200 and
                    all(isinstance(point, list) and len(point) == 2 and
                        all(value_between(v, -6000, 6000) for v in point) for point in points),
                    f"{key}: supply 2–200 [x,y] points.")
            require(all(a != b for a, b in zip(points, points[1:])), f"{key}: repeated consecutive point.")
            require(not item.get("closed") or (shape == "line" and len(set(map(tuple, points))) >= 3),
                    f"{key}: only a line with at least three distinct points can be filled and closed.")
        else:
            for field in ("x", "y", "width", "height"):
                require(value_between(item.get(field), 1 if field in ("width", "height") else -6000, 6000),
                        f"{key}: invalid {field}.")
            if shape == "text":
                check_text(item.get("text"), item["width"], item["height"], item.get("fontSize", 17), key)
            if "label" in item:
                require(shape in BOXES, f"{key}: only shapes take labels.")
                ratio = {"diamond": .64, "ellipse": .82}.get(shape, 1)
                check_text(item["label"], item["width"] * ratio - 12, item["height"] * ratio - 8,
                           item.get("fontSize", 17), key)

    groups = spec.get("groups", [])
    require(isinstance(groups, list), "Groups must be an array.")
    group_ids = set()
    for group in groups:
        require(isinstance(group, dict), "Each group must be an object.")
        key = group.get("id")
        require(identifier(key) and key not in group_ids, f"Invalid or duplicate group ID {key!r}.")
        group_ids.add(key)
        members = group.get("members")
        require(isinstance(members, list) and len(members) >= 2 and
                all(identifier(member) and member in by_id for member in members) and
                len(set(members)) == len(members), f"{key}: group needs distinct existing members.")

    for item in elements:
        if "from" not in item and "to" not in item:
            continue
        key = item["id"]
        require(item["type"] == "arrow", f"{key}: bind only arrows.")
        for field, point in [("from", item["points"][0]), ("to", item["points"][-1])]:
            if field not in item:
                continue
            endpoint = item[field]
            require(identifier(endpoint) and endpoint in by_id and by_id[endpoint]["type"] in BOXES,
                    f"{key}: invalid {field} binding.")
            left, top, right, bottom = bounds(by_id[endpoint])
            x, y = point
            require(left-32 <= x <= right+32 and top-32 <= y <= bottom+32,
                    f"{key}: {field} point is too far from {endpoint}.")
        for other in elements:
            if (other["type"] in BOXES and "label" in other and
                    other["id"] not in (item.get("from"), item.get("to"))):
                require(not hits(item["points"], other), f"{key}: arrow crosses {other['id']}.")

    rectangles = [bounds(item) for item in elements]
    left, top = min(b[0] for b in rectangles), min(b[1] for b in rectangles)
    right, bottom = max(b[2] for b in rectangles), max(b[3] for b in rectangles)
    width = max(right - left, 460, math.ceil(estimate_text(claim, 26)))
    height = bottom - top + 80
    require(width + 2*PADDING <= 6144 and height + 2*PADDING <= 6144, "Canvas exceeds 6144 px.")
    return profile, (left, top, math.ceil(width + 2*PADDING), math.ceil(height + 2*PADDING))


def color_style(item, profile):
    kind = item["type"]
    role = item.get("role")
    fill_role = "accent-tint" if role == "accent" else "surface"
    fill = profile.color(item.get("fill", fill_role if kind in BOXES else "transparent"))
    stroke = profile.color(item.get("stroke", role or ("muted" if kind in PATHS else "ink")))
    return stroke, fill


def drawing(spec, view):
    left, top, width, _ = view
    title = {"id": TITLE, "type": "text", "text": spec["claim"], "fontSize": 26,
             "width": width - 2*PADDING, "height": 36, "x": PADDING, "y": PADDING}
    yield title
    for raw in spec["elements"]:
        item = raw.copy()
        if item["type"] in PATHS:
            points = [[x-left+PADDING, y-top+PADDING+80] for x, y in item["points"]]
            if item.get("closed") and points[0] != points[-1]:
                points.append(points[0])
            item["points"] = points
        else:
            item["x"] += PADDING-left
            item["y"] += PADDING+80-top
        yield item
        if "label" in item:
            font = item.get("fontSize", 17)
            height = len(item["label"].split("\n")) * font * 1.25
            pad = {"diamond": .18, "ellipse": .09}.get(item["type"], 0) * item["width"] + 6
            yield {"id": "__label-" + item["id"], "type": "text", "parent": item["id"],
                   "x": item["x"] + pad, "y": item["y"] + (item["height"] - height)/2,
                   "width": item["width"] - 2*pad, "height": height, "text": item["label"],
                   "fontSize": font, "align": "center", "role": "ink"}


def native_element(item, profile):
    """Translate positioned primitives to editable scene elements."""
    kind = item["type"]
    left, top, right, bottom = bounds(item)
    x, y = item["points"][0] if kind in PATHS else (left, top)
    stroke, fill = color_style(item, profile)
    seed = (zlib.crc32(item["id"].encode()) & 0x7fffffff) or 1
    native = {
        "id": item["id"], "type": "rectangle" if kind in ("rect", "roundRect") else kind,
        "x": x, "y": y, "width": right-left, "height": bottom-top, "angle": 0,
        "strokeColor": stroke, "backgroundColor": fill, "fillStyle": "solid",
        "strokeWidth": item.get("strokeWidth", 2), "strokeStyle": "dashed" if item.get("dash") else "solid",
        "roughness": profile.roughness, "opacity": 100, "seed": seed, "version": 1,
        "versionNonce": seed, "index": None, "isDeleted": False, "groupIds": [],
        "frameId": None, "boundElements": None, "updated": 1, "link": None, "locked": False,
        "roundness": {"type": 3} if kind == "roundRect" else None,
    }
    if kind in PATHS:
        native.update(points=[[px-x, py-y] for px, py in item["points"]],
                      lastCommittedPoint=None, startBinding=None, endBinding=None, startArrowhead=None,
                      endArrowhead="arrow" if kind == "arrow" else None, elbowed=False)
    if kind == "text":
        native.update(fontSize=item.get("fontSize", 17), fontFamily=profile.font,
                      text=item["text"], originalText=item["text"], lineHeight=1.25,
                      textAlign=item.get("align", "left"), verticalAlign="top",
                      containerId=None, autoResize=False)
    return native


def scene(spec, profile, items):
    elements = [native_element(item, profile) for item in items]
    by_id = {item["id"]: item for item in elements}
    for item, native in zip(items, elements):
        member = item.get("parent", item["id"])
        native["groupIds"] = [group["id"] for group in spec.get("groups", []) if member in group["members"]]
        if "parent" in item:
            native["groupIds"].insert(0, "__card-" + member)
            by_id[member]["groupIds"].insert(0, "__card-" + member)
        for field, target, index in [("from", "startBinding", 0), ("to", "endBinding", -1)]:
            if field not in item:
                continue
            node = by_id[item[field]]
            x, y = item["points"][index]
            fixed = [(x-node["x"])/node["width"], (y-node["y"])/node["height"]]
            fixed = [max(0, min(1, v)) for v in fixed]
            native[target] = {"elementId": node["id"], "focus": 0, "gap": 4,
                              "fixedPoint": fixed, "mode": "orbit"}
            node["boundElements"] = (node["boundElements"] or []) + [{"type": "arrow", "id": native["id"]}]
    return {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com",
            "elements": elements, "appState": {"viewBackgroundColor": profile.color("paper")}, "files": {}}


def polygon(points):
    return " ".join(f"{x:g},{y:g}" for x, y in points)


def arrowhead(points):
    (a, b), (x, y) = points[-2:]
    length = math.hypot(x-a, y-b)
    dx, dy = (x-a)/length, (y-b)/length
    size = min(length * .75, 11)
    return [(x-size*dx+size*.45*dy, y-size*dy-size*.45*dx), (x, y),
            (x-size*dx-size*.45*dy, y-size*dy+size*.45*dx)]


def svg_element(item, profile, offset=(0, 0)):
    kind = item["type"]
    x, y, right, bottom = bounds(item)
    w, h = right-x, bottom-y
    ox, oy = offset
    x, y = x-ox, y-oy
    stroke, fill = color_style(item, profile)
    style = f'fill="{fill}" stroke="{stroke}" stroke-width="{item.get("strokeWidth", 2)}"'
    if item.get("dash"):
        style += ' stroke-dasharray="6 5"'
    if kind == "text":
        size = item.get("fontSize", 17)
        align = item.get("align", "left")
        anchor, dx = {"left": ("start", 0), "center": ("middle", w/2), "right": ("end", w)}[align]
        spans = "".join(f'<tspan x="{x+dx:g}" y="{y+size*(1+i*1.25):g}">{html.escape(line)}</tspan>'
                        for i, line in enumerate(item["text"].split("\n")))
        return (f'<text fill="{stroke}" font-family="{profile.font_css}" font-size="{size:g}" '
                f'text-anchor="{anchor}" xml:space="preserve">{spans}</text>')
    if kind in ("rect", "roundRect"):
        radius = min(12, w/5, h/5) if kind == "roundRect" else 0
        return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{radius:g}" {style}/>'
    if kind == "ellipse":
        return f'<ellipse cx="{x+w/2:g}" cy="{y+h/2:g}" rx="{w/2:g}" ry="{h/2:g}" {style}/>'
    if kind == "diamond":
        points = [(x+w/2, y), (x+w, y+h/2), (x+w/2, y+h), (x, y+h/2)]
        return f'<polygon points="{polygon(points)}" {style}/>'
    points = [(px-ox, py-oy) for px, py in item["points"]]
    line = f'<polyline points="{polygon(points)}" {style} stroke-linecap="round" stroke-linejoin="round"/>'
    if kind == "arrow":
        line += (f'<polyline points="{polygon(arrowhead(points))}" fill="none" stroke="{stroke}" '
                 f'stroke-width="{item.get("strokeWidth", 2)}" stroke-linecap="round" stroke-linejoin="round"/>')
    return line


def svg_document(spec, profile, items, width, height):
    title = html.escape(spec["claim"])
    content = "\n".join(svg_element(item, profile) for item in items)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="claim" '
            f'width="{width}" height="{height}" viewBox="0 0 {width} {height}">\n'
            f'<title id="claim">{title}</title><rect width="100%" height="100%" fill="{profile.color("paper")}"/>\n'
            f'{content}\n</svg>\n')


def html_element(item, profile):
    kind = item["type"]
    x, y, right, bottom = bounds(item)
    w, h = right-x, bottom-y
    position = f"position:absolute;left:{x:g}px;top:{y:g}px;width:{w:g}px;height:{h:g}px"
    name = html.escape(item["id"], quote=True)
    stroke, fill = color_style(item, profile)
    weight = item.get("strokeWidth", 2)
    if kind == "text":
        font_size = item.get("fontSize", 17)
        align = item.get("align", "left")
        style = (f"{position};font-family:{profile.font_css};font-size:{font_size:g}px;"
                 f"line-height:{font_size*1.25:g}px;text-align:{align};color:{stroke};white-space:pre")
        content = "<br>".join(html.escape(part) for part in item["text"].split("\n"))
        return f'<div data-name="{name}" style="{style}">{content}</div>'
    if kind in ("rect", "roundRect", "ellipse"):
        radius = "50%" if kind == "ellipse" else f"{min(12, w/5, h/5):g}px" if kind == "roundRect" else "0"
        border = "dashed" if item.get("dash") else "solid"
        # SVG strokes straddle the mathematical boundary. Position the native HTML box to match.
        style = (f"position:absolute;left:{x-weight/2:g}px;top:{y-weight/2:g}px;"
                 f"width:{w+weight:g}px;height:{h+weight:g}px;box-sizing:border-box;"
                 f"background-color:{fill};border:{weight:g}px {border} {stroke};border-radius:{radius}")
        return f'<div data-name="{name}" style="{style}"></div>'
    bleed = max(2, weight/2 + 1)
    if kind == "arrow":
        for hx, hy in arrowhead(item["points"]):
            x, y, right, bottom = min(x, hx), min(y, hy), max(right, hx), max(bottom, hy)
    x, y = x-bleed, y-bleed
    w, h = right-x+bleed, bottom-y+bleed
    return (f'<svg xmlns="http://www.w3.org/2000/svg" data-name="{name}" width="{w:g}" height="{h:g}" '
            f'style="position:absolute;left:{x:g}px;top:{y:g}px">'
            f'{svg_element(item, profile, (x, y))}</svg>')


def html_document(spec, profile, items, width, height):
    claim = html.escape(spec["claim"], quote=True)
    layers = "\n".join(html_element(item, profile) for item in items)
    body = (f'<div aria-label="{claim}" data-name="{claim}" style="position:relative;'
            f'width:{width}px;height:{height}px;background-color:{profile.color("paper")}">\n{layers}\n</div>')
    return HTML_START + '<body style="margin:0">' + body + '</body></html>\n'


def chromium_path(explicit):
    explicit = explicit or os.environ.get("CHROMIUM")
    if explicit:
        executable = shutil.which(str(explicit))
        require(executable, f"Chromium executable not found: {explicit}")
        return executable
    for name in ("chromium", "chromium-browser", "google-chrome", "msedge"):
        executable = shutil.which(name)
        if executable:
            return executable
    mac_app = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    require(mac_app.is_file(), "Install Chromium/Chrome, pass --chromium, or use --no-png.")
    return str(mac_app)


def png(chromium, directory, stem, width, height):
    preview = directory / "preview.html"
    preview.write_text(HTML_START + '<body style="margin:0">' +
                       (directory / f"{stem}.svg").read_text(encoding="utf-8") +
                       '</body></html>', encoding="utf-8")
    target = directory / f"{stem}.png"
    result = subprocess.run(
        [chromium, "--headless", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
         "--no-default-browser-check", f"--user-data-dir={directory / 'chrome'}",
         f"--window-size={width},{height}", f"--screenshot={target}", preview.as_uri()],
        capture_output=True, text=True, timeout=45,
    )
    require(result.returncode == 0 and target.is_file(), f"Chromium did not render {stem}.")


def render(spec, dest, stem, chromium):
    profile, view = validate(spec)
    _, _, width, height = view
    items = list(drawing(spec, view))
    payloads = {
        "excalidraw": json.dumps(scene(spec, profile, items), indent=2, ensure_ascii=False) + "\n",
        "svg": svg_document(spec, profile, items, width, height),
        "html": html_document(spec, profile, items, width, height),
    }
    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".diagram-", dir=dest) as tmp:
        directory = Path(tmp).resolve()
        for ext, payload in payloads.items():
            (directory / f"{stem}.{ext}").write_text(payload, encoding="utf-8")
        if chromium:
            png(chromium, directory, stem, width, height)
        for ext in [*payloads, *(["png"] if chromium else [])]:
            artifact = f"{stem}.{ext}"
            (directory / artifact).replace(dest / artifact)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="command", required=True)
    sub.add_parser("types", help="List available diagram types.")
    check = sub.add_parser("check", help="Check one or more specs.")
    check.add_argument("inputs", type=Path, nargs="+")
    build = sub.add_parser("render", help="Render one or more validated specs.")
    build.add_argument("inputs", type=Path, nargs="+")
    build.add_argument("--out-dir", type=Path, required=True)
    image = build.add_mutually_exclusive_group()
    image.add_argument("--no-png", action="store_true")
    image.add_argument("--chromium", help="Path to a Chromium or Chrome executable.")
    args = cli.parse_args()
    try:
        if args.command == "types":
            for key, entry in catalog().items():
                print(f"{key}\t{entry['title']}" + (" [DPM Core]" if entry["dpmCore"] else ""))
            return 0
        browser = chromium_path(args.chromium) if args.command == "render" and not args.no_png else None
        failed = False
        require(args.command != "render" or len({path.stem for path in args.inputs}) == len(args.inputs),
                "Render inputs must have distinct filenames.")
        for path in args.inputs:
            try:
                spec = json.loads(path.read_text(encoding="utf-8"))
                if args.command == "check":
                    validate(spec)
                else:
                    render(spec, args.out_dir, path.stem, browser)
                print(f"{path.name}: {'checked' if args.command == 'check' else 'rendered'}")
            except (ValueError, OSError, subprocess.SubprocessError) as error:
                print(f"{path.name}: {error}", file=sys.stderr)
                failed = True
        return int(failed)
    except (ValueError, OSError) as error:
        cli.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())
