# Cache đề cuối kỳ

Mỗi file `CK-*.md` chia theo trang PDF tính từ 1. Bốn đề có lớp chữ được trích bằng `pdfplumber` (`layout=True`); bố cục cột, bảng, ký hiệu và hình có thể sai hoặc thiếu, cần đối chiếu PDF gốc. Các khoảng trắng bên trong dòng được giữ để hỗ trợ đọc bố cục.

CK-2223-2 chỉ chứa ảnh, không có lớp chữ: năm ảnh `CK-2223-2-page-*.png` render trực tiếp từ PDF và được liên kết theo trang trong file Markdown. Chưa có OCR tiếng Việt; không coi ảnh là văn bản đã trích.

`TL-W06-10-cau-hoi.md` và `TL-W06-10-goi-y.md` là [bài tự luận ôn tập thầy gửi](../tu-luan-on-tap-W06-10.md), trích bằng `pypdfium2` và tách riêng lời giải. Hai tệp này nằm ngoài `manifest.json` và `extract.py`, SHA-256 ghi trong chỉ mục.

`manifest.json` lưu SHA-256, số trang và các trang có ít hoặc không có chữ. `extract.py` giữ bản chữ khi SHA-256 khớp và cache đã có. Nếu thiếu ảnh của một trang, công cụ chỉ kết xuất lại ảnh đó. Khi cần tạo bản chữ mới, chạy bằng Python có `pdfplumber`. Các trang dạng ảnh cần `pdftoppm`. Sau khi PDF nguồn thay đổi, kiểm lại các mục trang/câu tương ứng trong [chỉ mục theo chương](../theo-chuong/README.md).

`CK-2324-1B.md`, `CK-2324-2B.md`, `CK-2425-1B.md`, `CK-2425-2.md` và `CK-2526-1.md` chép từ ảnh phần tự luận, chưa có PDF nên nằm ngoài `manifest.json` và `extract.py`. Khi có PDF, thêm vào kho như các đề khác rồi đối chiếu lại bản chép.
