"""Validate the accepted Day 17 image package and CVAT XML."""
from __future__ import annotations

import csv
import hashlib
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from PIL import Image, UnidentifiedImageError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.io import configure_cli_output  # noqa: E402

FOLDER = ROOT / "ai_images"
MANIFEST = FOLDER / "generation_manifest.csv"
XML = FOLDER / "boxes.xml"
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}
FIELDS = {"filename", "group", "model", "revision", "prompt", "negative_prompt", "seed",
          "width", "height", "steps", "guidance_scale", "scheduler", "sha256", "status", "reason"}
GROUPS = {f"g{i}" for i in range(1, 6)}
LABELS = {"person", "car", "bus"}


def validate(folder: Path = FOLDER) -> list[str]:
    errors: list[str] = []
    manifest_path, xml_path = folder / "generation_manifest.csv", folder / "boxes.xml"
    files = sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_SUFFIXES)
    if not files:
        errors.append("Không có ảnh trong ai_images/")
    if not 20 <= len(files) <= 30:
        errors.append(f"Cần 20–30 ảnh đã duyệt; hiện có {len(files)}")
    if len({p.name.casefold() for p in files}) != len(files):
        errors.append("Tên ảnh trùng nhau không phân biệt hoa thường")

    rows: list[dict[str, str]] = []
    if not manifest_path.is_file():
        errors.append("Thiếu generation_manifest.csv")
    else:
        try:
            with manifest_path.open(encoding="utf-8-sig", newline="") as stream:
                reader = csv.DictReader(stream)
                if not reader.fieldnames or not FIELDS <= set(reader.fieldnames):
                    errors.append("Manifest thiếu cột bắt buộc")
                else:
                    rows = list(reader)
        except (OSError, UnicodeError, csv.Error) as exc:
            errors.append(f"Manifest không đọc được: {exc}")
    names = [r.get("filename", "") for r in rows]
    if len(set(names)) != len(names):
        errors.append("Có dòng manifest trùng filename")
    if set(names) != {p.name for p in files}:
        errors.append("Tập ảnh và filename trong manifest không khớp chính xác")
    row_by_name = {r.get("filename", ""): r for r in rows}
    accepted = [r for r in rows if r.get("status") == "accepted"]
    statuses = Counter(r.get("status", "") for r in rows)
    if len(accepted) != len(files):
        errors.append(f"Tất cả ảnh trong thư mục nộp phải accepted; trạng thái hiện tại: {dict(statuses)}")
    counts = Counter(r.get("group", "") for r in accepted)
    for group in sorted(GROUPS):
        if counts[group] < 4:
            errors.append(f"Nhóm {group} có {counts[group]} ảnh accepted, cần ít nhất 4")

    digests: dict[str, str] = {}
    for path in files:
        try:
            with Image.open(path) as im:
                im.verify()
            with Image.open(path) as im:
                w, h = im.size
                im.load()
            if w < 256 or h < 144 or w / h < 1.6 or w / h > 1.9:
                errors.append(f"{path.name}: kích thước/tỷ lệ không đạt ({w}x{h})")
            row = row_by_name.get(path.name, {})
            if not re.fullmatch(r"g[1-5]_\d{2}\.png", path.name):
                errors.append(f"{path.name}: tên phải theo mẫu g1_01.png…g5_30.png")
            if row:
                if row.get("group") not in GROUPS or not path.name.startswith(row.get("group", "") + "_"):
                    errors.append(f"{path.name}: nhóm và tên không khớp")
                for key in ("model", "prompt", "revision", "seed", "steps", "guidance_scale", "scheduler"):
                    if not row.get(key, "").strip():
                        errors.append(f"{path.name}: thiếu metadata {key}")
                if row.get("status") != "accepted":
                    errors.append(f"{path.name}: trạng thái phải là accepted")
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if digest in digests:
                    errors.append(f"Ảnh trùng nội dung: {path.name} và {digests[digest]}")
                digests[digest] = path.name
                if digest != row.get("sha256"):
                    errors.append(f"{path.name}: SHA256 không khớp")
                if (row.get("width"), row.get("height")) != (str(w), str(h)):
                    errors.append(f"{path.name}: kích thước không khớp manifest")
        except (OSError, UnidentifiedImageError, ValueError) as exc:
            errors.append(f"{path.name}: ảnh lỗi/không mở được ({exc})")

    if not xml_path.is_file():
        errors.append("Thiếu boxes.xml")
    else:
        try:
            raw = xml_path.read_bytes()
            if b"\x00" in raw or b"<!DOCTYPE" in raw.upper() or b"<!ENTITY" in raw.upper():
                raise ValueError("XML encoding hoặc DTD không hợp lệ")
            root = ET.fromstring(raw.decode("utf-8-sig"))
            if root.tag != "annotations" or root.findtext("version") != "1.1":
                errors.append("XML không phải CVAT for images 1.1")
            if root.findtext("meta/task/name") != "Day17-ai-images":
                errors.append("Sai task name trong XML")
            xml_names: set[str] = set()
            dimensions = {}
            for p in files:
                try:
                    with Image.open(p) as im:
                        dimensions[p.name] = im.size
                except OSError:
                    pass
            for img in root.findall("image"):
                name = img.get("name", "")
                if name in xml_names:
                    errors.append(f"XML có ảnh trùng: {name}")
                xml_names.add(name)
                if name not in dimensions:
                    errors.append(f"XML có ảnh lạ: {name}")
                    continue
                width, height = dimensions[name]
                if (img.get("width"), img.get("height")) != (str(width), str(height)):
                    errors.append(f"{name}: kích thước XML sai")
                seen_boxes = set()
                if len(img.findall("box")) == 0:
                    errors.append(f"{name}: chưa có box nào; cần rà soát ảnh không annotation")
                for box in img.findall("box"):
                    label = box.get("label")
                    if label not in LABELS:
                        errors.append(f"{name}: sai label {label}")
                    try:
                        x1, y1, x2, y2 = (float(box.get(k, "nan")) for k in ("xtl", "ytl", "xbr", "ybr"))
                        if not (0 <= x1 < x2 <= width and 0 <= y1 < y2 <= height):
                            errors.append(f"{name}: box rỗng hoặc ngoài biên")
                        elif x2 - x1 < 20 or y2 - y1 < 20:
                            errors.append(f"{name}: box nhỏ hơn 20x20 px")
                        key = (label, x1, y1, x2, y2)
                        if key in seen_boxes:
                            errors.append(f"{name}: annotation trùng")
                        seen_boxes.add(key)
                    except ValueError:
                        errors.append(f"{name}: tọa độ box không phải số hữu hạn")
                    if box.get("occluded", "0") not in {"0", "1"}:
                        errors.append(f"{name}: occluded không hợp lệ")
            if xml_names != set(dimensions):
                errors.append(f"Tập ảnh XML không khớp: thiếu={sorted(set(dimensions)-xml_names)}, thừa={sorted(xml_names-set(dimensions))}")
        except (OSError, UnicodeError, ET.ParseError, ValueError) as exc:
            errors.append(f"XML không hợp lệ: {exc}")

    # No hidden or non-image files are allowed in the submission folder except its two required metadata files.
    allowed = {p.name for p in files} | {"generation_manifest.csv", "boxes.xml"}
    unexpected = sorted(p.name for p in folder.iterdir() if p.name not in allowed and p.name != ".gitkeep")
    if unexpected:
        errors.append(f"File ngoài tập nộp trong ai_images/: {unexpected}")
    return errors


def main() -> int:
    configure_cli_output()
    errors = validate()
    if errors:
        print("FAIL")
        for error in errors:
            print("-", error)
        return 1
    print("PASS: cấu trúc ảnh, manifest và XML hợp lệ. Kiểm định trực quan phải được xác nhận riêng.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
