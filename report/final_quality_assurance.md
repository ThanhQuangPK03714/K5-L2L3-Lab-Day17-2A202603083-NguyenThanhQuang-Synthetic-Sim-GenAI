# Kiểm định chất lượng cuối cùng — Day 17

Sinh viên: **Nguyễn Thanh Quang · 2A202603083**
Ngày: **01/12/2026**

## Trạng thái

**PARTIAL.** Các file bắt buộc có mặt; bộ AI có 20 ảnh, manifest và XML CVAT hợp lệ. Chưa thể ghi đầy đủ model ID/revision và tham số nội bộ vì công cụ ImageGen không cung cấp các trường đó. Một số box trong cảnh G5 đông đúc cần người nộp rà soát trực quan cuối trước khi coi là ground truth đã xác nhận.

## CARLA

- 30/30 ảnh review có ba nội dung bắt buộc.
- Kiểm tra độc lập lại 30 RGB, overlay, semantic mask, instance mask và `objects.json`.
- 76 box nhìn thấy: 30 bus, 32 person, 14 car.
- Tính lại instance pixel, bbox XYWH và semantic class: 0 sai khác.
- Có 8 box có cạnh dưới 20 px; giữ nguyên nhãn gốc và đề xuất lọc ở bản dẫn xuất nếu cần.
- Không sửa dữ liệu CARLA hoặc ground truth.

## Ảnh AI và nhãn

- 20 PNG, 4 ảnh mỗi nhóm G1–G5, 1672×941 px, mở được và hash khớp manifest.
- 20 trạng thái accepted; 0 rejected trong batch ảnh đã sinh. Ảnh ứng viên duyệt thủ công không được chép vào thư mục nộp.
- XML CVAT 1.1 có 20 ảnh, task `Day17-ai-images`, 90 box: 51 person, 26 car, 13 bus.
- XML parse thành công; box hữu hạn, không rỗng, trong biên, đúng taxonomy và không trùng tọa độ cùng lớp.
- Contact sheet và 20 overlay đã được xem; tệp kiểm tra đặt trong `out/ai_review/` (bị ignore, không nộp).
- Công cụ sinh: OpenAI built-in image_gen. Model ID/revision, seed, steps, guidance scale và scheduler không được công cụ tiết lộ; manifest ghi rõ trạng thái này. Không khai báo model Stable Diffusion là model đã chạy.
- Rà soát thêm: người điều khiển xe máy trong G5 và độ khít box trong cảnh đông. Xem `report/annotation_qa.md`.

## Kết quả kiểm thử đã thực hiện

| Lệnh | Kết quả |
|---|---|
| `python scripts/package_generated_images.py` | Tạo manifest và XML từ 20 ảnh; 90 box |
| `python -m unittest discover -s tests -v` | PASS: 20 ca dương/âm |
| `python scripts/validate_ai_images.py` | PASS: ảnh, manifest, hash và XML |
| `python scripts/label_ai.py --resume ai_images/boxes.xml` | PASS: đọc XML, sinh trang sửa nhãn cho 20 ảnh |
| `python scripts/day17_final_qa.py` | PARTIAL, exit code 2; dữ liệu và test PASS, provenance model ID/revision chưa được công cụ cung cấp |
| `git diff --check` | PASS, exit code 0; không có whitespace error |

Các test âm kiểm tra thư mục không có ảnh, dưới 20 ảnh, thiếu nhóm, nhóm dưới 4 ảnh, pending/rejected, ảnh thiếu XML, sai lớp, box ngoài biên, sai kích thước, SHA sai, metadata thiếu, annotation trùng và ảnh trùng nội dung.

## Tự đánh giá rubric

Đây là ước lượng để tự rà soát, không phải điểm chính thức.

| Tiêu chí | Tối đa | Ước tính | Bằng chứng |
|---|---:|---:|---|
| Review CARLA | 35 | 32 | 30 mục cụ thể và kiểm tra độc lập mask/box |
| Tổng kết CARLA | 15 | 14 | Ba vấn đề lặp lại, coverage gap và tham số chạy tiếp |
| Sinh ảnh AI | 15 | 14 | 20 ảnh thật, đủ 5 nhóm; G1_01 yếu hơn mô tả tình huống |
| Bounding box | 25 | 20 | 90 box và overlay; cảnh đông vẫn cần xác nhận người |
| Báo cáo AI | 10 | 8 | Có công cụ/prompt/số liệu; model ID/revision không được cung cấp |
| **Tổng tự đánh giá** | **100** | **88** | Không phải điểm giảng viên |

## Việc còn lại

1. Người nộp rà soát cuối các box người trong `g5_01.png`–`g5_04.png` bằng overlay ở `out/ai_review/overlays/`.
2. Mở notebook trong Google Colab GPU nếu cần tái lập bằng Stable Diffusion; notebook đó là pipeline thay thế để chạy riêng, không phải nguồn của 20 ảnh hiện tại.
3. Xác nhận repo fork vẫn public và mở trên GitHub; chưa push hoặc thay remote.

Không có API key, token, checkpoint model hay ảnh bị loại trong thư mục nộp. Không commit hoặc push được thực hiện.
