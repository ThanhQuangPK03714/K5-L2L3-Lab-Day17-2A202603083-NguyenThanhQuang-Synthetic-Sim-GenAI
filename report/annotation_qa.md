# Kiểm định annotation ảnh AI

## Phạm vi

- Ảnh: 20, 4 ảnh mỗi nhóm G1–G5.
- Định dạng: CVAT for images 1.1, task `Day17-ai-images`.
- Tổng 90 box — `person` 51, `car` 26, `bus` 13.
- Box có `occluded=1`: 1. Xe bị cắt khung được đánh dấu `truncated=true` riêng.
- Taxonomy chỉ gồm `person`, `car`, `bus`; xe máy và xe đạp không có box.

## Kiểm tra đã chạy

- Đọc lại XML bằng `simkit.cvat.parse_xml`; xác nhận đầy đủ 20 tên ảnh, width/height, label và tọa độ hữu hạn.
- Validator xác nhận box không rỗng, không vượt biên, không trùng annotation, đúng taxonomy và lớn tối thiểu 20×20 px.
- Tên file, kích thước ảnh và manifest đối chiếu chính xác; SHA256 khớp toàn bộ 20 file.
- Đã xem contact sheet và overlay đủ 20 ảnh tại `out/ai_review/`. Overlay là hỗ trợ quan sát, không nằm trong thư mục nộp.

## Lưu ý cần rà soát

- Cảnh G5 nhiều lớp giao thông có người lái xe máy, người đi bộ và che khuất. Người lái được gán box riêng cho phần người nhìn thấy; không gộp cả xe vào box. Nên kiểm tra thủ công thêm `g5_01.png`–`g5_04.png` trước khi dùng nhãn cho huấn luyện.
- `g1_04.png` có trẻ bị xe buýt che một phần; box chỉ bao phần người nhìn thấy và đặt `occluded=1`.
- G4 có đối tượng xa trong sương; chỉ gán khi đường biên đủ rõ và kích thước đạt ngưỡng.
- Các tọa độ được vẽ thủ công theo ảnh gốc; validator kiểm tra cấu trúc/toạ độ nhưng không chứng minh độ khít pixel. Đây là nhãn bài tập cần người nộp rà soát trực quan cuối cùng.

## Kết luận

XML parse thành công và đạt kiểm tra cấu trúc. Kiểm tra trực quan của phiên này đã hoàn tất trên 20 ảnh và overlay; các ca đông đúc được liệt kê để người nộp xác nhận cuối trước khi nộp hoặc dùng như ground truth huấn luyện.
