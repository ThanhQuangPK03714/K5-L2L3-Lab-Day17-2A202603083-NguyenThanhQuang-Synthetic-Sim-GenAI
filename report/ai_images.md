# Report anh sinh bang AI

Sinh vien: **Nguyen Thanh Quang - 2A202603083**

## Trang thai thuc thi

**BLOCKED - khong co cong cu/model sinh anh tu van ban duoc xac nhan trong phien lam viec.**

Da kiem tra tool registry va khong tim thay truong hop text-to-image thuc te. Vi vay, khong co anh duoc sinh, khong tao placeholder bang Python, khong lay anh mang va khong ghi gia gia tri model hay hinh anh. Ket qua duoc dem truc tiep tu thu muc:

- Tong so anh AI trong `ai_images/`: **0**
- So anh giu: **0**
- So anh loai: **0** (khong co batch anh that de danh gia)
- G1-G5: moi nhom **0/5**

`ai_images/boxes.xml` chua ton tai vi chua co anh de annotation. `scripts/label_ai.py` se khong duoc chay voi danh sach gia; tool se duoc su dung sau khi nguoi dung cung anh AI that.

## Model / cong cu

- Model thuc te da dung: Khong co
- Phien ban: Khong xac dinh
- Cong cu thuc te: Khong co text-to-image tool trong session
- Nguon yeu cau tham khao: Stable Diffusion v1.5 trong GUIDE.md la huong dan tham khao, khong phai model da chay
- Giay phep tham khao: CreativeML OpenRAIL-M cho checkpoint SD 1.5; xem `data/class_pack/LICENSES/SD15.md`

## Prompt chuan bi cho 5 nhom

Tat ca anh se can khai bao loai goc nhin camera xe, kich thuoc 960x540 hoac ti le tuong duong va giu nui dung Viet Nam.

### G1 - Tre em sau xe buyt dang do

```text
Realistic dashcam photograph from a car in Vietnam, parked white or red city bus on the left or right side, a 7-10 year-old child naturally stepping out from directly behind the bus, clear child body proportions, Vietnamese residential street, roadside houses and scooters, daytime, mild traffic, visible pedestrian and bus, 960x540, natural color, no deformed hands, no duplicated objects
```

Negative prompt neu dung:

```text
cartoon, illustration, severe perspective distortion, duplicate people, missing bus, distorted vehicles, floating objects, deformed faces or hands, extra limbs, blurry entire frame, text, watermark
```

### G2 - Dem mua, nguoi bang qua duong

```text
Realistic Vietnamese dashcam photo at Hanoi street at night in heavy rain, one pedestrian clearly crossing on wet asphalt in front of a bus or car, bus and cars ahead, road reflections, street lights and headlights, camera mounted 1.6 m high, 960x540, visible raindrops and puddles, natural skin and vehicle shapes
```

Negative prompt:

```text
dry road, daytime, low realism, melted pedestrians, duplicate cars, deformed wheels, impossible road geometry, text, watermark
```

### G3 - Ngo hep Viet Nam ban ngay

```text
Realistic daytime dashcam view inside a narrow Vietnamese alley, Hanoi or Ho Chi Minh City style, dense but believable parked cars and motorbikes, multiple walking people, shopfront signs and overhead wires, wide enough view for street visibility, natural Vietnamese architecture, 960x540
```

Negative prompt:

```text
wide highway, rural road, European architecture, unrealistic building spacing, duplicated wheels, distorted traffic, severe deformed people
```

### G4 - Suong mu hoac nguoc sang

```text
Realistic Vietnamese road dashcam photo in dense fog or strong backlight, a bus and cars ahead, one person standing or walking on roadside, Vietnamese road signs and vegetation, fog gradient or sun flare physically plausible, 960x540, keep all major objects distinguishable
```

Negative prompt:

```text
pure white frame, fully invisible subjects, night rain, synthetic geometry artifacts, deformed bus, duplicate headlights, text, watermark
```

### G5 - Duong pho dong duc gio tan tam

```text
Realistic Vietnamese rush-hour dashcam view in a crowded city street, traffic density with buses, cars and pedestrians, motorbike riders may be present but not labelled, Hanoi or Ho Chi Minh style urban buildings, wet or dry road, natural traffic movement, 960x540
```

Negative prompt:

```text
gridlock impossible, every lane blocked by duplicate buses, deformed vehicles, severe body distortion, impossible object overlap, text, watermark
```

## Thong so sinh anh de nguoi dung dung khi co model

- Resolution: 960x540 neu duy tri tinh tuong duong voi CARLA.
- Guidance: 7-10 neu tool ho tro.
- Steps: 30-50.
- Seed: ghi moi seed true cho tung anh va khong dua seed gia vao report.
- Sampler: ghi sampler thuc te sau khi sinh.
- Negative prompt: ghi rieng theo nhom neu model ho tro.
- So luong ban dau du kien: 5 anh moi nhom, 25 anh.
- So anh giu muc tieu: 20-25 neu moi nhom it nhat 4 anh.

## Lỗi thường gặp cần rà thủ công

- Tay, chan, khuon mat nguoi bi bien dang.
- Banh xe, guong va than xe buýt bi loi.
- Vat the chong lan vo ly va nguoi nam tren xe.
- No text, watermark, logo gia.
- Architecture/phuong tien khong Viet Nam.
- Anh qua nhat / qua toi, khong duy tri dashcam view.
- Box nhan kho co the khong xac minh.

## Chat luong anh

Chua co bang chung anh AI, nen muc nay la **NOT RATED**, khong dua ra ket luan gia ve quality score.

## So sanh voi CARLA

- CARLA co 30 anh va overlay nhan, duoc quan sat; AI chua co file.
- CARLA co anh 960x540, dem mua, xe buyt va person; du lieu AI du dinh bo sung ngõ hep, tre em sau xe buyt, suong mu va gio tan tam.
- AI du dinh co loi ich ve bối canh Viet Nam va diversity; CARLA mang lai realistic simulator segmentation va repeatable seed.
- Van de AI/anh mixer chi co the danh gia sau khi co file that.

## Uu diem du kien cua AI

- Bu sung phong canh Viet Nam va architecture.
- Tang bien the ve weather, crowd va occlusion.
- Co the tao child emerge va alley scenes chua du trong CARLA.

## Nhược điểm du kien cua AI

- Co the sinh body/vehicle artefact.
- Prompt co the huong loai, gore or perspective.
- Co the mat ground-truth che do khong co mask.

## Gia tri ket hop hai nguon

- Sau khi co AI:
  - Giu CARLA ground truth bbox/mask lam source high fidelity.
  - Dung AI augment Vietnam context va edge cases.
  - Chay box visual QA va loai anh failed.
  - Training can tach train/val theo group de khong leak same image style.
