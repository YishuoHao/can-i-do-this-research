"""Render a checked resource inventory as a Chinese JPEG. No network access."""

import argparse
import json
import os
import re
from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image, ImageDraw, ImageFont
from reportlab.graphics.barcode import qrencoder

SCALE = 2
WIDTH = 1600
LEFT, RIGHT = 76, 1524
INK, TEXT, GRAY = "#142838", "#203544", "#485E6B"
BLUE, PALE, TRACK = "#1857AC", "#D8E0E5", "#DFE8F3"
TITLE = "Can I do this research?——研究资源需求表"
LEVELS = {
    1: ("辅助", "#506981", 520),
    2: ("重要", "#215F9F", 610),
    3: ("必需", "#134E9E", 680),
}
WIN = Path(os.getenv("WINDIR", "C:/Windows")) / "Fonts"
FONT_PATHS = [
    WIN / "NotoSansSC-VF.ttf",
    WIN / "msyh.ttc",
    Path("/System/Library/Fonts/PingFang.ttc"),
    Path("/System/Library/Fonts/STHeiti Medium.ttc"),
    Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"),
    Path("/usr/share/fonts/opentype/noto/NotoSansCJKsc-Regular.otf"),
    Path("/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc"),
]


def field(obj, name):
    value = obj.get(name) if isinstance(obj, dict) else None
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing text field: {name}")
    if "无需" in value:
        raise ValueError(f"Use a positive, concrete requirement in {name}")
    return " ".join(value.split())


def validate(data):
    for key in ("topic", "title", "citation", "bottleneck", "conditions", "compute"):
        field(data, key)
    if data.get("doi"):
        if not re.fullmatch(r"10\.\d{4,9}/\S+", field(data, "doi")):
            raise ValueError("Use the paper DOI without a URL prefix, or omit it")
    if data.get("compute_basis") not in ("reported", "estimated", "unknown"):
        raise ValueError("compute_basis must be reported, estimated or unknown")
    groups = data.get("groups")
    if not isinstance(groups, list) or not groups:
        raise ValueError("Expected at least one resource group")
    for group in groups:
        field(group, "name")
        if not isinstance(group.get("items"), list) or not group["items"]:
            raise ValueError("Empty resource group")
        for row in group["items"]:
            for key in ("name", "source", "detail"):
                field(row, key)
            if type(row.get("level")) is not int or row["level"] not in LEVELS:
                raise ValueError("Each level must be 1, 2 or 3")
    if not isinstance(data.get("datasets", []), list):
        raise ValueError("datasets must be a list")
    for dataset in data.get("datasets", []):
        field(dataset, "name")
        field(dataset, "label")
        url = field(dataset, "url")
        parts = urlsplit(url)
        if (
            parts.scheme not in ("http", "https")
            or not parts.hostname
            or parts.username is not None
            or " " in url
            or len(url.encode()) > 400
        ):
            raise ValueError(
                "Supply a short public dataset URL instead of a private or invalid link"
            )


def coords(*values):
    return tuple(round(v * SCALE) for v in values)


def family_for(text, family):
    # Do not ask the optional Latin title font to typeset Chinese or Japanese.
    if any(
        "\u2e80" <= ch <= "\u9fff" or "\uac00" <= ch <= "\ud7af" or "\uff01" <= ch <= "\uffef"
        for ch in text
    ):
        return "cn"
    return family


