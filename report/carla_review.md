# Đánh giá lô ảnh CARLA

Sinh viên: **Nguyễn Thanh Quang – 2A202603083**

## Phương pháp và giới hạn

Đã xem 30 cặp RGB/overlay, đối chiếu `labels_carla/objects.json`, kiểm tra pixel của cả 30 instance mask và semantic mask. Box dùng `[x, y, rộng, cao]`, bao phần nhìn thấy. Visibility được đọc từ JSON; kiểm chứng tử số bằng mask. Không có ảnh đối tượng không che để tính lại mẫu số độc lập, vì vậy không tuyên bố đã tái tạo tỷ số visibility. Không dùng nhãn cũ `v1.json`.

S-01 yêu cầu chập tối, mưa 42, buýt gần ngang đường và người đi trước xe. Ảnh thể hiện trời tối, đường phản sáng và buýt/người, nhưng không chứng minh được mức mưa, khoảng cách mét, tốc độ hay chiều cao camera. Quan sát ảnh đơn không xác nhận chuyển động. Bánh buýt có cảm giác nổi ở nhiều frame; cần kiểm tra transform và tiếp xúc mặt đường trong lần mô phỏng sau.

## 01. 0043cbf5.png

![RGB 0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![Overlay 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- **Hiện trạng:** Tòa nhà bo góc bên trái; người ở trước nửa phải thân buýt, phía trên vạch làn trắng. Buýt gần ngang đường, bánh và bóng tiếp xúc chưa thuyết phục. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [224, 73, 579, 242], visibility 0.986; person id=3: box [528, 208, 42, 128], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Lấy chuỗi người đi từ sau mép phải buýt ra đường với bước vị trí 0,25 m, thay vì chỉ người đã lộ toàn thân. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 02. 097fbf54.png

![RGB 097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![Overlay 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- **Hiện trạng:** Cây bên trái che một phần thân buýt; tường đá bên phải sát đầu xe. Người đứng trước bánh phía phải, nền đường phản sáng mạnh. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [96, 52, 659, 271], visibility 0.938; person id=3: box [620, 207, 48, 145], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch buýt khỏi vỉa hè 0,5–1 m và giữ khoảng cách cây để phân biệt che bởi cây với che bởi xe. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 03. 1351ff43.png

![RGB 1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![Overlay 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- **Hiện trạng:** Đường rộng với nhiều cột đèn; người trước phần giữa thân buýt, bên trái tâm ảnh. Vệt phản sáng kéo dài trên mặt đường. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [133, 75, 569, 240], visibility 0.987; person id=3: box [394, 210, 40, 120], visibility 0.999. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Thay vị trí người theo ba điểm ngang thân xe, cách nhau 1 m; bổ sung bước vừa ló khỏi đầu xe. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 04. 1ec8b76a.png

![RGB 1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![Overlay 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- **Hiện trạng:** Cây lớn ở tiền cảnh trái, người cạnh bánh sau buýt; xe đỏ hiện rõ bên phải sát tường. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [175, 86, 533, 230], visibility 0.926; person id=3: box [264, 200, 44, 123], visibility 1.000; car id=16: box [774, 227, 129, 39], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch người ngang 0,3 m mỗi frame quanh thân cây để có cặp trước/sau che khuất. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 05. 2b359456.png

![RGB 2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![Overlay 2b359456.png](../labels_carla/overlay/2b359456.png)

- **Hiện trạng:** Buýt rất lớn gần mép trái; người đứng trước giữa thân xe; chậu cây ở vỉa hè phải. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [20, 25, 713, 316], visibility 0.987; person id=3: box [409, 205, 46, 156], visibility 0.999; car id=4: box [444, 295, 77, 5], visibility 0.012. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Lùi buýt 2 m và dịch xe bị che sang bên 1 m để tăng phần xe con nhìn thấy. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 06. 316d1bd3.png

![RGB 316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![Overlay 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- **Hiện trạng:** Đường cong nhẹ, nhà trắng và lan can bên phải; người trước nửa phải buýt. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [180, 69, 628, 255], visibility 0.985; person id=3: box [560, 208, 44, 138], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Lấy thêm yaw buýt 70°, 80°, 90° so với hướng camera để giảm lặp dáng ngang. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 07. 3c3a5540.png

![RGB 3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![Overlay 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- **Hiện trạng:** Xe con bị cắt tại mép trái, một dải xe con nằm dưới buýt; người trước giữa xe. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [265, 88, 554, 228], visibility 0.986; person id=3: box [500, 211, 38, 119], visibility 1.000; car id=7: box [428, 283, 82, 18], visibility 0.183; car id=12: box [0, 233, 207, 71], visibility 0.935. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch camera sang trái/phải 0,5 m để tạo mức cắt biên khác nhau cho xe con. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 08. 40394169.png

![RGB 40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![Overlay 40394169.png](../labels_carla/overlay/40394169.png)

- **Hiện trạng:** Trong hầm có cột lớn bên trái, tường gạch sáng bên phải; người trước bánh trái buýt. Không thể thấy trực tiếp mưa dưới mái. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [190, 68, 606, 260], visibility 0.986; car id=2: box [240, 286, 38, 9], visibility 0.031; person id=3: box [272, 208, 49, 138], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Bổ sung cặp ảnh ngoài cửa hầm 5 m và trong hầm 5 m để đánh giá chuyển sáng. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 09. 4cdef839.png

![RGB 4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![Overlay 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- **Hiện trạng:** Nhà trắng có ô cửa bên phải và trụ gạch sát lề; người ở trước nửa phải xe. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [107, 52, 614, 275], visibility 0.988; person id=3: box [506, 209, 43, 133], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch tuyến người 1 m về phía đầu buýt để quan sát ranh giới che thay vì chỉ nền thân xe. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 10. 506e3c94.png

![RGB 506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![Overlay 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- **Hiện trạng:** Đường cong, đảo cỏ bên phải, người trước bánh sau buýt. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [122, 67, 604, 255], visibility 0.980; person id=3: box [318, 210, 45, 129], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Giữ bán kính đường cong, lấy yaw camera −10°, 0°, 10° để đa dạng phối cảnh crossing. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 11. 5b7d2bfe.png

![RGB 5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![Overlay 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- **Hiện trạng:** Tường gạch, cây và cột đèn bên phải; người trước nửa phải thân xe. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [157, 78, 544, 239], visibility 0.989; person id=3: box [479, 212, 38, 115], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Thử tốc độ đi bộ 0,8/1,2/1,6 m/s và giữ nhịp lấy mẫu 0,2 s để có nhiều tư thế. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 12. 6274601d.png

![RGB 6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![Overlay 6274601d.png](../labels_carla/overlay/6274601d.png)

- **Hiện trạng:** Buýt gần mép trái, nhà nhiều tầng bên phải; người đứng trước bánh sau. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [46, 32, 680, 302], visibility 0.978; person id=3: box [242, 204, 52, 146], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch người từ sau đuôi ra trước xe theo bước 0,2 m và giữ các frame che 25/50/75%. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 13. 659549ba.png

![RGB 659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![Overlay 659549ba.png](../labels_carla/overlay/659549ba.png)

- **Hiện trạng:** Tường đá bên phải có vùng đèn sáng; hai phần xe con rất nhỏ phía trái/dưới buýt. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [242, 94, 533, 216], visibility 0.989; car id=2: box [256, 284, 80, 6], visibility 0.028; person id=3: box [513, 221, 36, 113], visibility 1.000; car id=17: box [222, 235, 23, 29], visibility 0.265. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Đưa xe con lệch trái thêm 1 m để tăng kích thước phần nhìn thấy, giữ một ca che nặng riêng. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 14. 6b3f55f3.png

![RGB 6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![Overlay 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- **Hiện trạng:** Xe đỏ bên phải bị cắt bởi biên ảnh; người trước nửa trái thân buýt. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [130, 66, 615, 263], visibility 0.987; person id=3: box [354, 208, 48, 140], visibility 1.000; car id=14: box [779, 227, 181, 59], visibility 0.968. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch xe đỏ vào khung 1,5 m, tạo cặp đầy đủ/cắt biên để tách truncation khỏi occlusion. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 15. 72f550e0.png

![RGB 72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![Overlay 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- **Hiện trạng:** Người sát đầu buýt bên phải, tường đá dài ở hậu cảnh; gần như không có xe con rõ. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [175, 86, 564, 230], visibility 0.981; person id=3: box [650, 211, 38, 122], visibility 0.999. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Lấy bước người 0,15 m quanh đầu xe để tạo ca vừa ló ra và ca nhìn thấy hoàn toàn. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 16. 8a6f0943.png

![RGB 8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![Overlay 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- **Hiện trạng:** Hai người ở phía phải: người chính sát bánh xe và người áo xanh gần ghế/vỉa hè. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [142, 61, 629, 271], visibility 0.978; person id=3: box [604, 207, 48, 145], visibility 0.999; person id=7: box [759, 187, 53, 187], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Cho người thứ hai đứng yên và người chính đi ngang, khoảng cách 1/2/3 m để tránh lẫn instance. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 17. 8ebd5b5d.png

![RGB 8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![Overlay 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- **Hiện trạng:** Nhà thấp mái ngói, buýt lớn ở giữa; người trước bánh sau bên trái. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [139, 39, 656, 298], visibility 0.984; person id=3: box [278, 206, 53, 148], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Lùi camera 2 m để giảm kích thước buýt và tăng vùng quan sát đường phía trước. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 18. 96ed17c4.png

![RGB 96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![Overlay 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- **Hiện trạng:** Buýt chiếm gần hết bề ngang, người trước nửa phải; hàng rào cây bên phải và mũi tên trên đường. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [102, 46, 726, 292], visibility 0.986; person id=3: box [530, 205, 52, 163], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Lấy khoảng cách buýt 10/12/16 m để đa dạng kích thước người và xe. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 19. 9aa52ae6.png

![RGB 9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![Overlay 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- **Hiện trạng:** Giao lộ có đèn tín hiệu đỏ; người gần giữa ảnh trước thân buýt. Không suy ra chiều cao camera từ ảnh đơn. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [215, 80, 582, 237], visibility 0.988; person id=3: box [501, 210, 27, 126], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Thêm trạng thái tín hiệu đỏ/xanh có kiểm soát, giữ đường đi người để kiểm tra ngữ cảnh giao lộ. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 20. a126bc19.png

![RGB a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![Overlay a126bc19.png](../labels_carla/overlay/a126bc19.png)

- **Hiện trạng:** Dưới cầu với dầm trần, trụ bê tông và chân gạch bên phải; người trước đầu buýt. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [150, 63, 594, 258], visibility 0.986; person id=3: box [583, 209, 41, 128], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Chuyển buýt ra khỏi vùng dầm che sáng 3 m để tạo cặp sáng/tối cùng bố cục. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 21. a3cc7d29.png

![RGB a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![Overlay a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- **Hiện trạng:** Xe đen ở trái bị buýt che một phần; người trước bánh sau; nền là tường và cầu. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [161, 60, 687, 271], visibility 0.985; car id=2: box [307, 294, 6, 2], visibility 0.001; person id=3: box [255, 206, 54, 154], visibility 1.000; car id=4: box [49, 234, 129, 77], visibility 0.580. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch xe đen sang trái 0,5/1 m để phân tầng visibility và tránh chỉ giữ xe lộ rất ít. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 22. aa16401a.png

![RGB aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![Overlay aa16401a.png](../labels_carla/overlay/aa16401a.png)

- **Hiện trạng:** Cột hầm che phần đuôi buýt bên trái; người trước nửa phải xe. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [230, 74, 552, 249], visibility 0.862; person id=3: box [574, 208, 44, 137], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch camera ngang 0,25/0,5 m qua cột để đo thay đổi visibility bus; không gán mức thấp nhất cho ảnh này. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 23. b5167bd2.png

![RGB b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![Overlay b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- **Hiện trạng:** Cầu/dầm phía trên, hàng cây bên trái và nhà nhiều tầng bên phải; người trước giữa thân xe. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [159, 51, 683, 282], visibility 0.984; person id=3: box [485, 206, 49, 153], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Thay khoảng cách người đến camera 6/8/10 m để đa dạng box mà vẫn giữ cùng nền cầu. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 24. ba18d40f.png

![RGB ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![Overlay ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- **Hiện trạng:** Cột lớn che giữa thân buýt; người rất tối trước chân cột, xe vẫn lộ ở hai bên. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [109, 59, 628, 274], visibility 0.660; person id=3: box [304, 207, 53, 150], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch người khỏi bóng cột 0,3 m mỗi frame; giữ nguyên một ca tối và thêm ca có đèn rọi để phân tích độ khó. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 25. cac46a37.png

![RGB cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![Overlay cac46a37.png](../labels_carla/overlay/cac46a37.png)

- **Hiện trạng:** Giao lộ có vạch qua đường, người trước đầu buýt; xe con bên phải bị che phần lớn. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [145, 69, 547, 248], visibility 0.987; car id=2: box [294, 283, 3, 3], visibility 0.002; person id=3: box [538, 211, 33, 117], visibility 1.000; car id=6: box [664, 235, 57, 36], visibility 0.457. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Cho xe con lệch phải thêm 1 m; lấy người trên/trước/sau vạch zebra để tránh học nền cố định. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 26. d5f2d73a.png

![RGB d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![Overlay d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- **Hiện trạng:** Dưới hệ dầm cầu sáng, người trước giữa thân xe; dấu mũi tên trên mặt đường. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [211, 52, 654, 279], visibility 0.987; person id=3: box [482, 209, 48, 146], visibility 1.000; car id=4: box [113, 230, 9, 4], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Đưa xe xa bên trái gần hơn theo khoảng cách 40/25/15 m để có box xe đủ kích thước. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 27. dc597ecd.png

![RGB dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![Overlay dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- **Hiện trạng:** Tường tối tiền cảnh trái che đuôi buýt; người rất tối trước bánh sau, tường đá sáng hơn bên phải. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [342, 78, 492, 243], visibility 0.797; person id=3: box [383, 209, 29, 131], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Lấy camera ngang tường ±0,5 m và tăng nguồn sáng phụ từng mức để phân biệt che khuất với thiếu sáng. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 28. e04b23dc.png

![RGB e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![Overlay e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- **Hiện trạng:** Hai người: người chính trước đầu xe, người thứ hai ở vỉa hè xa bên phải gần nhà nhiều tầng. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [97, 61, 670, 274], visibility 0.980; person id=3: box [665, 206, 53, 152], visibility 1.000; person id=29: box [904, 207, 40, 92], visibility 0.999. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Cho người thứ hai đi vào làn với khoảng cách thời gian 0,5/1 s so với người chính để bổ sung đa đối tượng. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 29. e2d4c819.png

![RGB e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![Overlay e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- **Hiện trạng:** Người trước bánh sau, cột đèn trắng bên phải đầu xe; nền cây và giao lộ. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [227, 75, 598, 245], visibility 0.982; person id=3: box [404, 209, 40, 131], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Các box nhìn thấy đều có hai cạnh ≥20 px. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Thử pitch −3°/−5°/−7° có ghi metadata để đo độ nhạy phối cảnh và vị trí chân người. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## 30. f49a4e3a.png

![RGB f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![Overlay f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- **Hiện trạng:** Tường đá với đốm đèn sáng bên phải, người trước nửa phải buýt; phần xe con mỏng ở dưới đuôi xe. Ánh sáng tối, mặt đường có phản sáng; phù hợp phần bố cục buýt/người của S-01, chưa chứng minh được cường độ mưa yêu cầu.
- **Nhận xét nhãn:** bus id=1: box [275, 89, 539, 226], visibility 0.985; car id=2: box [295, 278, 81, 11], visibility 0.094; person id=3: box [599, 211, 38, 117], visibility 1.000. Box và số pixel nhìn thấy khớp chính xác instance mask; semantic class khớp trên các pixel instance. Overlay bám phần thân/người quan sát được; không có bằng chứng chắc chắn về vật lớn bị thiếu nhãn. Có 1 box với một cạnh <20 px; chỉ lọc ở bản dẫn xuất phục vụ huấn luyện, không sửa nhãn gốc. Các instance box null không có pixel mask; không đồng nhất chúng với “chắc chắn bị che” vì có thể ngoài khung. Visibility gần 1 không có nghĩa là vật đủ sáng hoặc dễ nhận diện.
- **Cần cải thiện kịch bản:** Dịch xe con ra khỏi đuôi buýt 0,5 m mỗi bước, giữ ca nhỏ để kiểm thử nhưng tách khỏi tập sạch. Lợi ích: tăng biến thiên có kiểm soát cho mô hình nhận diện và cho phép so sánh cặp ảnh thay vì chỉ lặp bố cục.

## Tổng kết cả lô

### Ba vấn đề lặp lại

1. Buýt cùng kiểu dáng, gần ngang đường và người chính có hình dáng tương tự làm phân bố ít đa dạng. Cần đổi blueprint, quần áo, tư thế và góc xe; giữ seed và metadata cho từng tổ hợp.
2. Mặt đường phản sáng nhưng mưa khó nhận rõ; nhiều ảnh dưới hầm/cầu. Tách kịch bản ngoài trời và có mái, quét precipitation 20/42/70 cùng wetness 30/60/90; không coi mặt đường ướt là bằng chứng mưa lớn.
3. Người chính hầu như không bị che theo nhãn (visibility 0,999–1,000), dù một số ảnh người rất tối. Lô chưa bao phủ tốt tiến trình người ló ra sau buýt; cần lấy chuỗi mức nhìn thấy khoảng 0,1/0,3/0,5/0,8/1,0.

### Số liệu và lỗi quan trọng

- Có 76 box nhìn thấy: 30 bus, 32 person, 14 car. Tất cả khớp hình chữ nhật bao instance mask và số pixel; không sửa dataset gốc.
- Visibility bus nhỏ nhất: **ba18d40f.png = 0,660**; tiếp theo **dc597ecd.png = 0,797**, **aa16401a.png = 0,862**. Cột/tường che xe được thấy trong RGB. Không coi box bao hai phần xe cách nhau bởi cột là box sai.
- Nhỏ nhất trong các instance có box: **car id=2 tại a3cc7d29.png = 0,001**, box 6×2. Các instance không có pixel có visibility 0; phải phân biệt tập có box với toàn bộ instance.
- d5f2d73a.png có car 9×4 với visibility 1: tỷ lệ không phản ánh kích thước tuyệt đối. ba18d40f.png có người visibility 1 nhưng rất tối: tỷ lệ không phản ánh khả năng nhận diện.
- Các nhận xét cũ “aa16401a thấp nhất”, “camera thấp hơn 1,6 m”, “bus bus fixed”, “dog-to-crossing” và lời khuyên xóa ground truth đã được bỏ/sửa.

### Bao phủ còn thiếu và lần chạy sau

Bổ sung trẻ em ló sau xe, nhiều người che nhau, xe cắt biên, sương, ngược sáng, ngõ Việt Nam và giao thông đông. Các mục ngoài S-01 phải ghi thành biến thể riêng, không khẳng định chúng đã có trong lô.

Ma trận đề xuất: khoảng cách buýt 10/12/16 m; yaw 70/80/90°; tốc độ người 0,8/1,2/1,6 m/s; mặt trời −8/−15°; fog 12/35/60. Lấy một biến mỗi lượt trước khi kết hợp để xác định nguyên nhân thay đổi chất lượng. Dùng seed tách biệt theo lượt và chia train/validation theo chuỗi/địa điểm để tránh rò rỉ frame gần nhau.

Giữ nguyên dữ liệu gốc và xuất bản dẫn xuất có log lọc box nhỏ. Giữ tập thử khó riêng cho visibility thấp; không loại hết occlusion vì đây là mục tiêu của bài. Kiểm tra độ cao bánh và raycast mặt đường trước khi chạy lại để giảm dấu hiệu buýt nổi.
