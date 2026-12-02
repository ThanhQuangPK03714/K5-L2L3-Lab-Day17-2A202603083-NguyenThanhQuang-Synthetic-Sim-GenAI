# Checklist

**Mở 08:00 ngày 01/12/2026 · Đóng 12:00 ngày 02/12/2026.**

## Chuẩn bị
- [ ] Fork repo public và xác nhận repo trên GitHub
- [ ] Cài requirements trong môi trường Python 3.12 theo GUIDE (phiên này kiểm tra bằng Python 3.11.9)
- [x] Đọc `SCENARIO.md`, `GUIDE.md` và quy tắc nhãn CARLA

## Phần 1 · CARLA (50 điểm)
- [x] Đủ 30 ảnh, mỗi ảnh có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**
- [x] Nhận xét từng ảnh có đối chiếu S-01 và khuyến nghị cụ thể
- [x] Tổng kết cả lô: vấn đề lặp lại, tình huống còn thiếu và tham số lần chạy sau
- [x] Đối chiếu lại box, instance mask và semantic mask; giữ nguyên dữ liệu gốc

## Phần 2 · Ảnh AI (50 điểm)
- [x] Có 21 ảnh AI trong `ai_images/`: G1 có 5 ảnh; G2–G5 có 4 ảnh mỗi nhóm
- [x] Gán box `person`, `car`, `bus`; có `ai_images/boxes.xml`
- [x] Manifest ghi prompt, trạng thái, kích thước, SHA256 và nêu trường công cụ không cung cấp
- [x] `report/ai_images.md` có số liệu thực tế, nhận xét và so sánh CARLA
- [x] Rà soát trực quan và sửa box người/occlusion trong bốn ảnh G5 đông đúc
- [x] Ghi rõ image_gen không cung cấp model ID/revision; không suy đoán giá trị

## Nộp
- [ ] Kiểm tra diff, commit và push lên fork public
- [ ] Mở repo trên GitHub xác nhận đủ file, không có bí mật hoặc file ngoài yêu cầu
- [ ] Dán link repo lên LMS trước hạn

Push, xác nhận repo trên GitHub và nộp LMS vẫn cần người nộp thực hiện.
