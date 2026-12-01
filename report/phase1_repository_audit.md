# Day17 - Repository Audit / Kiem tra kho luu tru

## 1. Thong tin repository

- Sinh vien: Nguyen Thanh Quang - 2A202603083
- Bai: Day17 - Synthetic Sim GenAI
- He dieu hanh: Windows
- Branch hien tai: `main`
- Tracking: `origin/main`
- Remote `origin`: `https://github.com/ThanhQuangPK03714/K5-L2L3-Lab-Day17-2A202603083-NguyenThanhQuang-Synthetic-Sim-GenAI`
- Git working tree co thay doi: clean tren cac file du an; co thu muc chua tracked `.vscode/`.
- Khong thay doi remote, branch hoac lich su Git.

## 2. Danh tinh va yeu cau hoc thuat

- Ten va MSSV se duoc su dung nguyen ven: **Nguyen Thanh Quang - 2A202603083**.
- Nguon rubric/yeu cau co tham quyen la `README.md`, `SCENARIO.md`, `GUIDE.md`, `CHECKLIST.md` va `labels_carla/README.md`.
- Du lieu CARLA goc va nhan goc khong duoc sua; chi ghi vao file review.
- Khong tao placeholder, khong lay anh mang va khong bieu dien ket qua gia lap la anh AI sinh thuc te.

## 3. Cau truc du lieu

- 120 anh RGB goc trong `data/class_pack/road/qc/rgb/`.
- 30 anh review trong `labels_carla/overlay/`.
- 30 file semantic mask trong `labels_carla/class/`.
- 30 file instance mask trong `labels_carla/instance/`.
- Annotation official 30 entry trong `labels_carla/objects.json`.
- Tat ca overlay co kich thuoc 960 x 540.
- Tap ten file 30 overlay khop 30 key trong `objects.json`.
- Thu muc `ai_images/` hien co 0 anh AI.

## 4. Cac file da co

| Yeu cau | File hien co | Trang thai |
|---|---|---|
| CARLA review | `report/carla_review.md` | Ton tai, dang trong/cho viec review |
| AI report | `report/ai_images.md` | Ton tai, dang trong/cho du lieu thuc te |
| CARLA source | `SCENARIO.md`, `GUIDE.md`, `CHECKLIST.md` | Co du |
| CARLA label source | `labels_carla/README.md`, `objects.json`, `overlay/`, `class/`, `instance/` | Co du |
| Annotation tool | `scripts/label_ai.py`, `simkit/editor.html`, `simkit/cvat.py` | Co du |

## 5. Mapping yeu cau -> file -> kiem tra -> bang chung

| Yeu cau | File can hoan thanh | Cach kiem tra | Bang chung |
|---|---|---|---|
| Review 30 anh CARLA va nhan | `report/carla_review.md` | Dem heading, 3 dong moi anh, so sanh RGB/overlay/JSON | 30 overlay va 30 RGB review doi chieu |
| Tong ket va de xuat S-01 | `report/carla_review.md` | Kiem tra muc tong ket khong trong | Bao cao se danh sach du lieu quan sat |
| 20-30 anh AI 5 nhom | `ai_images/g*.png` | Dem anh mo duoc, dem theo prefix | Hien tai 0, can tool sinh anh ngoai hoac boc tache |
| Box AI va XML | `ai_images/boxes.xml` | Parse XML, box/schema/kich thuoc/class/bien | Chua ton tai |
| Report AI | `report/ai_images.md` | Doi chieu prompt/model/number/count voi file | Chua co bang chung anh thuc te |
| QA cuoi cung | `report/final_quality_assurance.md` | Chay QA script va git diff check | Da tao sau cac phase |
| Rubric tu danh gia | `report/final_quality_assurance.md` | Lien ket diem voi bang chung | Da tao sau QA |

## 6. Cac file con thieu

- `report/phase1_repository_audit.md` duoc tao boi phase nay.
- `ai_images/*.png`: 0 file.
- `ai_images/boxes.xml`: chua ton tai.
- Noi dung 30 muc CARLA: da hoan thanh trong `report/carla_review.md`.
- Noi dung report AI: da hoan thanh o muc BLOCKED/PARTIAL voi du lieu that.
- `report/final_quality_assurance.md`: da ton tai sau QA cuoi cung.

## 7. Loi va risk phat hien

- Python global dang la **3.11.9**, trong khi de bai yeu cau Python 3.12.
- Virtual environment `.venv` dang dung **Python 3.12.10**, du dieu kien hoat dong repository.
- Pillow 11.3.0, NumPy 2.2.6 va PyYAML 6.0.2 trong `.venv` co the import thanh cong.
- AI generation chua co anh va chua co bang chung tool/model duoc bat.
- Working tree co `.vscode/` chua tracked; can kiem tra no co du lieu nhay cam/file tam khong can thiet truoc khi nộp.
- Khong thay doi du lieu goc trong audit nay.

## 8. Kha nang thuc thi

- Thuc thi annotation tool bang `.venv/Scripts/python.exe scripts/label_ai.py` la kha thi khi da co it nhat 1 anh hop le trong `ai_images/`.
- Co the xu ly CSV/JSON/XML/Pillow va chay QA bang Python trong `.venv`.
- Co the quan sat RGB/overlay bang anh tren dia dia va tao nhan xet dua tren noi dung thuc te.
- Chua co xac nhan cong cu sinh anh thuc te trong session hien tai; vi vay khong the ghi 25 anh da sinh neu khong co file va model.

## 9. Phan tu dong hoa va cong cu ben ngoai

- Tu dong hoa da co the lam:
  - Dem/file check kich thuoc anh.
  - Kiem tra XML parsing/schema/xac dinh box bien.
  - Kiem tra su khop ten anh va dim.
  - Sinh template review CARLA tu danh sach official.
- Cong cu ben ngoai/bat buoc:
  - Nguon model sinh anh neu nguoi dung muon tao 25 anh that.
  - Trinh duyet de dung annotation UI va tai XML neu co anh AI.
  - Kiem tra thu cong anh AI va box khi visual QA can thiet.

## 10. Ke hoach khac phuc va thu tu thuc hien

1. Hoan thanh 30 review CARLA bang quan sat RGB va overlay, so voi JSON official.
2. Kiem tra so luong AI hien co; neu khong co tool sinh anh, ghi ro BLOCKED va khong lap placeholder.
3. Neu co anh AI thuc te, label bang script official va xuat XML.
4. Viet report AI chi dung model/prompt/so lieu khop file.
5. Chay QA anh, XML, report, git va tao final QA/rubric.
6. Chay review lan cuoi; khong commit/push.
