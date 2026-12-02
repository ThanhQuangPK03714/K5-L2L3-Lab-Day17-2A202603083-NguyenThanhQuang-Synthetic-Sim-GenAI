"""Negative and positive tests for the submission image-package validator."""
import csv
import hashlib
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.validate_ai_images import validate  # noqa: E402
from simkit.cvat import write_xml  # noqa: E402
from simkit.io import write_csv  # noqa: E402

FIELDS = ("filename", "group", "model", "revision", "prompt", "negative_prompt", "seed", "width",
          "height", "steps", "guidance_scale", "scheduler", "sha256", "status", "reason")


class PackageFixture(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        self.rows = []
        self.sizes = {}
        self.boxes = {}
        for group_no in range(1, 6):
            for index in range(1, 5):
                name = f"g{group_no}_{index:02d}.png"
                image = Image.new("RGB", (256, 144), (group_no * 30, index * 35, 90))
                image.save(self.folder / name)
                data = (self.folder / name).read_bytes()
                self.rows.append({"filename": name, "group": f"g{group_no}", "model": "tool/model",
                                  "revision": "not exposed", "prompt": "A valid prompt", "negative_prompt": "not supported",
                                  "seed": "not exposed", "width": "256", "height": "144", "steps": "not exposed",
                                  "guidance_scale": "not exposed", "scheduler": "not exposed",
                                  "sha256": hashlib.sha256(data).hexdigest(), "status": "accepted", "reason": "reviewed"})
                self.sizes[name] = (256, 144)
                self.boxes[name] = [{"label": "person", "bounds": [30, 30, 120, 120], "occluded": "0", "attributes": {}}]
        self.save()

    def tearDown(self):
        self.temp.cleanup()

    def save(self):
        write_csv(self.folder / "generation_manifest.csv", FIELDS, self.rows)
        write_xml(self.folder / "boxes.xml", "Day17-ai-images", self.sizes, self.boxes)

    def edit_manifest(self, name, key, value):
        next(row for row in self.rows if row["filename"] == name)[key] = value
        write_csv(self.folder / "generation_manifest.csv", FIELDS, self.rows)

    def test_valid_package_passes(self):
        self.assertEqual(validate(self.folder), [])

    def test_no_images_fails(self):
        for path in self.folder.glob("g[1-5]_*.png"):
            path.unlink()
        self.assertTrue(any("Không có ảnh" in e for e in validate(self.folder)))

    def test_twenty_images_is_valid_boundary(self):
        self.assertEqual(validate(self.folder), [])

    def test_fewer_than_twenty_fails(self):
        removed = {"g5_03.png", "g5_04.png"}
        for name in removed:
            (self.folder / name).unlink()
            self.sizes.pop(name)
            self.boxes.pop(name)
        self.rows = [row for row in self.rows if row["filename"] not in removed]
        self.save()
        self.assertTrue(any("20" in e for e in validate(self.folder)))

    def test_box_count_is_not_fixed(self):
        self.boxes["g1_01.png"].append({"label": "car", "bounds": [130, 20, 220, 80], "occluded": "0", "attributes": {}})
        self.save()
        self.assertEqual(validate(self.folder), [])

    def test_missing_group_fails(self):
        for name in list(self.sizes):
            if name.startswith("g5_"):
                (self.folder / name).unlink()
                self.sizes.pop(name)
                self.boxes.pop(name)
        self.rows = [r for r in self.rows if r["group"] != "g5"]
        self.save()
        self.assertTrue(any("nhóm g5" in e.casefold() for e in validate(self.folder)))

    def test_group_below_four_fails(self):
        row = self.rows.pop()
        row["filename"], row["group"] = "g1_05.png", "g1"
        old = self.folder / "g5_04.png"
        color_image = Image.new("RGB", (256, 144), (255, 1, 1)); color_image.save(self.folder / row["filename"])
        row["sha256"] = hashlib.sha256((self.folder / row["filename"]).read_bytes()).hexdigest()
        self.sizes.pop(old.name); self.boxes.pop(old.name); old.unlink()
        self.rows.append(row); self.sizes[row["filename"]] = (256, 144)
        self.boxes[row["filename"]] = [{"label": "person", "bounds": [30, 30, 120, 120], "occluded": "0", "attributes": {}}]
        self.save()
        self.assertTrue(any("nhóm g5 có 3" in e.casefold() for e in validate(self.folder)))

    def test_pending_and_rejected_fail(self):
        self.edit_manifest("g1_01.png", "status", "generated_pending_review")
        self.assertTrue(any("accepted" in e for e in validate(self.folder)))
        self.edit_manifest("g1_01.png", "status", "rejected")
        self.assertTrue(any("accepted" in e for e in validate(self.folder)))

    def test_missing_xml_image_fails(self):
        root = ET.parse(self.folder / "boxes.xml").getroot()
        root.remove(root.findall("image")[-1])
        ET.ElementTree(root).write(self.folder / "boxes.xml", encoding="utf-8", xml_declaration=True)
        self.assertTrue(any("không khớp" in e for e in validate(self.folder)))

    def test_wrong_class_fails(self):
        root = ET.parse(self.folder / "boxes.xml").getroot(); root.find("image/box").set("label", "motorcycle")
        ET.ElementTree(root).write(self.folder / "boxes.xml", encoding="utf-8", xml_declaration=True)
        self.assertTrue(any("sai label" in e for e in validate(self.folder)))

    def test_bad_coordinates_fail(self):
        root = ET.parse(self.folder / "boxes.xml").getroot(); root.find("image/box").set("xbr", "300")
        ET.ElementTree(root).write(self.folder / "boxes.xml", encoding="utf-8", xml_declaration=True)
        self.assertTrue(any("ngoài biên" in e for e in validate(self.folder)))

    def test_wrong_dimensions_fail(self):
        root = ET.parse(self.folder / "boxes.xml").getroot(); root.find("image").set("width", "999")
        ET.ElementTree(root).write(self.folder / "boxes.xml", encoding="utf-8", xml_declaration=True)
        self.assertTrue(any("kích thước XML sai" in e for e in validate(self.folder)))

    def test_sha_mismatch_fails(self):
        self.edit_manifest("g1_01.png", "sha256", "0" * 64)
        self.assertTrue(any("SHA256" in e for e in validate(self.folder)))

    def test_missing_metadata_fails(self):
        self.edit_manifest("g1_01.png", "prompt", "")
        self.assertTrue(any("thiếu metadata prompt" in e for e in validate(self.folder)))

    def test_duplicate_annotation_fails(self):
        root = ET.parse(self.folder / "boxes.xml").getroot(); image = root.find("image"); image.append(ET.fromstring(ET.tostring(image.find("box"))) )
        ET.ElementTree(root).write(self.folder / "boxes.xml", encoding="utf-8", xml_declaration=True)
        self.assertTrue(any("annotation trùng" in e for e in validate(self.folder)))

    def test_duplicate_manifest_filename_fails(self):
        self.rows.append(dict(self.rows[0]))
        write_csv(self.folder / "generation_manifest.csv", FIELDS, self.rows)
        self.assertTrue(any("dòng manifest trùng" in e for e in validate(self.folder)))

    def test_box_smaller_than_twenty_pixels_fails(self):
        root = ET.parse(self.folder / "boxes.xml").getroot(); box = root.find("image/box")
        box.set("xbr", "45"); box.set("ybr", "45")
        ET.ElementTree(root).write(self.folder / "boxes.xml", encoding="utf-8", xml_declaration=True)
        self.assertTrue(any("nhỏ hơn 20x20" in e for e in validate(self.folder)))

    def test_unexpected_submission_file_fails(self):
        Image.new("RGB", (256, 144), (1, 2, 3)).save(self.folder / "contact_sheet.jpg")
        self.assertTrue(any("tên phải theo mẫu" in e.casefold() for e in validate(self.folder)))

    def test_duplicate_image_content_fails(self):
        source = self.folder / "g1_01.png"
        duplicate = self.folder / "g1_02.png"
        duplicate.write_bytes(source.read_bytes())
        self.edit_manifest("g1_02.png", "sha256", hashlib.sha256(duplicate.read_bytes()).hexdigest())
        self.assertTrue(any("trùng nội dung" in e for e in validate(self.folder)))


if __name__ == "__main__":
    unittest.main()
