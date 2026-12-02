# Kiểm định annotation ảnh AI

## Phạm vi

- Ảnh: 21; G1 có 5 ảnh, G2–G5 mỗi nhóm 4 ảnh.
- Định dạng: CVAT for images 1.1, task `Day17-ai-images`.
- Tổng 98 box — `person` 58, `car` 26, `bus` 14. Đây là số đếm theo XML, không phải ngưỡng cố định.
- Box có `occluded=1`: 6. Xe bị cắt khung được đánh dấu `truncated=true` riêng.
- Taxonomy chỉ gồm `person`, `car`, `bus`; xe máy và xe đạp không có box.

## Kiểm tra đã chạy

- Đọc lại XML bằng `simkit.cvat.parse_xml`; xác nhận đầy đủ 21 tên ảnh, width/height, label và tọa độ hữu hạn.
- Validator xác nhận box không rỗng, không vượt biên, không trùng annotation, đúng taxonomy và lớn tối thiểu 20×20 px.
- Tên file, kích thước ảnh và manifest đối chiếu chính xác; SHA256 khớp toàn bộ 21 file.
- Đã xem contact sheet và overlay đủ 21 ảnh tại `out/ai_review/`. Overlay là hỗ trợ quan sát, không nằm trong thư mục nộp.

## Lưu ý cần rà soát

- Đã rà thủ công `g5_01.png`–`g5_04.png`; bổ sung box người lái xe máy/người đi bộ nhìn thấy, đồng thời điều chỉnh box theo phần người nhìn thấy và cờ che khuất.
- `g1_04.png` có trẻ bị xe buýt che một phần; box chỉ bao phần người nhìn thấy và đặt `occluded=1`.
- G4 có đối tượng xa trong sương; chỉ gán khi đường biên đủ rõ và kích thước đạt ngưỡng.
- Các tọa độ được vẽ thủ công theo ảnh gốc; validator kiểm tra cấu trúc/toạ độ nhưng không chứng minh độ khít pixel. Đã hoàn tất rà soát trực quan trong phiên này.

## Kết luận

XML parse thành công và đạt kiểm tra cấu trúc. Kiểm tra trực quan của phiên này đã hoàn tất trên 21 ảnh và overlay. Validator xác nhận cấu trúc/tọa độ; nó không tự chứng minh độ khít pixel.
