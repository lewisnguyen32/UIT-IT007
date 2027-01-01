# Các dạng tự luận cuối kỳ

Tổng hợp từ phần tự luận của 7 đề cuối kỳ 2022–2026, phạm vi Chương 5–8. Đề mới vẫn có thể ra dạng khác. File này không kèm đáp án, để bạn còn tự làm.

**Mã đề:** hai số đầu là năm bắt đầu, số cuối là học kỳ. Ví dụ `232` là HK2 2023–2024. Chữ `B` là bản khác của cùng đề.

## Năm dạng

| Dạng | Yêu cầu | Đề có dạng này |
|---|---|---|
| 1. Đúng/Sai | Chỉ ghi Đúng hoặc Sai, không giải thích | 232, 241 |
| 2. Thuật ngữ tiếng Anh | Trả lời tối đa 2 từ | 232, 241, 251 |
| 3. Giải thích ngắn | Nêu khái niệm, lý do hoặc so sánh | 221, 231, 232, 241, 251 |
| 4. Bài tính | Kẻ bảng hoặc tính ra số | 221, 222, 231, 241, 242, 251 |
| 5. Điền semaphore | Đặt `wait`, `signal` vào chỗ trống | 232, 242 |

**Nên ưu tiên:**

1. Thay trang, Banker và semaphore ép thứ tự: đều đã ra ở ít nhất 2 đề.
2. Thuật ngữ tiếng Anh: có trong 3 trên 4 đề gần nhất.

## Dạng 1: Đúng/Sai

| Mục | Phát biểu xoay quanh | Đề |
|---|---|---|
| [5.4](chuong-5/5.04-giai-phap-phan-mem.md) | Peterson thuộc nhóm phần mềm hay phần cứng | [241 câu 1a](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) |
| [5.4](chuong-5/5.04-giai-phap-phan-mem.md) | Giải pháp dựa trên ngắt có cần phần cứng không | [232 câu 1d](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-4>) |
| [6.3](chuong-6/6.3-ngan-deadlock.md), [6.4](chuong-6/6.4-tranh-deadlock.md) | Ngăn khác tránh deadlock ở đâu | [232 câu 1b](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-3>) |
| [6.4](chuong-6/6.4-tranh-deadlock.md) | Unsafe có chắc chắn là deadlock không | [241 câu 1b](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) |
| [7.4](chuong-7/7.4-mo-hinh-quan-ly-bo-nho.md) | Kết khối chữa loại phân mảnh nào | [232 câu 1c](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-3>) |
| [7.5](chuong-7/7.5-co-che-phan-trang.md) | Phân trang cấp phát liên tục hay không | [241 câu 1c](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) |
| [8.5](chuong-8/8.5-thrashing.md) | Khi nào xuất hiện thrashing | [232 câu 1a](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-3>) |
| [8.5](chuong-8/8.5-thrashing.md) | Working set và mức độ đa chương | [241 câu 1d](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) |

**Cách làm:** gạch chân từ dễ bị tráo, như *ngăn/tránh*, *nội/ngoại*, *phần cứng/phần mềm*, *chắc chắn/có thể*.

## Dạng 2: Thuật ngữ tiếng Anh

Đề mô tả bằng tiếng Việt, bạn ghi tên tiếng Anh, tối đa 2 từ.

