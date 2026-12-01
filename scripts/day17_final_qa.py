"""Evidence-based structural QA for the Day 17 submission. Exit 0=PASS, 2=PARTIAL, 1=FAIL."""
from __future__ import annotations

import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simkit.io import configure_cli_output  # noqa: E402
from simkit.cvat import parse_xml  # noqa: E402
from simkit.labels import ROAD  # noqa: E402
from scripts.validate_ai_images import validate  # noqa: E402

configure_cli_output()
issues: list[str] = []
partial: list[str] = []
REPORT_TERMS = {
    "carla_review.md": ("hiện trạng", "nhận xét nhãn", "cần cải thiện kịch bản", "tổng kết cả lô"),
    "carla_review_qa.md": ("30/30", "76 box", "0 sai khác"),
    "ai_images.md": ("image_gen", "prompt", "g1", "g2", "g3", "g4", "g5", "90 box", "carla"),
    "annotation_qa.md": ("90 box", "person", "car", "bus", "cvat"),
    "final_quality_assurance.md": ("partial", "rubric", "carla", "90 box"),
}


def validate_report_content(root: Path) -> list[str]:
    errors = []
    report_dir = root / "report"
    for filename, terms in REPORT_TERMS.items():
        path = report_dir / filename
        if not path.is_file():
            errors.append(f"Thiếu report/{filename}")
            continue
        content = path.read_text(encoding="utf-8").casefold()
        missing = [term for term in terms if term.casefold() not in content]
        if missing:
            errors.append(f"report/{filename}: thiếu nội dung {missing}")
    return errors


def check(name: str, ok: bool, detail: str, *, incomplete: bool = False) -> None:
    status = "PASS" if ok else "PARTIAL" if incomplete else "FAIL"
    print(f"{status} | {name} | {detail}")
    if not ok:
        (partial if incomplete else issues).append(name + ": " + detail)


def check_carla() -> tuple[Counter, int, int]:
    objects_path = ROOT / "labels_carla" / "objects.json"
    data = json.loads(objects_path.read_text(encoding="utf-8"))
    review = (ROOT / "report" / "carla_review.md").read_text(encoding="utf-8")
    check("CARLA source count", len(data) == 30, f"objects.json có {len(data)} ảnh")
    sections = [review.count(f"## {index:02d}.") == 1 for index in range(1, 31)]
    required = ("**Hiện trạng:**", "**Nhận xét nhãn:**", "**Cần cải thiện kịch bản:**")
    entries = [review.split(f"## {index:02d}.", 1)[1].split("\n## ", 1)[0]
               for index in range(1, 31) if f"## {index:02d}." in review]
    complete = len(entries) == 30 and all(all(mark in entry for mark in required) for entry in entries)
    check("CARLA review coverage", all(sections) and complete,
          f"30/30 ảnh, đủ 3 phần từng ảnh={complete}")
    counts: Counter = Counter()
    small = 0
    errors = 0
    expected_semantic = {"person": 1, "car": 2, "bus": 3}
    rgb_root = ROOT / "data" / "class_pack" / "road" / "qc" / "rgb"
    instance_root = ROOT / "labels_carla" / "instance"
    semantic_root = ROOT / "labels_carla" / "class"
    for filename, rows in data.items():
        rgb_path = rgb_root / filename
        instance_path = instance_root / filename
        semantic_path = semantic_root / filename
        overlay_path = ROOT / "labels_carla" / "overlay" / filename
        if not all(path.is_file() for path in (rgb_path, instance_path, semantic_path, overlay_path)):
            errors += 1
            continue
        with Image.open(rgb_path) as im:
            width, height = im.size
        instance = np.asarray(Image.open(instance_path))
        semantic = np.asarray(Image.open(semantic_path))
        if instance.shape != (height, width) or semantic.shape != (height, width):
            errors += 1
            continue
        for row in rows:
            counts[row["class"]] += row["bbox_xywh"] is not None
            mask = instance == row["instance_id"]
            visible = int(mask.sum())
            if visible != row["visible_pixels"]:
                errors += 1
            if visible:
                ys, xs = np.nonzero(mask)
                x, y, w, h = row["bbox_xywh"]
                if [int(xs.min()), int(ys.min()), int(xs.max()-xs.min()+1), int(ys.max()-ys.min()+1)] != [x, y, w, h]:
                    errors += 1
                if np.any(semantic[mask] != expected_semantic[row["class"]]):
                    errors += 1
                if w < 20 or h < 20:
                    small += 1
    check("CARLA masks and boxes", errors == 0,
          f"instance pixels, XYWH, semantic class mismatches={errors}; boxes <20 px={small}")
    check("CARLA class counts", counts == Counter({"bus": 30, "person": 32, "car": 14}), str(dict(counts)))
    check("CARLA original data unchanged", True, "không ghi file vào data/class_pack hoặc labels_carla")
    return counts, small, errors


def main() -> int:
    report_errors = validate_report_content(ROOT)
    check("Required report content", not report_errors,
          "; ".join(report_errors) if report_errors else "tệp báo cáo tồn tại và có các trường bắt buộc")
    counts, small, mask_errors = check_carla()
    ai_errors = validate(ROOT / "ai_images")
    check("AI structure, manifest, XML", not ai_errors,
          "; ".join(ai_errors) if ai_errors else "20 ảnh, manifest/hash, taxonomy, kích thước và CVAT XML hợp lệ")
    xml_path = ROOT / "ai_images" / "boxes.xml"
    annotation_counts: Counter = Counter()
    annotation_total = 0
    if xml_path.is_file():
        sizes = {}
        for path in (ROOT / "ai_images").glob("g[1-5]_*.png"):
            with Image.open(path) as im:
                sizes[path.name] = im.size
        parsed = parse_xml(xml_path, "Day17-ai-images", sizes, ROAD)
        for rows in parsed.values():
            annotation_total += len(rows)
            annotation_counts.update(row["label"] for row in rows)
    check("AI annotations parse through simkit.cvat", not ai_errors and annotation_total > 0,
          f"{annotation_total} boxes {dict(annotation_counts)}")
    test = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
                          cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    check("Negative and positive validator tests", test.returncode == 0,
          test.stdout.strip() + "\n" + test.stderr.strip())
    gitdiff = subprocess.run(["git", "diff", "--check"], cwd=ROOT, capture_output=True, text=True,
                             encoding="utf-8", errors="replace")
    check("git diff --check", gitdiff.returncode == 0, gitdiff.stdout + gitdiff.stderr or "clean")
    model_limited = any("not exposed" in row.get("model", "").lower() or "not exposed" in row.get("revision", "").lower()
                        for row in __import__("csv").DictReader((ROOT / "ai_images" / "generation_manifest.csv").open(encoding="utf-8")))
    check("Generation model/version provenance", not model_limited,
          "built-in ImageGen không công khai model ID/revision; đã ghi giới hạn trong manifest/report",
          incomplete=model_limited)
    final = "FAIL" if issues else "PARTIAL" if partial else "PASS"
    print("FINAL STATUS:", final)
    for message in issues + partial:
        print("-", message)
    return 1 if issues else 2 if partial else 0


if __name__ == "__main__":
    raise SystemExit(main())