class Layout:
    """Measure first so changing the number of rows cannot clip the footer."""

    def __init__(self, font_path=None):
        path = font_path or os.getenv("RESEARCH_FONT")
        self.face = (
            Path(path).expanduser() if path else next((f for f in FONT_PATHS if f.is_file()), None)
        )
        if not self.face or not self.face.is_file():
            raise ValueError("Install Noto Sans CJK SC or pass --font PATH to a Chinese font")
        self.elements = []
        self.codes = []

    @lru_cache(maxsize=100)
    def font(self, size, weight, family):
        path = self.face
        if family != "cn" and (WIN / family).is_file():
            path = WIN / family
        elif weight >= 600:
            bold = path.with_name(path.name.replace("Regular", "Bold").replace("msyh.", "msyhbd."))
            if bold.is_file():
                path = bold
        index = 2 if path.name.startswith("NotoSansCJK-") and path.suffix == ".ttc" else 0
        font = ImageFont.truetype(str(path), round(size * SCALE), index=index)
        try:
            axes = font.get_variation_axes()
        except (OSError, AttributeError):
            axes = []
        if axes and len(axes) == 1:
            axis = axes[0]
            font.set_variation_by_axes([max(axis["minimum"], min(axis["maximum"], weight))])
        return font

    def box(self, x, y, u, v, color):
        self.elements.append(("rectangle", (coords(x, y, u, v),), {"fill": color}))

    def line(self, x, y, u, v, color=PALE, width=1.25):
        self.elements.append(
            ("line", (coords(x, y, u, v),), {"fill": color, "width": round(width * SCALE)})
        )

    def measure(self, text, maxwidth, size, weight, family="cn", shrink=3):
        family = family_for(text, family)
        for half in range(2 * shrink + 1):
            actual = size - half / 2
            font = self.font(actual, weight, family)
            if font.getlength(text) <= maxwidth * SCALE:
                return font, actual
        raise ValueError(f"Shorten this field to fit the report: {text[:55]}")

    def put(self, x, y, text, size, weight, color, maxwidth, family="cn", align="l", shrink=3):
        family = family_for(text, family)
        font, actual = self.measure(text, maxwidth, size, weight, family, shrink)
        dy = {"cambria.ttc": 0.318, "seguisb.ttf": 0.34, "segoeuib.ttf": 0.34}.get(family, 0.366)
        pt = coords(x, y + actual * dy)
        self.elements.append(("text", (pt, text), dict(font=font, fill=color, anchor=align + "s")))

    def wrap(self, text, width, size, weight, family="cn", lines=2, shrink=2):
        family = family_for(text, family)
        try:
            self.measure(text, width, size, weight, family, shrink)
            return [text]
        except ValueError:
            pass
        font = self.font(size, weight, family)
        result, current = [], ""
        for token in re.findall(r"[A-Za-z0-9]+(?:[./–-][A-Za-z0-9]+)*|\s+|.", text):
            if current and font.getlength(current + token) > width * SCALE:
                if token in "，。）、；：？,.!?":
                    token = current[-1] + token
                    current = current[:-1]
                result.append(current.rstrip())
                current = ""
            current = (current + token).lstrip()
        if current:
            result.append(current)
        if len(result) > lines:
            raise ValueError(f"Too many lines, shorten: {text[:60]}")
        return result

    def importance(self, x, y, level):
        # Three rising rounded columns, with inactive heights kept visible.
        colors = ("#73AFE8", "#3381D6", "#1457B4")
        for k, h in enumerate((15, 25, 36)):
            left = x + 30.5 + k * 16
            rect = coords(left, y + 18 - h, left + 10.5, y + 18)
            self.elements.append(
                (
                    "rounded_rectangle",
                    (rect,),
                    {"radius": 4 * SCALE, "fill": colors[k] if k < level else TRACK},
                )
            )
        label, color, weight = LEVELS[level]
        self.put(x + 91, y - 0.5, label, 28, weight, color, 64)

    def header(self, data):
        self.box(0, 0, WIDTH, 13, BLUE)
        self.put(WIDTH / 2, 97, TITLE, 72, 800, INK, RIGHT - LEFT, align="m", shrink=12)
        self.line(LEFT, 174, RIGHT, 174, INK, 2.5)
        y = 225
        for key, size, weight, family, color, gap in [
            ("topic", 44, 700, "cn", BLUE, 55),
            ("title", 36, 500, "cambria.ttc", TEXT, 54),
        ]:
            for part in self.wrap(field(data, key), RIGHT - LEFT, size, weight, family, lines=4):
                self.put(LEFT, y, part, size, weight, color, RIGHT - LEFT, family)
                y += gap
        doi = "DOI   " + field(data, "doi") if data.get("doi") else ""
        cite = field(data, "citation")
        try:
            self.measure(cite, 840 if doi else RIGHT - LEFT, 28, 480)
            self.measure(doi, 580, 28, 450, "seguisb.ttf")
        except ValueError:
            self.put(LEFT, y, cite, 28, 480, GRAY, RIGHT - LEFT)
            if doi:
                y += 40
                self.put(LEFT, y, doi, 28, 450, GRAY, RIGHT - LEFT, "seguisb.ttf")
        else:
            self.put(LEFT, y, cite, 28, 480, GRAY, 840 if doi else RIGHT - LEFT)
            if doi:
                self.put(RIGHT, y, doi, 28, 450, GRAY, 580, "seguisb.ttf", "r")
        y += 48
        columns = [
            (LEFT + 34, 548, "本项研究核心门槛", "bottleneck"),
            (725, 421, "实验条件", "conditions"),
            (1207, 299, "算力需求", "compute"),
        ]
        values = [
            self.wrap(field(data, key), w, 34, 680, lines=4, shrink=4) for _, w, _, key in columns
        ]
        height = 143 + 44 * (max(map(len, values)) - 1)
        self.box(LEFT, y, RIGHT, y + height, "#DCEBFE")
        for x in (687, 1170):
            self.line(x, y + 26, x, y + height - 26, "#A3BFD9", 1.7)
        for (x, width, label, _), parts in zip(columns, values):
            self.put(x, y + 43, label, 27, 560, BLUE, width)
            for i, part in enumerate(parts):
                self.put(x, y + 98 + i * 44, part, 34, 680, INK, width, shrink=4)
        return y + height + 38

    def groups(self, groups, y):
        sections = []
        heights = []
        for section in groups:
            rows = []
            for row in section["items"]:
                parts = self.wrap(field(row, "detail"), 804, 30, 430, shrink=3)
                rows.append((row, parts))
                heights.append(76 + 40 * (len(parts) - 1))
            sections.append((field(section, "name"), rows))
        gap = 14
        available = 1942 - y - 66 * len(groups) - gap * (len(groups) - 1)
        extra = min(17, max(0, (available - sum(heights)) / len(heights)))
        for j, (name, rows) in enumerate(sections, 1):
            self.box(LEFT, y, RIGHT, y + 66, "#EDF2F9")
            self.box(LEFT, y, LEFT + 6, y + 66, BLUE)
            self.put(LEFT + 24, y + 32, f"{j:02}", 28, 500, BLUE, 52, "segoeuib.ttf")
            self.put(LEFT + 82, y + 32, name, 32, 700, BLUE, RIGHT - LEFT - 100)
            y += 66
            for i, (row, parts) in enumerate(rows):
                height = 76 + extra + 40 * (len(parts) - 1)
                cy = y + height / 2
                self.put(LEFT + 17, cy, field(row, "name"), 31, 660, INK, 250, shrink=6)
                self.put(363, cy, field(row, "source"), 27, 510, GRAY, 140, shrink=4)
                for n, part in enumerate(parts):
                    self.put(535, cy + 40 * n - 20 * (len(parts) - 1), part, 30, 430, TEXT, 804)
                self.importance(RIGHT - 164, cy, row["level"])
                y += height
                if i + 1 < len(rows):
                    self.line(LEFT + 17, y, RIGHT - 17, y)
            if j < len(sections):
                y += gap
        self.line(LEFT, y, RIGHT, y, INK, 2.3)
        return y

    def datasets(self, items, y):
        if not items:
            return y + 60
        self.put(LEFT, y + 54, "公开数据集", 35, 700, BLUE, 360)
        cols = min(3, len(items))
        while cols > 1:
            try:
                for item in items:
                    room = (RIGHT - LEFT + 38) / cols - 208
                    self.measure(item["name"], room, 30, 680)
                    self.measure(item["label"], room, 26, 490, shrink=4)
                break
            except ValueError:
                cols -= 1
        stride = (RIGHT - LEFT + 38) / cols
        for i, item in enumerate(items):
            x, top = LEFT + (i % cols) * stride, y + (i // cols) * 186
            q = qrencoder.QRCode(None, qrencoder.QRErrorCorrectLevel.M)
            q.addData(field(item, "url"))
            q.make()
            n = q.getModuleCount()
            pitch = round(133 * SCALE / n)
            if pitch < 4:
                raise ValueError("Use a shorter stable dataset URL for an easily readable QR")
            a, b = coords(x + 71, top + 166)
            self.codes.append((round(a - pitch * n / 2), round(b - pitch * n / 2), pitch, q))
            self.put(x + 170, top + 141, field(item, "name"), 30, 680, INK, stride - 208)
            self.put(
                x + 170, top + 193, field(item, "label"), 26, 490, GRAY, stride - 208, shrink=4
            )
        return y + 278 + 186 * ((len(items) - 1) // cols)

    def save(self, output, height):
        im = Image.new("RGB", coords(WIDTH, height), "white")
        draw = ImageDraw.Draw(im)
        for method, args, kwargs in self.elements:
            getattr(draw, method)(*args, **kwargs)
        for x, y, pitch, q in self.codes:
            for row in range(q.getModuleCount()):
                for col in range(q.getModuleCount()):
                    if q.isDark(row, col):
                        a, b = x + pitch * col, y + pitch * row
                        draw.rectangle((a, b, a + pitch - 1, b + pitch - 1), fill=INK)
        output.parent.mkdir(parents=True, exist_ok=True)
        im.save(output, format="JPEG", quality=96, subsampling=0, optimize=True, dpi=(300, 300))
        with Image.open(output) as result:
            result.load()
            for x, y, pitch, q in self.codes:
                for row in range(q.getModuleCount()):
                    for col in range(q.getModuleCount()):
                        pixel = result.getpixel(
                            (x + pitch * col + pitch // 2, y + pitch * row + pitch // 2)
                        )
                        if (sum(pixel) < 384) != bool(q.isDark(row, col)):
                            raise ValueError("QR did not survive JPEG encoding")


def render(data, output, font_path=None):
    validate(data)
    if output.suffix.lower() not in (".jpg", ".jpeg"):
        raise ValueError("Expected a .jpg or .jpeg output")
    layout = Layout(font_path)
    y = layout.header(data)
    y = layout.groups(data["groups"], y)
    height = layout.datasets(data.get("datasets", []), y)
    layout.save(output, height)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="UTF-8 JSON resource inventory")
    parser.add_argument("-o", "--output", required=True, type=Path)
    parser.add_argument("--font", help="Path to a CJK TTF, TTC or OTF file")
    args = parser.parse_args()
    try:
        data = json.loads(args.report.read_text(encoding="utf-8-sig"))
        render(data, args.output, args.font)
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(str(exc))
    print(f"{args.output}  |  compute: {data['compute_basis']}")


if __name__ == "__main__":
    main()
