"""Validate Day17 AI image files and generation manifest without editing data."""
import csv, hashlib, sys
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]; folder=ROOT/"ai_images"; manifest=folder/"generation_manifest.csv"
allowed={"g1","g2","g3","g4","g5"}; errors=[]; images=sorted(p for p in folder.iterdir() if p.suffix.lower() in {".png",".jpg",".jpeg",".webp"})
for p in images:
 try:
  with Image.open(p) as im:
   im.verify()
  with Image.open(p) as im:
   if im.width<256 or im.height<144: errors.append(f"{p.name}: resolution too small")
 except Exception as e: errors.append(f"{p.name}: unreadable ({e})")
if len({p.name.casefold() for p in images})!=len(images): errors.append("duplicate filenames")
if not manifest.exists(): print(f"Images: {len(images)}; manifest: missing; errors: {errors}"); sys.exit(1 if errors else 2)
with manifest.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f))
if rows and not {"filename","group","model","prompt","seed","parameters","status","sha256"}<=set(rows[0]): errors.append("manifest schema incomplete")
seen=set()
for r in rows:
 name=r.get("filename",""); path=folder/name
 if name in seen: errors.append(f"duplicate manifest row: {name}")
 seen.add(name)
 if not path.is_file(): errors.append(f"missing image: {name}"); continue
 if r.get("group") not in allowed or not name.startswith(r.get("group","")+"_"): errors.append(f"group/name mismatch: {name}")
 if r.get("status") not in {"generated_pending_review","accepted","rejected"}: errors.append(f"invalid status: {name}")
 if hashlib.sha256(path.read_bytes()).hexdigest()!=r.get("sha256"): errors.append(f"hash mismatch: {name}")
print(f"Images={len(images)} manifest_rows={len(rows)} groups="+str({g:sum(r.get("group")==g and r.get("status")=="accepted" for r in rows) for g in sorted(allowed)}))
if errors: print("FAIL:","; ".join(errors)); sys.exit(1)
print("PASS: files open and manifest matches existing image files; visual acceptance remains manual.")
