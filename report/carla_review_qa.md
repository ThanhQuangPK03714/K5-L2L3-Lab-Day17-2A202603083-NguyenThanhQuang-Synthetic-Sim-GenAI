# Kiểm định độc lập báo cáo CARLA

Sinh viên: **Nguyễn Thanh Quang · 2A202603083**

## Phạm vi và phương pháp

Đối chiếu 30 ảnh trong `labels_carla/objects.json` với RGB, overlay, instance mask và semantic mask chính thức. Tính lại pixel nhìn thấy, bounding box XYWH và lớp semantic từ mảng mask; không dùng `data/class_pack/road/qc/v1.json` và không ghi vào ảnh hoặc nhãn gốc.

## Kết quả

- 30/30 RGB, overlay, instance mask và semantic mask tồn tại, kích thước khớp 960×540.
- Báo cáo có đúng 30 mục; mỗi mục có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**.
- 533 instance records trong JSON; 76 instance có pixel/box nhìn thấy.
- 76 box nhìn thấy: 30 `bus`, 32 `person`, 14 `car`.
- Tính lại trên 30 ảnh cho thấy **0 sai khác** ở instance pixel, box XYWH và semantic class.
- Có 8 box nhìn thấy có một cạnh dưới 20 px; nhỏ nhất là car id=2 tại `cac46a37.png`, 3×3 px, visibility 0,002. Các box này thuộc ground truth nguồn và không bị xóa.
- Visibility bus nhỏ nhất 0,660 (`ba18d40f.png`). Visibility là tỷ lệ pixel được nhìn thấy theo metadata, không đo độ sáng hay khả năng nhận diện.
- Ground truth CARLA không có depth/LiDAR; ảnh đơn không chứng minh chính xác lượng mưa, tốc độ hay khoảng cách vật thể. Các giới hạn này đã nêu trong review.

## Kết luận

Đối chiếu mask và box đạt kiểm tra cấu trúc, không phát hiện sai khác pixel. Báo cáo giữ nguyên dữ liệu gốc và phân biệt số đo metadata với quan sát ảnh. Điểm rubric cuối cùng do giảng viên quyết định.
