# Chương 5 · Đồng bộ tiến trình

[Chỉ mục đề theo chương](README.md) · [PDF gốc](../README.md) · [Bài ôn Ch5](../../../output/chuong-5/README.md)

Bấm số trang để mở bản đọc. Số câu theo từng phần in trên đề. Cột lưu ý ghi dữ kiện chung hoặc chỗ cần kiểm trong PDF gốc.

## Phân bố theo mục

Tỷ trọng tính riêng trong từng phần của chương. Câu giao nhiều mục được đếm một lần ở dòng riêng.

| Phần trên LMS | Trắc nghiệm | % trắc nghiệm | Câu/ý tự luận | % tự luận |
|---|---:|---:|---:|---:|
| 01 · Vấn đề tranh chấp | 16 | 48,5% | 2 | 50,0% |
| 02 · Các công cụ đồng bộ | 9 | 27,3% | 2 | 50,0% |
| 03 · Các bài toán đồng bộ kinh điển | 7 | 21,2% | 0 | 0,0% |
| Chưa có mục LMS riêng · Critical Region | 1 | 3,0% | 0 | 0,0% |

| Mục LMS hoặc nhóm câu | Chủ đề | Trắc nghiệm | % trắc nghiệm | Câu/ý tự luận | % tự luận |
|---|---|---:|---:|---:|---:|
| 5.1 | [Race Condition](../../../output/chuong-5/5.01-race-condition.md) | 1 | 3,0% | 0 | 0,0% |
| 5.2–5.3 | [Vấn đề vùng tranh chấp](../../../output/chuong-5/5.02-5.03-vung-tranh-chap.md) | 6 | 18,2% | 0 | 0,0% |
| 5.4 | [Các giải pháp dựa trên ngắt (giải pháp phần mềm)](../../../output/chuong-5/5.04-giai-phap-phan-mem.md) | 3 | 9,1% | 2 | 50,0% |
| 5.5 | [Các giải pháp phần cứng](../../../output/chuong-5/5.05-giai-phap-phan-cung.md) | 3 | 9,1% | 0 | 0,0% |
| 5.6 | [Mutex Locks](../../../output/chuong-5/5.06-mutex-locks.md) | 0 | 0,0% | 0 | 0,0% |
| 5.7 | Semaphore tổng quát ([bài 5.7.1–5.7.2](../../../output/chuong-5/5.07.1-5.07.2-semaphores.md)) | 5 | 15,2% | 0 | 0,0% |
| 5.7.3–5.7.4 | [Ứng dụng của semaphores](../../../output/chuong-5/5.07.3-5.07.4-ung-dung-semaphores.md) | 0 | 0,0% | 1 | 25,0% |
| 5.8 | [Monitors](../../../output/chuong-5/5.08-monitors.md) | 3 | 9,1% | 0 | 0,0% |
| 5.A | [Liveness](../../../output/chuong-5/5.A-liveness.md) | 0 | 0,0% | 1 | 25,0% |
| 5.9 | [Bài toán Bounded Buffer](../../../output/chuong-5/5.09-bounded-buffer.md) | 2 | 6,1% | 0 | 0,0% |
| 5.10 | [Bài toán Readers - Writers](../../../output/chuong-5/5.10-readers-writers.md) | 2 | 6,1% | 0 | 0,0% |
| 5.11 | [Bài toán Dining Philosophers](../../../output/chuong-5/5.11-dining-philosophers.md) | 3 | 9,1% | 0 | 0,0% |
| 5.2–5.4 | Phân loại giải pháp đồng bộ | 2 | 6,1% | 0 | 0,0% |
| 5.4–5.5 | Peterson và hỗ trợ phần cứng | 1 | 3,0% | 0 | 0,0% |
| 5.6–5.7 | So sánh mutex và semaphore | 1 | 3,0% | 0 | 0,0% |
| Critical Region | Câu lệnh vùng tranh chấp có điều kiện, chưa có mục LMS riêng | 1 | 3,0% | 0 | 0,0% |
| **Tổng Ch5** | | **33** | **100%** | **4** | **100%** |

## Trắc nghiệm · 33 câu

