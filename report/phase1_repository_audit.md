# Kiểm tra repository và yêu cầu Day 17

## Repository

- Sinh viên: Nguyễn Thanh Quang · 2A202603083.
- Nhánh `main`; commit nền `602a6976bf5e8cdb6ad453c71bafc08f1d5f46d6`.
- Remote giữ nguyên: `https://github.com/ThanhQuangPK03714/K5-L2L3-Lab-Day17-2A202603083-NguyenThanhQuang-Synthetic-Sim-GenAI`.
- Không commit/push và không chỉnh sửa remote.

## Yêu cầu và dữ liệu

Nguồn yêu cầu là `README.md`, `GUIDE.md`, `SCENARIO.md`, `CHECKLIST.md`, `labels_carla/README.md`. CARLA có 120 RGB, 30 ảnh review và 30 bộ overlay/class/instance mask; 30 mục review liên kết với `objects.json`. Dữ liệu gốc và nhãn CARLA được giữ nguyên.

## Môi trường phiên này

- Windows, Python toàn cục 3.11.9; CPU i5-12500H, GPU NVIDIA RTX 3050 Ti Laptop 4 GB.
- PyTorch/Diffusers không có trong Python global; không tải model checkpoint lớn.
- `requirements.txt` đã cài thành công: NumPy 2.2.6, Pillow 11.3.0, PyYAML 6.0.2.
- Ảnh AI thực tế được tạo bằng ImageGen tích hợp; công cụ không công khai model ID/revision hoặc tham số inference.

## Kết quả hiện tại

- `report/carla_review.md`: 30 mục và tổng kết lô.
- CARLA mask/box/class đã được đối chiếu độc lập: 0 sai khác; 76 box nhìn thấy.
- `ai_images/`: 20 PNG, bốn ảnh cho mỗi nhóm; manifest và CVAT XML có.
- Annotation: 90 box; validator và test âm/dương trong `tests/`.
- Tình trạng PARTIAL do thiếu model ID/revision từ công cụ và cần rà soát cuối các box người trong cảnh đông.

## File không thuộc bộ nộp

Contact sheet và overlay AI để xem nằm dưới `out/ai_review/`; `.gitignore` loại `out/`. Các file này không được đặt trong `ai_images/`.