| Mục | Mô tả trong đề | Đề |
|---|---|---|
| [5.A](chuong-5/5.A-liveness.md) | Tập đặc điểm hệ thống phải thỏa để tiến trình thực sự chạy | [241 câu 2a](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) |
| [6.2](chuong-6/6.2-mo-hinh-hoa-he-thong.md) | Đồ thị có hướng mô hình hóa việc sử dụng tài nguyên | [251 câu 1a](<../Cuối Kỳ/Đề thi/cache/CK-2526-1.md#tự-luận-câu-1>) |
| [6.7](chuong-6/6.7-phat-hien-deadlock.md) | Đồ thị để phát hiện deadlock khi mỗi loại tài nguyên có một thực thể | [232 câu 2b](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-4>) |
| [7.2](chuong-7/7.2-cac-kieu-dia-chi-nho.md) | Kiểu địa chỉ là một vị trí nhớ được diễn tả trong chương trình | [241B câu 2c](<../Cuối Kỳ/Đề thi/cache/CK-2425-1B.md#câu-2c>) |
| [7.4](chuong-7/7.4-mo-hinh-quan-ly-bo-nho.md) | Cơ chế chia bộ nhớ chính thành số phần cố định, rời nhau | [251 câu 1b](<../Cuối Kỳ/Đề thi/cache/CK-2526-1.md#tự-luận-câu-1>) |
| [8.1](chuong-8/8.1-tong-quan-bo-nho-ao.md) | Kỹ thuật xử lý tiến trình không được nạp toàn bộ vào bộ nhớ vật lý | [232 câu 2a](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-4>) |
| [8.2](chuong-8/8.2-demand-paging.md) | Trang bị chọn để thay khi hết khung trống | [251 câu 1c](<../Cuối Kỳ/Đề thi/cache/CK-2526-1.md#tự-luận-câu-1>) |
| [8.5](chuong-8/8.5-thrashing.md) | Hiện tượng trang bị hoán chuyển vào/ra liên tục | [241 câu 2b](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) |

**Cách làm:** học đúng chính tả và đủ từ. Nếu tên đầy đủ dài hơn 2 từ thì đọc kỹ giới hạn của đề trước khi ghi.

## Dạng 3: Giải thích ngắn

| Mục | Đề hỏi gì | Đề |
|---|---|---|
| [5.6](chuong-5/5.06-mutex-locks.md) | Vì sao spinlock kém phù hợp với hệ thống đơn bộ xử lý và thường dùng trên hệ thống nhiều bộ xử lý | [251 câu 3](<../Cuối Kỳ/Đề thi/cache/CK-2526-1.md#tự-luận-câu-3>) |
| [7.3](chuong-7/7.3-chuyen-doi-dia-chi-nho.md) | So sánh dynamic linking và dynamic loading theo thời điểm và hỗ trợ của HĐH | [232 câu 3, lần 1](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-4>) |
| [7.3](chuong-7/7.3-chuyen-doi-dia-chi-nho.md) | Dynamic linking là gì, vì sao tiết kiệm bộ nhớ và đĩa | [232B câu 3](<../Cuối Kỳ/Đề thi/cache/CK-2324-2B.md#câu-3>) |
| [7.4](chuong-7/7.4-mo-hinh-quan-ly-bo-nho.md) | Kết khối dùng để làm gì | [241 câu 3](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) |
| [7.5](chuong-7/7.5-co-che-phan-trang.md) | Phân trang có gây phân mảnh không, vì sao | [231 câu 3](<../Cuối Kỳ/Đề thi/cache/CK-2324-1.md#trang-5>), [231B câu 3](<../Cuối Kỳ/Đề thi/cache/CK-2324-1B.md#câu-3>) |
| [7.5](chuong-7/7.5-co-che-phan-trang.md) | Vai trò của TLB và lý do sử dụng | [221 câu 2](<../Cuối Kỳ/Đề thi/cache/CK-2223-1.md#trang-5>) |

**Cách làm:** viết theo thứ tự *khái niệm → cơ chế → lý do hoặc ví dụ*. Nếu đề cho sẵn tiêu chí so sánh thì trả lời lần lượt từng tiêu chí.

## Dạng 4: Bài tính

### 4.1 Thay trang

Đề: [221 câu 1](<../Cuối Kỳ/Đề thi/cache/CK-2223-1.md#trang-5>) (FIFO, OPT) · [241 câu 4](<../Cuối Kỳ/Đề thi/cache/CK-2425-1.md#trang-4>) (OPT, LRU) · [242 câu 28](<../Cuối Kỳ/Đề thi/cache/CK-2425-2.md#câu-28>) (LRU, OPT). Bài ôn: [8.3](chuong-8/8.3-giai-thuat-thay-trang.md).

1. Nếu đề cho địa chỉ, đổi sang số trang trước.
2. Kẻ bảng: mỗi cột là một lần truy xuất, mỗi hàng là một khung.
3. Tính cả các lần nạp vào khung trống là lỗi trang.
4. Hết khung trống mới chọn trang bị thay, theo đúng giải thuật đề yêu cầu.
5. Ghi rõ kết quả đề hỏi: trang bị thay hay tổng số lỗi.

### 4.2 Banker, xét một yêu cầu cấp phát

Đề: [231 câu 1](<../Cuối Kỳ/Đề thi/cache/CK-2324-1.md#trang-4>) · [231B câu 1](<../Cuối Kỳ/Đề thi/cache/CK-2324-1B.md#câu-1>) · [251 câu 2](<../Cuối Kỳ/Đề thi/cache/CK-2526-1.md#tự-luận-câu-2>). Bài ôn: [6.6](chuong-6/6.6-giai-thuat-yeu-cau-tai-nguyen.md), [6.5](chuong-6/6.5-giai-thuat-banker.md).

1. Tính `Need = Max − Allocation`.
2. Kiểm `Request ≤ Need`. Sai thì từ chối vì vượt mức đã khai báo.
3. Kiểm `Request ≤ Available`. Sai thì tiến trình phải chờ.
4. Cấp thử: `Available` giảm, `Allocation` tăng, `Need` giảm một lượng bằng `Request`.
5. Tìm chuỗi an toàn. Có thì đáp ứng, không có thì chưa đáp ứng và trả lại trạng thái cũ.

Dừng ngay ở bước đầu tiên không thỏa và nêu rõ loại tài nguyên nào vi phạm.

### 4.3 Chọn vùng nhớ trong phân vùng cố định

Đề: [222 câu 1](<../Cuối Kỳ/Đề thi/cache/CK-2223-2.md#trang-4>) (first-fit, best-fit) · [242 câu 27](<../Cuối Kỳ/Đề thi/cache/CK-2425-2.md#câu-27>) (next-fit, worst-fit). Bài ôn: [7.4](chuong-7/7.4-mo-hinh-quan-ly-bo-nho.md).

1. Gạch các vùng đã cấp phát.
2. Gạch các vùng nhỏ hơn tiến trình.
3. Áp dụng quy tắc chọn. Chỉ next-fit dùng vị trí con trỏ.

### 4.4 Bảng trang và đổi địa chỉ

Đề: [222 câu 2](<../Cuối Kỳ/Đề thi/cache/CK-2223-2.md#trang-4>) (dựng bảng trang) · [242 câu 28a](<../Cuối Kỳ/Đề thi/cache/CK-2425-2.md#câu-28>) (chuỗi số trang). Bài ôn: [7.5](chuong-7/7.5-co-che-phan-trang.md).

1. Địa chỉ luận lý chia cho kích thước trang: thương là số trang `p`, dư là độ dời `d`.
2. Địa chỉ vật lý chia cho kích thước trang: thương là số khung `f`, dư là `d`.
3. Hai độ dời phải bằng nhau. Ghi `p → f` vào bảng trang.

### 4.5 Số địa chỉ ảo và số bit

Đề: [231 câu 2](<../Cuối Kỳ/Đề thi/cache/CK-2324-1.md#trang-5>). Bài ôn: [7.5](chuong-7/7.5-co-che-phan-trang.md).

- Số địa chỉ ảo = số trang × kích thước trang.
- Số bit tối thiểu của một mục = `⌈log₂(số khung)⌉` + các bit phụ đề yêu cầu.

## Dạng 5: Điền semaphore

Đề: [232 câu 3, lần 2](<../Cuối Kỳ/Đề thi/cache/CK-2324-2.md#trang-4>) · [242 câu 26](<../Cuối Kỳ/Đề thi/cache/CK-2425-2.md#câu-26>). Bài ôn: [5.7.3–5.7.4](chuong-5/5.07.3-5.07.4-ung-dung-semaphores.md).

1. Viết ra thứ tự bắt buộc giữa các đoạn: đoạn nào phải xong trước đoạn nào.
2. Với mỗi lần phải chờ nhau, dùng một semaphore khởi tạo bằng **0**.
3. Đặt `signal` **ngay sau** đoạn chạy trước, `wait` **ngay trước** đoạn chạy sau.
4. Chạy thử với trường hợp tiến trình phải chờ được cấp CPU trước.
5. Ghi rõ giá trị khởi tạo. Chỗ không cần lệnh thì làm theo hướng dẫn của đề, ví dụ ghi `BLANK`.

## Xem thêm

- [Tự luận ôn tập W06–W10 thầy gửi](<../Cuối Kỳ/Đề thi/tu-luan-on-tap-W06-10.md>): 25 câu có gợi ý giải.
- Toàn cảnh có nhãn `[TỰ LUẬN]`: [Chương 5 và 6](TOAN_CANH_CHUONG_5_6.md), [Chương 7 và 8](TOAN_CANH_CHUONG_7_8.md).
- Các bước làm bài là phần tóm tắt tự soạn từ bài ôn từng mục. Nguồn slide nằm trong các bài đó.
