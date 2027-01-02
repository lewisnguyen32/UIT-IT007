# Chương 7 — Quản lý bộ nhớ

## CH7-71-01

Ngày 01/01/2027, đã trả lời và chữa ba câu điền thuật ngữ tự soạn mục 7.1. Đúng 1/3 thuật ngữ, cả ba đáp án đúng định dạng 1–3 từ.

- **a–b)** Xem [CS-C07-001 và CS-C07-002](cau-sai/chuong-7.md).
- **c)** Yêu cầu quản lý bộ nhớ nhằm ngăn tiến trình truy xuất ngoài vùng địa chỉ được phép gọi là ____. Trả lời `protection`, đúng khái niệm và thuật ngữ. W09 slide 7, 10.

## CH7-71-02

Mục 7.1. Ba câu tự soạn, đã chữa cả ba ý ngày 01/01/2027. Đúng 2/3 thuật ngữ. Nguồn W09 slide 6, 8, 10.

- **a)** Xem [CS-C07-003](cau-sai/chuong-7.md).
- **b)** Tiến trình P đã sẵn sàng chạy. Tiến trình Q còn trên đĩa vì chưa có chỗ để nạp vào bộ nhớ. Q đang thuộc hàng đợi gọi là ____.
- **c)** Trong các yêu cầu quản lý bộ nhớ, yêu cầu cho phép nhiều tiến trình cùng truy xuất một vùng nhớ được cấp quyền dùng chung gọi là ____. Trả lời `sharing`, đúng khái niệm, thuật ngữ và định dạng.

Ý b kiểm tra lại [CS-C07-001](cau-sai/chuong-7.md).

## 7.2 Cơ chế linking và nạp chương trình

Ngày 01/01/2027 đã giải thích [bài 7.2](../output/chuong-7/7.2-cac-kieu-dia-chi-nho.md), đối chiếu W09 slide 15–16 gốc. Hình slide 15 dùng `JMP` để chỉ đích chuyển điều khiển của lời gọi. Ví dụ `cal.exe` ở slide 16 có độ dời lúc nạp suy ra là 20 000.

## CH7-73-01

Mục 7.3.1. Ba câu tự soạn, đã chữa ngày 01/01/2027. Đúng 3/3 về khái niệm, thuật ngữ và định dạng. Nguồn W09 slide 19–22.

- **a)** Tiến trình được chuyển sang vùng RAM khác trong lúc đang chạy. Lần truy cập tiếp theo vẫn dùng cùng địa chỉ luận lý, nhưng phần cứng ánh xạ nó sang vị trí mới. Kiểu kết gán này là ____.
- **b)** Vị trí RAM đã được ấn định khi tạo mã máy từ mã nguồn. Nếu muốn đặt chương trình ở vị trí khác, phải tạo lại mã máy. Kiểu kết gán này là ____.
- **c)** Tệp thực thi chứa địa chỉ tương đối. Mỗi lần mở chương trình, hệ điều hành chọn vị trí trong RAM và các địa chỉ được sửa theo vị trí đó trước khi CPU chạy lệnh đầu tiên. Kiểu kết gán này là ____.

Trả lời: a) `execution-time binding`, b) `compile-time binding`, c) `load-time binding`.

## 7.5.1 Tra ngược bảng trang

Ngày 01/01/2027 đã chữa bài từ ảnh người dùng gửi. Địa chỉ vật lý `4100`, kích thước trang/khung `1024` byte, bảng trang `0–5 → [6, 4, 5, 7, 1, 9]`. Người dùng chọn `1028`, đúng, và yêu cầu cách làm chắc chắn. Đã hướng dẫn chia lấy thương và dư để tìm frame và offset, tra ngược frame `4` ở cột giá trị để tìm page `1`, rồi ghép lại. W09 slide 44–46.

## CH7-75-01

Mục 7.5.1. Ba câu tự soạn, đã chữa ngày 01/01/2027. Đúng 3/3 địa chỉ và các bộ `(page; frame; offset)`. Kích thước mỗi page và frame là 1 KB = 1024 byte. Bảng trang `0–5 → [5, 8, 3, 1, 6, 4]`. Nguồn W09 slide 44–46.

- **a)** Địa chỉ ảo `2300` ánh xạ sang địa chỉ vật lý nào?
- **b)** Địa chỉ vật lý `6660` ứng với địa chỉ ảo nào?
- **c)** Địa chỉ vật lý `8192` ứng với địa chỉ ảo nào?

Trả lời: a) 3324 (2; 3; 252), b) 4612 (4; 6; 516), c) 1024 (1; 8; 0).

## Mốc hoàn thành Chương 7

Ngày 01/01/2027, người học xác nhận đã học xong Chương 7 và làm một đề kết hợp ôn tập.
