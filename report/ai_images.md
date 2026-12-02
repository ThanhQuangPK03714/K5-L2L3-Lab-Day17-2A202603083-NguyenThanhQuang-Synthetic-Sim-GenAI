# Báo cáo ảnh tổng hợp bằng AI

Sinh viên: **Nguyễn Thanh Quang · 2A202603083**

## Kết quả tạo ảnh

Trong phiên này, ảnh được tạo bằng **công cụ OpenAI image_gen tích hợp sẵn**. Công cụ không công khai model ID/revision, seed, số bước, guidance scale hay scheduler; các trường này được ghi rõ là không được cung cấp trong `ai_images/generation_manifest.csv`, không suy đoán giá trị. Công cụ không nhận negative prompt riêng; các ràng buộc tránh lỗi được đưa vào prompt. Ảnh đầu ra là PNG 1672×941, xấp xỉ 16:9. Không tải ảnh Internet, không dùng ảnh CARLA/fallback và không dùng Python để vẽ giả ảnh AI.

- Ảnh được tạo thành công và giữ trong bộ cuối: **21**.
- Ảnh bị loại sau sinh: **0**; không có ứng viên lỗi được đưa vào bộ nộp.
- Số lượng theo nhóm: **G1: 5 ảnh; G2–G5: 4 ảnh/nhóm**.
- Kiểm tra trực quan: đã xem từng ảnh và contact sheet overlay; các đối tượng chính nhận diện được, không thấy lỗi hình học nghiêm trọng làm mất khả năng gán box.
- Một yêu cầu sinh ban đầu bị công cụ từ chối; không sinh ra file và không được tính là ảnh. Sau rà soát, `g1_01.png` được giữ làm cảnh bổ trợ vì trẻ chỉ đứng cạnh xe buýt; thêm `g1_05.png` thể hiện rõ trẻ bước ra từ sau xe. `g4_01.png` ban đầu là ngõ ban ngày không đúng nhóm G4 nên được thay bằng cảnh đường có sương mù.

## Kịch bản và prompt

Các prompt đầy đủ theo từng ảnh được lưu nguyên văn trong manifest; dưới đây là nội dung chính của năm nhóm.

| Nhóm | Nội dung prompt thực tế |
|---|---|
| G1 | Ảnh dashcam phố dân cư Việt Nam, xe buýt đỗ và trẻ em ở gần mép trước/sau xe. Các biến thể đặt trẻ trên vỉa hè hoặc ló một phần khỏi thân xe; ánh sáng ban ngày, hình dáng tự nhiên. |
| G2 | Phố Hà Nội/đô thị Việt Nam ban đêm, mưa, mặt đường ướt phản chiếu, người đi bộ qua đường và xe ở các khoảng cách khác nhau; đảm bảo người còn nhìn rõ. |
| G3 | Ngõ dân cư hẹp ban ngày, xe con đỗ ven đường, nhiều người đi bộ, xe máy đỗ và nhà phố Việt Nam; có các biến thể che khuất và bố cục khác nhau. |
| G4 | Đường Việt Nam có sương mù hoặc ngược sáng nhẹ, xe buýt/ô tô và người bên lề; giữ chi tiết đối tượng, tránh trắng xóa. |
| G5 | Đường đô thị Việt Nam giờ tan tầm, xe buýt, ô tô, người đi bộ và người lái xe máy; mật độ cao nhưng bố cục vẫn đọc được. |

Manifest ghi prompt riêng cho từng ảnh, trạng thái duyệt, kích thước và SHA256. Model revision và tham số nội bộ không có trong phản hồi của công cụ nên không thể tái lập bit-for-bit từ metadata hiện tại.

## Kiểm định và annotation

- 21/21 PNG mở được; tên theo mẫu `g1_01.png`…`g5_04.png` cùng `g1_05.png`; không trùng SHA256.
- `boxes.xml` dùng CVAT for images 1.1, task `Day17-ai-images`, mở lại được qua `simkit.cvat.parse_xml`.
- Tổng **98 box**: 58 `person`, 26 `car`, 14 `bus`. Đây là số đếm theo XML hiện hành, không phải ngưỡng validator. Không gán box cho xe máy; người điều khiển xe máy được gán `person` khi nhìn thấy rõ.
- Box được vẽ thủ công theo phần nhìn thấy. Trẻ ở `g1_04.png` và `g1_05.png` có `occluded=1`; các vật thể bị che trong cảnh đông được đánh dấu theo phần bị che, còn xe buýt bị cắt biên được đánh dấu `truncated=true`.
- Toàn bộ 21 ảnh được rà bằng contact sheet overlay trong `out/ai_review/`; các ảnh kiểm tra nằm ngoài `ai_images/` để không lẫn vào bộ nộp.
- Những khung G5 đông xe/người (`g5_01.png`–`g5_04.png`) đã được rà ở kích thước gốc. Đã thêm box người lái xe máy/người đi bộ bị bỏ sót và rà lại box theo phần nhìn thấy cùng cờ che khuất.

## Nhận xét chất lượng

Ảnh tạo được góc nhìn qua kính lái, bối cảnh đường phố Việt Nam, xe buýt/ô tô/người và các điều kiện thời tiết khác nhau. Đêm mưa và ngõ hẹp có đối tượng đủ rõ để gán nhãn. `g1_05.png` thể hiện trực tiếp trẻ bước ra từ sau xe buýt; `g1_01.png` vẫn là cảnh trẻ đứng cạnh xe nên không được xem là ví dụ trực tiếp cho tình huống này. `g4_01.png` được thay bằng cảnh sương mù vì khung cũ không đúng kịch bản G4. Một số biển số/biển tuyến có chữ sinh không chuẩn, nhưng không che vật thể mục tiêu. Ảnh G4 xa có đối tượng nhỏ; chỉ gán box nhìn thấy đủ rõ và lớn hơn ngưỡng khoảng 20×20 px.

AI tạo ảnh thêm đa dạng bối cảnh, thời tiết và mật độ giao thông, nhưng không có ground truth pixel chính thức như CARLA; nội dung chữ và chi tiết nhỏ có thể giả. CARLA có mask và metadata lặp lại được nhưng lô S-01 ít đa dạng hơn và có dấu hiệu xe buýt nổi. Khi kết hợp, nên giữ nguồn và split riêng, kiểm tra người thật đối với nhãn AI, rồi đánh giá trên tập thật độc lập.

## Lưu ý về provenance

Manifest phân biệt rõ thông tin công cụ trả về và thông tin không được cung cấp. Trạng thái `accepted` nghĩa là ảnh đã được xem trong phiên và giữ lại cho bài tập; nó không khẳng định model nội bộ hay tham số không quan sát được. Công cụ không tiết lộ model ID/revision; manifest ghi rõ giới hạn này, không suy đoán giá trị.