| Mã đề | Câu | Trang PDF | Mục hoặc chủ đề | Lưu ý |
|---|---|---|---|---|
| CK-2425-1 | 2 | [1](../cache/CK-2425-1.md#trang-1) | 5.2–5.3 · Hai nhóm giải pháp đồng bộ theo cách chờ | — |
| CK-2425-1 | 8 | [2](../cache/CK-2425-1.md#trang-2) | 5.7 · Giá trị và thao tác semaphore | Chọn phát biểu sai. |
| CK-2425-1 | 10 | [2](../cache/CK-2425-1.md#trang-2) | 5.5 · Phân loại mô hình thứ tự bộ nhớ | — |
| CK-2425-1 | 12 | [3](../cache/CK-2425-1.md#trang-3) | 5.11 · Deadlock trong Dining Philosophers | Đề in hai nhãn D; kiểm PDF gốc và ghi rõ nếu chuẩn hóa nhãn. Liên hệ Ch6. |
| CK-2425-1 | 14 | [3](../cache/CK-2425-1.md#trang-3) | 5.8 · Monitor và biến điều kiện | Chọn phát biểu sai. |
| CK-2425-1 | 20 | [4](../cache/CK-2425-1.md#trang-4) | 5.2–5.3 · Tiêu chí của lời giải vùng tranh chấp | — |
| CK-2324-2 | 3 | [1](../cache/CK-2324-2.md#trang-1) | 5.7 · Giá trị, thao tác và loại semaphore | — |
| CK-2324-2 | 5 | [2](../cache/CK-2324-2.md#trang-2) | 5.2–5.4 · Phân loại giải pháp đồng bộ theo hỗ trợ HĐH | — |
| CK-2324-2 | 8 | [2](../cache/CK-2324-2.md#trang-2) | 5.10 · Readers–Writers: vai trò semaphore và hàng đợi | Mã Reader và Writer nằm trong hình của PDF. |
| CK-2324-2 | 12 | [3](../cache/CK-2324-2.md#trang-3) | 5.9 · Yêu cầu của bounded buffer | — |
| CK-2324-2 | 15 | [3](../cache/CK-2324-2.md#trang-3) | 5.5 · Khái niệm memory barrier | — |
| CK-2324-1 | 4 | [2](../cache/CK-2324-1.md#trang-2) | 5.6–5.7 · Phát biểu về mutex và semaphore | — |
| CK-2324-1 | 7 | [2](../cache/CK-2324-1.md#trang-2) | 5.8 · Biến điều kiện của monitor | — |
| CK-2324-1 | 13 | [3](../cache/CK-2324-1.md#trang-3) | 5.4–5.5 · Công cụ hỗ trợ Peterson trên kiến trúc hiện đại | — |
| CK-2324-1 | 14 | [3](../cache/CK-2324-1.md#trang-3) | 5.1 · Nhận diện lỗi truy cập đồng thời dữ liệu chia sẻ | — |
| CK-2324-1 | 15 | [3](../cache/CK-2324-1.md#trang-3) | 5.4 · Nguyên nhân Peterson có thể hoạt động sai | — |
| CK-2324-1 | 16 | [3](../cache/CK-2324-1.md#trang-3) | 5.9 · Đọc mã đồng bộ bounded buffer | Mã Producer và Consumer nằm trong hình của PDF. |
| CK-2324-1 | 24 | [4](../cache/CK-2324-1.md#trang-4) | 5.11 · Dining Philosophers: deadlock và starvation | — |
| CK-2324-1 | 25 | [4](../cache/CK-2324-1.md#trang-4) | 5.7 · Giá trị, khởi tạo và thao tác semaphore | — |
| CK-2223-2 | 3 | [1](../cache/CK-2223-2.md#trang-1) | 5.2–5.3 · Nhận diện đoạn mã thao tác trên dữ liệu chia sẻ | — |
| CK-2223-2 | 6 | [2](../cache/CK-2223-2.md#trang-2) | Critical Region: ý nghĩa của câu lệnh có điều kiện | Phép dựng region v when B do S chưa có mục giảng riêng trong bài soạn hiện hành |
| CK-2223-2 | 7 | [2](../cache/CK-2223-2.md#trang-2) | 5.4 · So sánh giải pháp Peterson và Bakery | — |
| CK-2223-2 | 8 | [2](../cache/CK-2223-2.md#trang-2) | 5.5 · Đọc mã đồng bộ bằng TestAndSet | Xem hình mã nguồn; phần chi tiết TestAndSet chưa có trong slide đang dùng |
| CK-2223-2 | 13 | [3](../cache/CK-2223-2.md#trang-3) | 5.2–5.3 · Điều kiện của lời giải vùng tranh chấp | — |
| CK-2223-2 | 19 | [4](../cache/CK-2223-2.md#trang-4) | 5.7 · Loại semaphore, hàng đợi và thao tác wait | — |
| CK-2223-2 | 20 | [4](../cache/CK-2223-2.md#trang-4) | 5.10 · Vai trò semaphore wrt trong bài toán Reader–Writer | Xem hình mã nguồn; kiểm tính duy nhất của đáp án trước khi chấm |
| CK-2223-1 | 2 | [1](../cache/CK-2223-1.md#trang-1) | 5.2–5.3 · Phân loại giải pháp đồng bộ | — |
| CK-2223-1 | 6 | [2](../cache/CK-2223-1.md#trang-2) | 5.11 · Đọc mã semaphore của bài toán các triết gia ăn tối | Xem hình mã nguồn trong PDF. Liên hệ Ch6. |
| CK-2223-1 | 10 | [3](../cache/CK-2223-1.md#trang-3) | 5.8 · Cơ chế cho tiến trình đợi trong monitor | — |
| CK-2223-1 | 12 | [3](../cache/CK-2223-1.md#trang-3) | 5.2–5.4 · Phân nhóm semaphore, monitor, critical region và cấm ngắt | Đề in «KHÔNG không»; kiểm yêu cầu trước khi trích để luyện |
| CK-2223-1 | 18 | [3](../cache/CK-2223-1.md#trang-3) | 5.4 · Giới hạn của cấm ngắt trên hệ thống đa bộ xử lý | — |
| CK-2223-1 | 21 | [4](../cache/CK-2223-1.md#trang-4) | 5.7 · Loại semaphore, hàng đợi và điều kiện chặn của wait | — |
| CK-2223-1 | 25 | [4](../cache/CK-2223-1.md#trang-4) | 5.2–5.3 · Điều kiện của lời giải vùng tranh chấp | — |

## Phần tự luận · 4 câu hoặc ý

| Mã đề | Câu | Trang PDF | Mục hoặc chủ đề | Lưu ý |
|---|---|---|---|---|
| CK-2425-1 | 1a | [4](../cache/CK-2425-1.md#trang-4) | 5.4 · Phân loại giải pháp Peterson | Đúng/Sai. |
| CK-2425-1 | 2a | [4](../cache/CK-2425-1.md#trang-4) | 5.A · Thuật ngữ về khả năng tiếp tục thực thi | Trả lời ngắn, tối đa hai từ theo đề. |
| CK-2324-2 | 1d | [4](../cache/CK-2324-2.md#trang-4) | 5.4 · Giải pháp đồng bộ dựa trên ngắt | Đúng/Sai, đề in ở phần Tự luận. Hướng dẫn ở trang 3. |
| CK-2324-2 | 3 (lần 2) | [4](../cache/CK-2324-2.md#trang-4)–[5](../cache/CK-2324-2.md#trang-5) | 5.7.3–5.7.4 · Dùng semaphore để ép thứ tự thực thi hai tiểu trình | Đề in hai câu cùng số 3; đây là câu thứ hai, mã và yêu cầu tiếp sang trang 5. |

## Câu từ đề chưa đủ · chưa tính vào tỷ trọng

CK-2425-2 (HK2 2024–2025) có câu 26–28. CK-2526-1 (HK1 2025–2026) có câu 1–3 tự luận. Cả hai bản đều chép từ ảnh.

| Mã đề | Câu | Bản chép | Mục hoặc chủ đề | Lưu ý |
|---|---|---|---|---|
| CK-2425-2 | 26 | [Câu 26](../cache/CK-2425-2.md#câu-26) | 5.7.3 · Dùng semaphore để ép thứ tự thực thi hai tiến trình | Điền bốn chỗ trống. Đề không nêu giá trị khởi tạo của S. |
| CK-2526-1 | 3 | [Tự luận câu 3](../cache/CK-2526-1.md#tự-luận-câu-3) | 5.6 · Mutex Locks, spinlock trên hệ thống đơn bộ xử lý và nhiều bộ xử lý | Giải thích ngắn (1 điểm). W06 slide 60. |
