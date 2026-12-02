import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

SKILL = Path(__file__).resolve().parents[1] / "skills" / "excalidraw-design"
sys.path.insert(0, str(SKILL / "scripts"))

import diagram


def sample():
    return {
        "version": 1, "type": "data-flow", "claim": "Review routes records to reports",
        "profile": "kh",
        "elements": [
            {"id": "raw", "type": "rect", "x": 0, "y": 0, "width": 140, "height": 55, "label": "Raw <events>"},
            {"id": "report", "type": "roundRect", "x": 255, "y": 0, "width": 145, "height": 55,
             "label": "Reports", "role": "accent"},
            {"id": "link", "type": "arrow", "points": [[144, 28], [251, 28]], "from": "raw", "to": "report"},
        ],
    }


class DiagramTest(unittest.TestCase):
    def test_shared_coordinates_and_editable_arrows(self):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder)
            with patch("profiles.Path.home", return_value=dest):
                diagram.render(sample(), dest, "sample", None)
            scene = json.loads((dest / "sample.excalidraw").read_text())
            svg = ElementTree.parse(dest / "sample.svg")
            html = (dest / "sample.html").read_text()
        self.assertEqual(scene["type"], "excalidraw")
        by_id = {element["id"]: element for element in scene["elements"]}
        self.assertEqual(by_id["link"]["startBinding"]["elementId"], "raw")
        self.assertEqual(by_id["raw"]["boundElements"], [{"type": "arrow", "id": "link"}])
        self.assertIn("__card-raw", by_id["__label-raw"]["groupIds"])
        sans = "{http://www.w3.org/2000/svg}"
        self.assertIn("Raw <events>", [node.text for node in svg.iter(sans + "tspan")])
        self.assertIn("Raw &lt;events&gt;", html)
        self.assertIn("#d6300f", html)

    def test_gallery_has_a_source_linked_spec_for_each_type(self):
        examples = {path.stem: json.loads(path.read_text(encoding="utf-8"))
                    for path in (SKILL / "examples").glob("*.json")}
        self.assertEqual(examples.keys(), diagram.catalog().keys())
        for key, spec in examples.items():
            with self.subTest(type=key):
                self.assertEqual(spec["type"], key)
                self.assertIn("source", spec)
                diagram.validate(spec)

    def test_checker_rejects_route_through_unrelated_shape(self):
        spec = sample()
        spec["elements"].append(
            {"id": "review", "type": "rect", "x": 155, "y": 0, "width": 85, "height": 55, "label": "Review"}
        )
        with self.assertRaisesRegex(ValueError, "arrow crosses review"):
            diagram.validate(spec)

    def test_bad_geometry_and_profile_lookup_are_rejected(self):
        spec = sample()
        spec["elements"][0]["width"] = 5
        with self.assertRaisesRegex(ValueError, "more width"):
            diagram.validate(spec)
        spec["profile"] = "../outside"
        with self.assertRaisesRegex(ValueError, "lowercase slug"):
            diagram.validate(spec)


if __name__ == "__main__":
    unittest.main()
