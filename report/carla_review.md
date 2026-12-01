# Report review lo anh CARLA

Sinh vien: **Nguyen Thanh Quang - 2A202603083**

Kich ban: [S-01](../SCENARIO.md), nguoi bang qua duong truoc xe buyt, dem mua. Moi ket luan duoc doi chieu voi anh RGB va [overlay nhan](../labels_carla/README.md); `objects.json` chi duoc dung de kiem tra box, lop va visibility.

## 01. 0043cbf5.png

![RGB 0043cbf5](../data/class_pack/road/qc/rgb/0043cbf5.png)

![Nhan 0043cbf5](../labels_carla/overlay/0043cbf5.png)

- Hien trang: Chieu dem/chieu sang do thi; mat duong uot, co dac diem phan xa. Xe buyt chiem rong tu 224 den 803 px va gap gan nhu toan tam nhin; nguoi di bo dang o phia ben phai xe buyt, khong bi che toan bo. Ground truth cho person tai [528,208,42,128], visibility 1.0.
- Nhận xét nhãn: Xe buyt co box [224,73,579,242], visibility 0.986 va mask tren overlay phu hop voi than xe; person box om sat nguoi thay ra va dung lop. Khong xac minh thay vat the visible bi thieu nhan; cac instance car/person visibility 0 trong JSON la che hoac ngoai khung va box null, phu hop quy tac khong box.
- Can cai thien kich ban: Tang so frame o hang ngang day mau tu 0.5-1.5 m de ghi nguoi dan lop ra khoi vien che xe buyt.

## 02. 097fbf54.png

![RGB 097fbf54](../data/class_pack/road/qc/rgb/097fbf54.png)

![Nhan 097fbf54](../labels_carla/overlay/097fbf54.png)

- Hien trang: Anh dem mua, xe buyt lon o giua, nguoi o ben phai xuat hien to hon va cach danh may 620 px. Xe buyt chiem 659 px chieu rong, mat duong uot va co it traffic visible.
- Nhận xét nhãn: Box bus [96,52,659,271], person [620,207,48,145]; ca hai cung cap semngment va visibility 0.938/1.0. Phan box khong che tot than xe? Overlay cho thay bus duoc label day du; person box canh sat, khong co loi xac minh.
- Can cai thien kich ban: Dua them mot car nho o khoang cach trung tam o mat cat truoc cam va mot pedestrian thu hai cach person chinh 2-3 m de tang bien the giao thong.

## 03. 1351ff43.png

![RGB 1351ff43](../data/class_pack/road/qc/rgb/1351ff43.png)

![Nhan 1351ff43](../labels_carla/overlay/1351ff43.png)

- Hien trang: Canh dem mua; nguoi nhin duoc o giua ben phai, duoi chan xe buyt cach khoang? Xe buyt gần trục giua va che lon canh tren.
- Nhận xét nhãn: Bus [133,75,569,240], visibility 0.987; person [394,210,40,120], visibility 0.999. Box person om ủng ửng than nguoi va khong qua lon. Khong thay object visible bi thieu label tren overlay.
- Can cai thien kich ban: Them mot frame voi person dichuyen sang trai qua diem giua xe buyt va lane de cover duong bi che 100-200 px.

## 04. 1ec8b76a.png

