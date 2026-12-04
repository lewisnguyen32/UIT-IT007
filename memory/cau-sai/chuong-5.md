# Câu từng sai Chương 5 — Đồng bộ tiến trình

## CS-C05-001 | 5.1 | đã đúng lại | 2026-12-04
- Nguồn: Câu tự soạn, CH5-51-53-TN01 ý a. [Bài 5.1](../../output/chuong-5/5.01-race-condition.md), W06 slide 11, 15–16.
- Câu hỏi: Hai tiến trình đặt ghế cùng đọc số ghế còn trống, mỗi tiến trình trừ 1 rồi ghi lại. Nếu cả hai đọc trước khi bên nào ghi, bộ đếm chỉ giảm 1. Nếu bên này ghi xong rồi bên kia mới đọc, bộ đếm giảm 2. Hiện tượng này gọi là gì?
- Trả lời sai đầu tiên (2026-12-04): a) Không nhớ, nhắc lại kiến thức này.
- Đáp án: `race condition`.
- Lỗi: Không nhớ thuật ngữ. Cần nhận diện tình huống hai lượt cập nhật dữ liệu dùng chung cho kết quả khác nhau khi đổi thứ tự đọc và ghi.

CS-C05-001 | 2026-12-04 | trả lời khi kiểm tra lại: 1. race condition | đúng thuật ngữ trong tình huống cấp PID.

## CS-C05-002 | 5.2 | đã đúng lại | 2026-12-04
- Nguồn: Câu tự soạn, CH5-51-53-TN01 ý b. [Bài 5.2–5.3](../../output/chuong-5/5.02-5.03-vung-tranh-chap.md), W06 slide 19.
- Câu hỏi: Một tiến trình phải chạy một đoạn mã để xin quyền vào vùng tranh chấp. Đoạn mã xin quyền đó gọi là gì?
- Trả lời sai đầu tiên (2026-12-04): b) critical section
- Đáp án: `entry section`.
- Lỗi: Nhầm phần xin quyền vào với vùng mã truy cập dữ liệu dùng chung.

CS-C05-002 | 2026-12-04 | trả lời khi kiểm tra lại: 2. Không biết (Có vẻ là entry section) | đúng thuật ngữ trong tình huống lấy khóa, còn do dự.

## CS-C05-003 | 5.3 | cần ôn | 2026-12-04
- Nguồn: Câu tự soạn, CH5-51-53-TN01 ý c. [Bài 5.2–5.3](../../output/chuong-5/5.02-5.03-vung-tranh-chap.md), W06 slide 21, 25, 46.
- Câu hỏi: Từ lúc P yêu cầu vào vùng tranh chấp, lời giải bảo đảm các tiến trình khác được vào trước P tổng cộng tối đa 3 lượt. Đây là tiêu chí nào?
- Trả lời sai đầu tiên (2026-12-04): c)bounded ... nếu tôi nhớ không nhầm (... là không nhớ)
- Đáp án: `bounded waiting`.
- Lỗi: Nhớ từ `bounded`, thiếu `waiting`; câu trả lời chưa thể hiện mức hiểu tiêu chí.

CS-C05-003 | 2026-12-04 | trả lời khi kiểm tra lại: 3. D (Hoặc C, không rõ) | chưa chọn được một phương án. Có nêu C (`bounded waiting`), còn phân vân với D (`mutual exclusion` và `progress`).
