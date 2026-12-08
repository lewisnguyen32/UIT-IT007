# Chương 5 — Đồng bộ tiến trình

## CH5-51-53-TN01

- **Phạm vi:** 5.1–5.3, W06 slide 4–28. Ba ý trả lời ngắn tự soạn, đã trả lời và chữa ngày 2026-12-04.
- **Chi tiết cần ôn:** a) `CS-C05-001`, b) `CS-C05-002`, c) `CS-C05-003` trong [sổ câu sai Ch5](cau-sai/chuong-5.md).

## CH5-51-53-02

- **Phạm vi:** 5.1–5.3, W06 slide 12–28. Câu tự soạn, đã chữa câu 1–4 ngày 2026-12-04.
- **Câu 1–3:** Tình huống mới kiểm lại `CS-C05-001`, `CS-C05-002`, `CS-C05-003` tương ứng. Xem [sổ câu sai Ch5](cau-sai/chuong-5.md).
- **Câu 4:** Cặp hành động nào lần lượt tương ứng với `exit section` rồi `remainder section`? Trả lời “4. A”, đúng. A. Nhả khóa, rồi xử lý dữ liệu riêng. W06 slide 19.
- **Câu 5 đang chờ:** Khi chưa được vào vùng tranh chấp, X lặp lại việc kiểm tra một cờ. Y vào hàng đợi chờ và chỉ trở lại hàng đợi sẵn sàng khi được đánh thức. Hai cách chờ này được phân loại thế nào?
   - A. X dùng sleep and wakeup, Y dùng busy waiting.
   - B. X dùng busy waiting, Y dùng sleep and wakeup.
   - C. Cả X và Y dùng busy waiting.
   - D. Cả X và Y dùng sleep and wakeup.

## 5.2 — Xác định vùng tranh chấp

- Đã giải thích ví dụ `processA` và `processB` trong ảnh LMS, gồm phạm vi cả khối `if/else` và các dòng trực tiếp truy cập biến dùng chung. Căn cứ W06 slide 18–19. Chưa có kết quả chấm của LMS.

## 5.4.1 — Giải pháp phần mềm 1

- Đã giải thích chứng minh `mutual exclusion` cho giải pháp dùng `turn` từ ảnh LMS, đối chiếu [bài 5.4](../output/chuong-5/5.04-giai-phap-phan-mem.md), W06 slide 33–34. Ảnh chưa xác nhận cụm từ LMS chấp nhận ở hai ô đỏ.

## 5.6 — Mutex locks

- Đã giải thích bốn bước khai báo, khởi tạo, lấy và nhả mutex POSIX từ ảnh LMS. Liên hệ `acquire`/`release` trong mã giả W06 slide 58–59. [Nguồn bổ sung về hàm Pthreads](https://docs.oracle.com/cd/E37838_01/html/E61057/sync-110.html).
