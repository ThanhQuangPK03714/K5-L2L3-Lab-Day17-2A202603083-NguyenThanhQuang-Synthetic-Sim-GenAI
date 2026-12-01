# Final Quality Assurance va Rubric

Sinh vien: **Nguyen Thanh Quang - 2A202603083**

Ngay kiem tra: 2026-12-01

## Tong quan trang thai

| Phase | Trang thai | Bang chung |
|---|---|---|
| Phase 1 repository audit | PASS | `report/phase1_repository_audit.md`; virtual environment Python 3.12.10; dependencies import thanh cong |
| Phase 2 CARLA review | PASS | 30 heading va 30 RGB/overlay trong report |
| Phase 3 AI images | BLOCKED | `ai_images/` co 0 image; khong co text-to-image tool/model trong session |
| Phase 4 annotation | BLOCKED | Khong co anh AI, nen khong the tao XML an toan |
| Phase 5 AI report | PARTIAL | Prompt, proc, so lieu va ly giai blocker da co; model thuc te khong co |
| Phase 6 QA | PASS/PARTIAL/BLOCKED | CARLA va repo QA dat PASS; AI va XML BLOCKED |
| Phase 7 rubric | Hoan thanh tu danh gia | Duoi day |

## CARLA QA

| Kiem tra | Ket qua | Bang chung |
|---|---|---|
| Du 30 anh | PASS | 30 entry trong `labels_carla/objects.json` |
| Overlay trung voi objects | PASS | Set ten overlay = set key JSON |
| RGB review source | PASS | 120 RGB; 30 duoc ghi trong report |
| Moi anh co 3 muc | PASS | Report co heading va day 3 muc cho 30 frame |
| Co tong ket lo | PASS | Co ba van de lap lai, van de nghiem trong, tinh huong thieu va de xuat |
| Dim 960x540 | PASS | Kiem tra 30 overlay |
| Co source official | PASS | `labels_carla/README.md`, khong dung road/qc/v1.json |
| git diff check | PASS | Khong co whitespace error |

## AI IMAGE QA

| Kiem tra | Ket qua | Ly do |
|---|---|---|
| 20-30 anh | FAIL/BLOCKED | 0 file thuc te |
| 5 nhom G1-G5 | BLOCKED | 0 file moi nhom |
| Moi nhom >=4 | BLOCKED | Khong co anh |
| Anh mo duoc | BLOCKED | Khong co file |
| Placeholder | PASS | Khong tao placeholder |
| Anh mang thay the | PASS | Khong lay anh mang |
| Gia model/version | PASS | Khong bieu dien gia gia tri |
| Prompt cho 5 nhom | PASS | Da ghi trong report |

## ANNOTATION QA

| Kiem tra | Ket qua | Ly do |
|---|---|---|
| XML ton tai | BLOCKED | Khong co anh AI va khong co XML |
| Schema | CHUA XAC DINH | Khong generate XML gia |
| Class hop le | CHUA XAC DINH | Khong co box thuc te |
| So box | 0 | Khong co anh |
| Tool official | PASS hoat dong | script exits `Chua co anh nao trong ai_images/` |

## REPORT QA

| Kiem tra | Ket qua | Bang chung |
|---|---|---|
| Report AI ton tai | PASS | `report/ai_images.md` |
| Co prompt G1-G5 | PASS | 5 section prompt |
| Co model/tool | PARTIAL | Ghi ro khong co tool/model; khong bịa model |
| Co so anh sinh/giu/loai | PASS | 0/0/0 duoc dem tu thu muc |
| Co loi thuong gap | PASS | Danh sach loi can kiem thu cong |
| Co so sanh CARLA | PASS | Co khac biet va gia tri ket hop |

## GIT QA

- Git branch: `main`, remote goc giu nguyen.
- Git status co audit/report updates va `.vscode/` untracked tu phien truoc.
- Khong thay doi remote.
- Khong commit/push.
- Khong thay du lieu CARLA goc.
- Khong thay `labels_carla/objects.json`, mask, RGB hay overlay.
- `git diff --check`: PASS.
- Can nguoi dung xem kĩ `.vscode/` truoc khi nộp neu thu muc nay co file khong can thiet.

## Rubric

| Tieu chi | Diem toi da | Tu danh gia | Trang thai | Bang chung |
|---|---:|---:|---|---|
| Nhan xet tung anh CARLA va nhan | 35 | 32 | PASS/PARTIAL | 30 frame RGB/overlay, object so sanh va de xuat rieng |
| Tong ket lo va de xuat kich ban | 15 | 14 | PASS/PARTIAL | Co 3 van de lap lai, nghiem trong, thieu va 5 de xuat |
| 20-30 anh AI | 15 | 0 | BLOCKED | Khong co tool thuc te; 0 anh trong `ai_images/` |
| Box person/car/bus | 25 | 0 | BLOCKED | Khong co anh/box/XML |
| AI report | 10 | 5 | PARTIAL | Prompt, thong tin, so lieu that, so sanh va blocker day du; model thuc te khong duoc sinh |
| **Tong** | **100** | **51** | **PARTIAL** | CARLA dat 46/50; AI+annotation vay bang 0/40; report 5/10 |

Ghi chu: self-score khong cong diem maximum cho muc khong co bang chung. Diem CARLA khong dat 50/50 hoan toan vi mat mot thong tin pitch/rain cụ thể trong tung frame can manual confirmation.

## FAIL/PARTIAL/BLOCKED va cach giai quyet

1. **Synthetic AI - BLOCKED**
   - Nguyen nhan: khong co cong cu text-to-image or uploaded checkpoint trong session.
   - Yeu cau thieu: nguoi dung/servie ben ngoai tao 25 anh G1-G5.
   - Hanh dong tiep theo: chon model duoc phep, sinh 5 anh moi nhom, ghi seed/step/sampler/model, tai anh vao `ai_images/`.
2. **Bounding box/XML - BLOCKED**
   - Nguyen nhan: box and XML cannot exist without real AI images.
   - Yeu cau thieu: anh AI da duoc chot.
   - Hanh dong tiep theo: chay `python scripts/label_ai.py`, visual label, tai XML.
3. **Model report - PARTIAL**
   - Nguyen nhan: khong co model thuc te.
   - Yeu cau thieu: real model ID/version/tool/parameters.
   - Hanh dong tiep theo: thay thong tin placeholder/barrier bang metadata that sau khi sinh.

## Luong nộp

No commit/push duoc thuc hien.

Lenh kiem tra cua nguoi dung:

```powershell
git --no-pager status
git --no-pager diff --stat
git --no-pager diff --check
git --no-pager diff -- report/carla_review.md report/ai_images.md report/phase1_repository_audit.md report/final_quality_assurance.md
```

Lenh nộp sau khi nguoi dung tuan thu ban kich va hoan thanh anh AI:

```powershell
git add -A
git diff --cached --stat
git commit -m "Nop bai Day 17"
git push
```
