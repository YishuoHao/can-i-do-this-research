import json
import sys
import tempfile
import unittest
from pathlib import Path

import pymupdf
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "can-i-do-this-research" / "scripts"))
from read_paper import extract
from render_report import Layout, render, validate


class ResourceReportTest(unittest.TestCase):
    def setUp(self):
        self.report = json.loads((ROOT / "examples" / "ziter-2019.json").read_text("utf-8"))

    def test_extract_text_and_link(self):
        with tempfile.TemporaryDirectory() as folder:
            pdf = Path(folder) / "demo.pdf"
            out = Path(folder) / "demo.txt"
            with pymupdf.open() as doc:
                page = doc.new_page()
                page.insert_text((30, 80), "Public data")
                page.insert_link(
                    {
                        "kind": pymupdf.LINK_URI,
                        "from": pymupdf.Rect(25, 50, 160, 88),
                        "uri": "https://example.org/data",
                    }
                )
                doc.new_page()
                doc.save(pdf)
            self.assertEqual(extract(pdf, out), [1, 2])
            text = out.read_text("utf-8")
            self.assertIn("Public data", text)
            self.assertIn("https://example.org/data", text)
            self.assertIn("Page 2", text)
            with self.assertRaises(ValueError):
                extract(pdf, pdf)

    def test_sample_and_variable_footer(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "report.jpg"
            render(self.report, out)
            with Image.open(out) as im:
                self.assertEqual(im.format, "JPEG")
                self.assertEqual(im.width, 3200)
                sample_height = im.height
            render(dict(self.report, datasets=[]), out)
            with Image.open(out) as im:
                self.assertLess(im.height, sample_height)
            self.report["datasets"] = [
                dict(name="演示数据", label=f"Dataset {n}", url=f"https://example.org/{n}")
                for n in range(4)
            ]
            self.report.update(
                title="中文标题的排版与多行算力信息测试",
                compute="8 × NVIDIA A100 80 GB，累计 2,400 GPU 小时",
                compute_basis="reported",
            )
            render(self.report, out)
            with Image.open(out) as im:
                self.assertGreater(im.height, sample_height)
                self.assertEqual(im.info["dpi"], (300, 300))

    def test_short_columns_increase_with_level(self):
        for score in (1, 2, 3):
            layout = Layout()
            layout.importance(0, 40, score)
            bars = [
                (a[0], kw["fill"]) for name, a, kw in layout.elements if name == "rounded_rectangle"
            ]
            self.assertEqual(len(bars), 3)
            self.assertEqual(len({rect[3] for rect, _ in bars}), 1)
            self.assertGreater(bars[0][0][1], bars[1][0][1])
            self.assertGreater(bars[1][0][1], bars[2][0][1])
            self.assertEqual(sum(c != "#DFE8F3" for _, c in bars), score)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            validate(
                dict(
                    self.report,
                    datasets=[dict(name="Data", label="data", url="file:///tmp/example")],
                )
            )
        with self.assertRaises(ValueError):
            validate(dict(self.report, compute_basis=""))
        self.report["groups"][0]["items"][0]["level"] = 4
        with self.assertRaises(ValueError):
            validate(self.report)


if __name__ == "__main__":
    unittest.main()
