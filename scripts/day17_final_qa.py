"""Day17 final evidence-based QA. Exit 0=PASS, 2=PARTIAL/BLOCKED, 1=FAIL."""
import csv,json,subprocess,sys,xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1]; issues=[]; blocked=[]
def ck(label,ok,msg,block=False):
 print(("PASS" if ok else "BLOCKED" if block else "FAIL")+" | "+label+" | "+msg)
 if not ok: (blocked if block else issues).append(label+": "+msg)
review=(R/"report/carla_review.md").read_text(encoding="utf-8"); data=json.loads((R/"labels_carla/objects.json").read_text(encoding="utf-8")); names=list(data); ck("CARLA count",len(names)==30,f"JSON {len(names)}")
ck("CARLA review sections",all(review.count("## "+f"{i:02d}.")==1 for i in range(1,31)) and all(s in review for s in ["T?ng k?t c? l?","Hi?n tr?ng","Nh?n x?t nh?n","C?n c?i thi?n"]),"30 entries and three review components")
bus=[o["visibility"] for v in data.values() for o in v if o["class"]=="bus"]; ck("CARLA visibility",abs(min(bus)-.660)<1e-9 and "0.660" in review and "0.862" in review,"JSON bus range="+str((min(bus),max(bus))))
images=[p for p in (R/"ai_images").glob("*") if p.suffix.lower() in {".png",".jpg",".jpeg",".webp"}]; groups={f"g{i}":sum(p.name.startswith(f"g{i}_") for p in images) for i in range(1,6)}; ck("AI images",20<=len(images)<=30 and min(groups.values(),default=0)>=4,f"count={len(images)} groups={groups}",block=not images)
manifest=R/"ai_images/generation_manifest.csv"; ck("AI manifest",manifest.exists(),"present" if manifest.exists() else "missing",block=not manifest.exists())
xml=R/"ai_images/boxes.xml"; ck("Annotation XML",xml.exists(),"present" if xml.exists() else "missing",block=not xml.exists())
for f in ["carla_review_qa.md","annotation_qa.md"]: ck("Report "+f,(R/"report"/f).exists(),"present" if (R/"report"/f).exists() else "missing",block=not (R/"report"/f).exists())
try:
 rem=subprocess.check_output(["git","remote","get-url","origin"],cwd=R,text=True).strip(); ck("Git origin", "ThanhQuangPK03714" in rem,rem)
 branch=subprocess.check_output(["git","branch","--show-current"],cwd=R,text=True).strip(); ck("Git branch",branch=="main",branch)
 diff=subprocess.run(["git","diff","--check"],cwd=R,capture_output=True,text=True); ck("Git whitespace",diff.returncode==0,diff.stdout+diff.stderr or "clean")
except Exception as e: ck("Git inspection",False,str(e))
status="FAIL" if issues else "BLOCKED" if blocked else "PASS"; print("FINAL STATUS:",status);sys.exit(1 if issues else 2 if blocked else 0)