![RGB 1ec8b76a](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![Nhan 1ec8b76a](../labels_carla/overlay/1ec8b76a.png)

- Hien trang: Canh ban dem tai duong rong, person o ben trai; mot xe con tai biên phai [774,227,129,39] duoc quan sat. Xe buyt chiem canh giua.
- Nhận xét nhãn: Bus va person co box sat; car ben phai box 129x39, visibility 1.0 va phu hop voi vat visible nho. Nhung box car chiem mot khoi rat thap; tren anh, day la hinh hop ly cho xe xa.
- Can cai thien kich ban: Them xe con o ba khoang cach khac va giu person crossing o khung giua de danh gia box nho/xa.

## 05. 2b359456.png

![RGB 2b359456](../data/class_pack/road/qc/rgb/2b359456.png)

![Nhan 2b359456](../labels_carla/overlay/2b359456.png)

- Hien trang: Xe buyt rat lon va gan camera, chiem tu 20 den 733 px. Person o giua, xap xi 409 px; mat duong uot; mot doi tuong car rat can duoi bang [444,295,77,5], chi visibility 0.012.
- Nhận xét nhãn: Bus va person hop ly. Box car 77x5 co dien tich 385 px va co the khong dat nguong 20x20 neu tien hanh filter; khong danh dau la nhan sai vi box khop phan nhin thay rat mong.
- Can cai thien kich ban: Tang muc visible cua xe phia truoc den 20-30% va bo mot frame qua nho neu muc dich tao train set clean.

## 06. 316d1bd3.png

![RGB 316d1bd3](../data/class_pack/road/qc/rgb/316d1bd3.png)

![Nhan 316d1bd3](../labels_carla/overlay/316d1bd3.png)

- Hien trang: Dem mua; xe buyt o giua-trai; nguoi di bo ben phai; khoang canh giua person va xe buyt khoang mot lane.
- Nhận xét nhãn: Bus [180,69,628,255] va person [560,208,44,138] co box chinh xac, visibility gan 1.0. Khong thay person thieu nhan hoac class nham.
- Can cai thien kich ban: Cho person quay nguoc ve camera va di 5-8 px/frame de tao goc nhin va hanh vi dao nguoc.

## 07. 3c3a5540.png

![RGB 3c3a5540](../data/class_pack/road/qc/rgb/3c3a5540.png)

![Nhan 3c3a5540](../labels_carla/overlay/3c3a5540.png)

- Hien trang: Xe buyt o giua, person ben phai la vat the trung tam. Co mot car sat goc duoi ben trai va mot car o trung tam da bi che manh.
- Nhận xét nhãn: Box car [428,283,82,18] chi co 18.3% visibility va [0,233,207,71] phu hop phan xe visible. Khong co box person lech.
- Can cai thien kich ban: Giup frame co it nhieu box sieu nho bang cach dinh huong xe con o trung tam va tang khoang cach 2-3 m.

## 08. 40394169.png

![RGB 40394169](../data/class_pack/road/qc/rgb/40394169.png)

![Nhan 40394169](../labels_carla/overlay/40394169.png)

- Hien trang: Dem chap toi, nguoi o ben trai than xe buyt; box person 49x138. Mot car chi nhin mot mep nho o duoi bus.
- Nhận xét nhãn: Person va bus dat visibility gan 1/0.986. Car box [240,286,38,9], visibility 0.031 la box mong va duoc che. Quan sat khong thay thieu nhan tren vat visible lon.
- Can cai thien kich ban: Tang car visibility hoac xoá frame neu muc dich giu min box; them mot xe con co dien hinh.

## 09. 4cdef839.png

![RGB 4cdef839](../data/class_pack/road/qc/rgb/4cdef839.png)

![Nhan 4cdef839](../labels_carla/overlay/4cdef839.png)

- Hien trang: Buýt lon o giua; person o ben phai giua khung; muot mat duong va mang anh mua.
- Nhận xét nhãn: Bus box [107,52,614,275], person [506,209,43,133], ca hai ro rang tren overlay. Visibility person 1.0 va box khong khong co phan du thua dang ke.
- Can cai thien kich ban: De day person che mot doan nho sau xe buyt roi cho la out of occlusion; can 6-10 frame lien tiep.

## 10. 506e3c94.png

![RGB 506e3c94](../data/class_pack/road/qc/rgb/506e3c94.png)

![Nhan 506e3c94](../labels_carla/overlay/506e3c94.png)

- Hien trang: Anh dem uoc luong; xe buyt dai va sat camera; nguoi dung o ben trai giua va duong ben duoi uot.
- Nhận xét nhãn: Bus 604x255 va person 45x129. Person box cover full visible height; visibility 1.0. Nhan khong thay sai lop.
- Can cai thien kich ban: Them mot xe con ngang lane person de tao dog-to-crossing va khong lam meo cam pixel.

## 11. 5b7d2bfe.png

![RGB 5b7d2bfe](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![Nhan 5b7d2bfe](../labels_carla/overlay/5b7d2bfe.png)

- Hien trang: Xe buyt gan trung tam, person ben phai theo huong ngang; anh co anh sang va mat duong co phan xa.
- Nhận xét nhãn: Bus [157,78,544,239], person [479,212,38,115], visibility 0.989 va 1.0. Box person sat vat va bus box gom rong canh thuc te.
- Can cai thien kich ban: Dich person sang ben trai qua khung xe buyt va tang toc do walking 0.5 m/s de tao vector di chuyen.

## 12. 6274601d.png

![RGB 6274601d](../data/class_pack/road/qc/rgb/6274601d.png)

![Nhan 6274601d](../labels_carla/overlay/6274601d.png)

- Hien trang: Canh dem, xe buyt chiem gan 680 px va nguoi o ben trai muon tien ra tu vien che. Nhieu doi tuong phia sau buyt box null khong visible.
- Nhận xét nhãn: Person box [242,204,52,146] va bus [46,32,680,302] visible/hop ly. Khong co bang chung nhan thieu cho vat visible.
- Can cai thien kich ban: Tao them 3-5 frame person lon mot nua va mot ben side walk, bo sung ca scene che-day.

## 13. 659549ba.png

![RGB 659549ba](../data/class_pack/road/qc/rgb/659549ba.png)

![Nhan 659549ba](../labels_carla/overlay/659549ba.png)

- Hien trang: Person o ben phai giua; co mot xe nho o duoi va mot xe 23x29 voi chi 26.5% visibility ben trai. Xe buyt trung tam va mat duong uot.
- Nhận xét nhãn: Person va bus hop ly; hai box car rat nho/che o duoi va visibility 0.028/0.265. Khong thay nhan sai lop. Box 23x29 nen duoc review truc quan de tranh keep too small.
- Can cai thien kich ban: Dat mot xe con xa nhung visible hon va remove cac box duoi 20 px neu filter clean.

## 14. 6b3f55f3.png

![RGB 6b3f55f3](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![Nhan 6b3f55f3](../labels_carla/overlay/6b3f55f3.png)

- Hien trang: Xe buyt lon o giua; person o ben trai giua; mot xe con o canh phai duoc quan sat va person khong bi che.
- Nhận xét nhãn: Bus/person/car box lan luot 615x263, 48x140, 181x59 va visibility cao. Box xe ben phai khop phan visible.
- Can cai thien kich ban: Tang number of vehicles in right lane va giu person crossing center to cover occlusion and traffic density.

## 15. 72f550e0.png

![RGB 72f550e0](../data/class_pack/road/qc/rgb/72f550e0.png)

![Nhan 72f550e0](../labels_carla/overlay/72f550e0.png)

- Hien trang: Person o ben phai rat ro, xe buyt chiem trung tam; mat duong uot, khong co xe con lon visible.
- Nhận xét nhãn: Person [650,211,38,122], visibility 0.999 va bus [175,86,564,230], visibility 0.981. Box person va bus gom vat and khong du thua dang ke.
- Can cai thien kich ban: Them mot xe con ve canh truyen va nguoi thu hai gan person goc ben phai de tang occupancy.

## 16. 8a6f0943.png

![RGB 8a6f0943](../data/class_pack/road/qc/rgb/8a6f0943.png)

![Nhan 8a6f0943](../labels_carla/overlay/8a6f0943.png)

- Hien trang: Co hai person visible, mot ben phai gan xe buyt va mot sat rìa phai khung. Xe buyt giua va mat duong uot.
- Nhận xét nhãn: Box person thu hai [759,187,53,187] lon hon nhan vat thong thuong vi gan camera. Box nay khop person visible va khong nham class.
- Can cai thien kich ban: Dat hai person mot cach tuong minh: mot nguoi dung, mot nguoi bang qua de cover hanh vi crossing va khoang cach.

## 17. 8ebd5b5d.png

![RGB 8ebd5b5d](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![Nhan 8ebd5b5d](../labels_carla/overlay/8ebd5b5d.png)

- Hien trang: Xe buyt dua rat gan camera va chiem khung lon; person o ben trai va dang bang qua mat truoc xe buyt.
- Nhận xét nhãn: Bus [139,39,656,298], person [278,206,53,148], visibility 0.984/1.0. Bus box bao gom body visible; khong thay box du.
- Can cai thien kich ban: Keo xe buyt cach camera 12-14 m thay vi 10-12 m de person va lane khong bi che qua 70%.

## 18. 96ed17c4.png

![RGB 96ed17c4](../data/class_pack/road/qc/rgb/96ed17c4.png)

![Nhan 96ed17c4](../labels_carla/overlay/96ed17c4.png)

- Hien trang: Xe buyt chiem 726 px, person giua ben phai. Buổi dem mua co phan sang xa va canh duong day du.
- Nhận xét nhãn: Box bus 726x292 va person 52x163, ca hai chinh xac. Person co height lon vi gan camera; khong thay occlusion khong duoc label.
- Can cai thien kich ban: Them mot cut scene ca person va xe con o khoang cach xa de box person khac kich thuoc.

## 19. 9aa52ae6.png

![RGB 9aa52ae6](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![Nhan 9aa52ae6](../labels_carla/overlay/9aa52ae6.png)

- Hien trang: Person o giua-trai canh tram xe buyt, duong uot va camera thap hon 1.6 m theo scenario.
- Nhận xét nhãn: Person box [501,210,27,126], visibility 1.0; box nho chieu rong nhung cao gan 126 px va sat vat. Bus [215,80,582,237] fit.
- Can cai thien kich ban: Goi mot frame person o goc trai va mot frame o goc phai va giu chieu cao pixel de test horizontal variation.

## 20. a126bc19.png

![RGB a126bc19](../data/class_pack/road/qc/rgb/a126bc19.png)

![Nhan a126bc19](../labels_carla/overlay/a126bc19.png)

- Hien trang: Xe buyt o giua, person o ben phai cach mot khoang ro rang. Duong dem co nguon sang va phan xa nho.
- Nhận xét nhãn: Bus [150,63,594,258] va person [583,209,41,128], visibility 0.986/1.0. Box khong co overlap loi va lop dung.
- Can cai thien kich ban: Tao mot frame person dang re vao lane thay vi walking ngang, giu bus bus fixed 10-12 m.

## 21. a3cc7d29.png

![RGB a3cc7d29](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![Nhan a3cc7d29](../labels_carla/overlay/a3cc7d29.png)

- Hien trang: Person ben trai duong; mot xe con co box lon o ben trái [49,234,129,77] va mot box car 6x2 duoi dem. Xe buyt chiem hau het giua.
- Nhận xét nhãn: Box person va bus dung; car low visibility 0.001 va car large 0.58 la xac minh truc quan. Box 6x2 nen bi kiem tra chieu size.
- Can cai thien kich ban: Xoa car qua nho khoi ground truth hoac tang size bang cach gan xe lai; add car side lane tai 20-30 m.

## 22. aa16401a.png

![RGB aa16401a](../data/class_pack/road/qc/rgb/aa16401a.png)

![Nhan aa16401a](../labels_carla/overlay/aa16401a.png)

- Hien trang: Xe buyt ben trong khung co visibility thap nhat trong lo (0.862) do mot phan co the bi che, person ben phai still visible.
- Nhận xét nhãn: Bus [230,74,552,249] va person [574,208,44,137] co box; bus visibility 0.862 phan anh che that. Khong thay box thieu vat visible lon.
- Can cai thien kich ban: Them mot xe con che mot canh cua bus va mot frame sau xe buyt loan co 2 person.

## 23. b5167bd2.png

![RGB b5167bd2](../data/class_pack/road/qc/rgb/b5167bd2.png)

![Nhan b5167bd2](../labels_carla/overlay/b5167bd2.png)

- Hien trang: Xe buyt full front va person giua ben phai; canh bang mot lane ben duoi, mau sac va phan xa.
- Nhận xét nhãn: Bus [159,51,683,282], person [485,206,49,153], visibility 0.984/1.0. Box phu hop ca hai, khong co class sai.
- Can cai thien kich ban: Dich person sang hai biên khung: mot lan ben trai va mot lan ben phai, giu thong tin che khuoc.

## 24. ba18d40f.png

![RGB ba18d40f](../data/class_pack/road/qc/rgb/ba18d40f.png)

![Nhan ba18d40f](../labels_carla/overlay/ba18d40f.png)

- Hien trang: Bus co visibility 0.66 thap nhat trong lo sau mot phan che khuc? Person o ben trai van ro. Mat duong uot va anh sang khoi quang.
- Nhận xét nhãn: Bus box [109,59,628,274] co the bao full geometric box ma visibility moi 66%; person [304,207,53,150] visibility 1.0. Khong co loi box person.
- Can cai thien kich ban: Neu muc tieu che tung phan, keep frame va add 2 frame truoc/sau bus parted; neu muc tieu clean, tang buoc cam va giam occluder.

## 25. cac46a37.png

![RGB cac46a37](../data/class_pack/road/qc/rgb/cac46a37.png)

![Nhan cac46a37](../labels_carla/overlay/cac46a37.png)

- Hien trang: Person ben phai va hai car visible o khung ben duoi: mot box 3x3, mot box 57x36 visibility 0.457. Xe buyt giua.
- Nhận xét nhãn: Person va bus box hop ly; box car 3x3 qua nho can xem la noise/filter. Car [664,235,57,36] phu hop vat lon hon va visibility. Khong thay thieu object visible.
- Can cai thien kich ban: Remove 3x3 car trong ground truth hoac gia tang size range bang camera closer; add vehicle o 30-40 m.

## 26. d5f2d73a.png

![RGB d5f2d73a](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![Nhan d5f2d73a](../labels_carla/overlay/d5f2d73a.png)

- Hien trang: Xe buyt o giua; person ben phai; mot car nho tai goc trai [113,230,9,4] nhung visibility 1 trong JSON. Mat duong uot.
- Nhận xét nhãn: Bus/person/chinh xac. Box car 9x4 co dien tich 36 px va nen filter theo threshold 20x20 do qua mong.
- Can cai thien kich ban: Bo qua car sieu nho hoac cho xe gan camera hon de dam bao box 20x20 va thuc te.

## 27. dc597ecd.png

![RGB dc597ecd](../data/class_pack/road/qc/rgb/dc597ecd.png)

![Nhan dc597ecd](../labels_carla/overlay/dc597ecd.png)

- Hien trang: Xe buyt dat ben phai-trung tam va person o giua ben trai. Bus co 79.7% visibility va day la mot frame che manh.
- Nhận xét nhãn: Bus [342,78,492,243], person [383,209,29,131], ca hai box visible va lop dung. Khong thay vat visible lon bi thieu.
- Can cai thien kich ban: Dien cac frame person lop ra day du sau buyt, kem frame 0.7 visibility va 0.3 visibility.

## 28. e04b23dc.png

![RGB e04b23dc](../data/class_pack/road/qc/rgb/e04b23dc.png)

![Nhan e04b23dc](../labels_carla/overlay/e04b23dc.png)

- Hien trang: Hai person visible: mot gan giua va mot rat sat rìa phai [904,207,40,92]. Xe buyt lon ben trai.
- Nhận xét nhãn: Hai person va bus co box dung, visibility 1/0.999/0.98. Khong thay person trong bus che bi thieu.
- Can cai thien kich ban: Dua mot person trong khoi che ra tung buoc va preserve frame hai person de train crowded scene.

## 29. e2d4c819.png

![RGB e2d4c819](../data/class_pack/road/qc/rgb/e2d4c819.png)

![Nhan e2d4c819](../labels_carla/overlay/e2d4c819.png)

- Hien trang: Person o giua ben trai xe buyt, duong uot va canh toi. Xe buyt truoc camera co width 598 px.
- Nhận xét nhãn: Bus [227,75,598,245], person [404,209,40,131], visibility 0.982/1.0. Box sat vat va khong trung.
- Can cai thien kich ban: Thay doi pitch -3 degree va pitch -7 degree trong mot cap frame de tang bien the occlusion/ground plane.

## 30. f49a4e3a.png

![RGB f49a4e3a](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![Nhan f49a4e3a](../labels_carla/overlay/f49a4e3a.png)

- Hien trang: Person ben phai bus va mot xe con partly visible o giua duoi khung. Mat duong uot; xe buyt chiem trung tam ben trai.
- Nhận xét nhãn: Person [599,211,38,117], bus [275,89,539,226], car [295,278,81,11] visibility 0.094. Box car rat mong nhung phan visible can duoc check; khong xac minh duoc loi.
- Can cai thien kich ban: Tang khoang cach xe con va camera 3-5 m hoac loc box visibility <0.1; giu person tranq.

## Tong ket ca lo

### Ba van de lap lai nhieu nhat

1. **Xe buyt che du lon canh nhin va tao many occluded person/vehicle:** hầu het 30 frame bus are the main occluder. Gia tri visibility bus giam tu 0.66 den 0.986 va nhieu person/ car sau bus chi co box null.
2. **Box qua nho va rat mong:** cac car visible co kich thuoc 3x3, 9x4, 77x5, 81x11 va visibility 0.001-0.094. Co the gay nhieu false positive/false negative neu min size khong duoc apply du.
3. **Person crossing co vi tri va bien the han che:** hau het person chinh xuat hien mot ben bus va crossing theo mot loat frame keo dai; chua thay da goc, trang thai ngoai cua va nhieu group.

### Van de nghiem trong

- Cac frame bus bi che manh (ba18d40f 0.66, aa16401a 0.862, dc597ecd 0.797) can xac dinh rut ra hay giu de train occlusion.
- Box rat nho 2-11 px chieu cao co the khong dat threshold minimum va khong nen dua vao training clean.
- Nhieu object co visibility=0 va bbox=null: khong duoc giet ground truth nhung can tach roi occluded hoan toan khoi visible.

### Truong hop de nham lẫn annotation

- Car o duoi bus va chi con mot vien manh rat mong.
- Person bi che mot phan boi bus, nen visibility/occlusion can khop segmentation thay vi chi box.
- Person o rìa right frame trong e04b23dc co the bi nho va gan khung.

### Tinh huong chua duoc bao phủ

- Person khong co reaction dung khi thay xe buyt.
- Children va people with umbrella.
- Rain with headlight/rain streak changes varied.
- More than two pedestrians and dense crosswalk.
- Occlusion by parked vehicles and bus position from more angles.

### De xuat kich ban cho lan chay sau

1. Xoay camera pitch -5 -> -8 va thay pitch 90 FOV de cover ground/sidewalk.
2. Add bus distance 8,12,16 m va bus yaw -10/0/10 degree.
3. Add person velocities 0.3,0.8,1.2 m/s va child scale 0.75-0.9.
4. Add rain 20/42/70 va fog 12/35/60, giu ten S-01 va random seed.
5. Tang car density 5/10/20 visible in lane de improve context but not occlude crossing.

### Gia tri huan luyen

- Day du cac frame bus che va person emergence phu hop rare dangerous case.
- Bien the low visibility va small object giup model hoc hanh vi but can quet threshold de tranh noise.
- Cap frame crossing va side lane giup mo hinh nhan person, car, bus.
