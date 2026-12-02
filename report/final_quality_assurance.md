# Kiểm định chất lượng cuối cùng — Day 17

Sinh viên: **Nguyễn Thanh Quang · 2A202603083**
Ngày: **02/12/2026**

## Trạng thái

**PASS theo các yêu cầu bắt buộc và cấu trúc nộp.** CARLA gốc được giữ nguyên. Bộ AI hiện có 21 ảnh accepted (G1: 5; G2–G5: 4 mỗi nhóm), manifest và XML CVAT hợp lệ. Validator không bắt buộc số box cố định; số box dưới đây là kết quả dữ liệu hiện thời. Model ID/revision không được công cụ image_gen cung cấp và được ghi rõ trong manifest/report; đây là giới hạn provenance được in thành `INFO`, không làm trạng thái bài thành `PARTIAL`.

## CARLA

- 30/30 ảnh review có ba nội dung bắt buộc.
- Kiểm tra độc lập lại 30 RGB, overlay, semantic mask, instance mask và `objects.json`.
- 76 box nhìn thấy: 30 bus, 32 person, 14 car.
- Tính lại instance pixel, bbox XYWH và semantic class: 0 sai khác.
- Có 8 box có cạnh dưới 20 px; giữ nguyên nhãn gốc và đề xuất lọc ở bản dẫn xuất nếu cần.
- Không sửa dữ liệu CARLA hoặc ground truth.

## Ảnh AI và nhãn

- 21 PNG accepted, G1 có 5 ảnh và G2–G5 mỗi nhóm 4 ảnh; kích thước 1672×941 px, SHA256 khớp manifest.
- `g1_01.png` cho thấy trẻ đứng cạnh xe buýt nên không được xem là ví dụ trực tiếp về việc trẻ xuất hiện từ phía sau. Đã bổ sung `g1_05.png` với trẻ đang bước ra từ sau xe.
- `g4_01.png` ban đầu không khớp G4; đã thay bằng cảnh đường có sương mù.
- XML CVAT 1.1 có 21 ảnh và 98 box: 58 `person`, 26 `car`, 14 `bus`. Các số này được đếm từ XML, không phải ngưỡng cố định.
- Đã rà trực quan toàn bộ 21 ảnh và overlay. Với `g5_01.png`–`g5_04.png`, đã bổ sung người lái xe máy/người đi bộ nhìn thấy bị bỏ sót, chỉnh box theo phần người nhìn thấy và cập nhật `occluded` cho phần thực sự bị che. Không gán nhãn xe máy.
- Công cụ sinh: OpenAI built-in image_gen. Model ID/revision, seed, steps, guidance scale và scheduler không được công cụ tiết lộ; không suy đoán các giá trị đó.

## Kiểm tra đã chạy

| Lệnh | Kết quả |
|---|---|
| `python scripts/validate_ai_images.py` | PASS: 21 ảnh, manifest/hash và XML hợp lệ |
| `python -m unittest discover -s tests -v` | PASS: 22 test |
| `python scripts/day17_final_qa.py` | PASS; provenance model/revision được báo riêng là INFO |
| `git diff --check` | PASS; chỉ có cảnh báo chuẩn hóa CRLF của Git trên Windows |

Kiểm tra cuối xác nhận CARLA mask/box có 0 sai khác và không ghi vào `data/class_pack/` hoặc `labels_carla/`. Validator cấu trúc không thể tự chứng minh độ khít pixel; các box đã được xem trực quan trong phiên này.

## Việc cần người nộp thực hiện

- Rà diff, commit và push lên fork public.
- Mở repo trên GitHub xác nhận file, rồi nộp đường dẫn trên LMS.

Không có API key, token, checkpoint model hay ảnh bị loại trong thư mục nộp.
