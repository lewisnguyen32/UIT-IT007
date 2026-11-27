# Cache đề cuối kỳ

Mỗi file `CK-*.md` chia theo trang PDF tính từ 1. Bốn đề có lớp chữ được trích bằng `pdfplumber` (`layout=True`); bố cục cột, bảng, ký hiệu và hình có thể sai hoặc thiếu, cần đối chiếu PDF gốc. Các khoảng trắng bên trong dòng được giữ để hỗ trợ đọc bố cục.

CK-2223-2 chỉ chứa ảnh, không có lớp chữ: năm ảnh `CK-2223-2-page-*.png` render trực tiếp từ PDF và được liên kết theo trang trong file Markdown. Chưa có OCR tiếng Việt; không coi ảnh là văn bản đã trích.

`manifest.json` lưu SHA-256, số trang và các trang có ít hoặc không có chữ. `extract.py` bỏ qua PDF có hash không đổi khi file cache đã tồn tại; nếu PDF thay đổi, cần kiểm lại ảnh tương ứng với các trang thiếu chữ và cập nhật nhận xét ở đây. Chạy bằng Python có `pdfplumber` từ thư mục bất kỳ. Không dùng cache làm bằng chứng cho các chi tiết hình ảnh, bảng hoặc ký hiệu chưa được kiểm trong bản gốc.
