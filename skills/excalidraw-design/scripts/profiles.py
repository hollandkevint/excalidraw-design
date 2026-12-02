"""Read the shared diagram-design Markdown profile format."""

import re
from dataclasses import dataclass
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")
HEX = re.compile(r"#[0-9a-fA-F]{6}")
RGBA = re.compile(r"rgba\((\d{1,3}),\s*(\d{1,3}),\s*(\d{1,3}),\s*(0(?:\.\d+)?|1(?:\.0+)?)\)")
COLORS = {
    "paper": "#ffffff",
    "paper-2": "#edf2f6",
    "ink": "#202a36",
    "ink-strong": "#111111",
    "muted": "#4f5d70",
    "soft": "#5b6b80",
    "rule": "#dce3ea",
    "rule-solid": "#bfcbd6",
    "accent": "#155d8c",
    "accent-tint": "#e3f1fa",
    "link": "#155d8c",
    "success": "#226754",
    "warning": "#8b500a",
    "danger": "#9e3126",
}
ROLE_ALIASES = {"surface": "paper-2"}
ROLES = {*COLORS, *ROLE_ALIASES, "transparent"}


@dataclass
class Profile:
    colors: dict
    font: int = 2
    font_css: str = "Helvetica, Arial, sans-serif"
    roughness: int = 0

    def color(self, role):
        if role == "transparent":
            return role
        return self.colors[ROLE_ALIASES.get(role, role)]


def rgb(color):
    return tuple(int(color[i:i+2], 16) for i in (1, 3, 5))


def color_token(value, paper):
    if HEX.fullmatch(value):
        return value.lower()
    match = RGBA.fullmatch(value)
    if match:
        red, green, blue = (int(component) for component in match.groups()[:3])
        alpha = float(match[4])
        if max(red, green, blue) <= 255:
            return "#" + "".join(f"{round(base * (1-alpha) + top * alpha):02x}"
                                 for base, top in zip(rgb(paper), (red, green, blue)))
    raise ValueError(f"Unsupported color {value!r}. Use #rrggbb or rgba(r,g,b,a).")


def read_profile(slug, mode):
    if not isinstance(slug, str) or not SLUG.fullmatch(slug):
        raise ValueError("Profile must be a lowercase slug.")
    shared = Path.home() / ".diagram-design" / "profiles" / f"{slug}.md"
    bundled = SKILL / "profiles" / f"{slug}.md"
    path = shared if shared.is_file() else bundled
    if not path.is_file():
        raise ValueError(f"Profile {slug!r} was not found in ~/.diagram-design/profiles/.")
    body = path.read_text(encoding="utf-8")
    semantic_table = re.search(r"^### Semantic roles\s*\n(.*?)(?=^#|\Z)", body, re.M | re.S)
    if not semantic_table:
        raise ValueError(f"{path.name} is missing its Semantic roles table.")
    tokens = {}
    for line in semantic_table[1].splitlines():
        columns = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(columns) < 4 or not columns[0].startswith("`") or columns[0].strip("`") not in COLORS:
            continue
        match = re.search(r"`([^`]+)`", columns[3 if mode == "dark" else 2])
        if match:
            tokens[columns[0].strip("`")] = match[1]
    if not {"paper", "ink", "accent"} <= tokens.keys():
        raise ValueError(f"{path.name} needs the paper, ink and accent roles.")
    if not HEX.fullmatch(tokens["paper"]):
        raise ValueError("The paper role requires an opaque #rrggbb color.")
    colors = {**COLORS, **{key: color_token(value, tokens["paper"]) for key, value in tokens.items()}}
    weight = re.search(r"^Excalidraw roughness: ([0-2])\s*$", body, re.M)
    font = re.search(r"^Excalidraw font: (Helvetica|Excalifont|Nunito)\s*$", body, re.M)
    families = {
        "Helvetica": (2, "Helvetica, Arial, sans-serif"),
        "Excalifont": (5, "Helvetica, Arial, sans-serif"),
        "Nunito": (6, "Nunito, Helvetica, Arial, sans-serif"),
    }
    font_id, css = families[font[1] if font else "Helvetica"]
    return Profile(colors, font_id, css, int(weight[1]) if weight else 0)
