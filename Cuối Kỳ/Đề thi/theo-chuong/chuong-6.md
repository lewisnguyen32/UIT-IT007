# Chương 6 · Deadlock

[Chỉ mục đề theo chương](README.md) · [PDF gốc](../README.md) · [Bài ôn Ch6](../../../output/chuong-6/README.md)

Bấm số trang để mở bản đọc. Số câu theo từng phần in trên đề. Cột lưu ý ghi dữ kiện chung hoặc chỗ cần kiểm trong PDF gốc.

## Phân bố theo mục

Tỷ trọng tính riêng trong từng phần của chương. Câu giao nhiều mục được đếm một lần ở dòng riêng.

| Mục LMS hoặc nhóm câu | Chủ đề | Trắc nghiệm | % trắc nghiệm | Câu/ý tự luận | % tự luận |
|---|---|---:|---:|---:|---:|
| 6.1 | [Vấn đề deadlock](../../../output/chuong-6/6.1-van-de-deadlock.md) | 2 | 8,7% | 0 | 0,0% |
| 6.2 | [Mô hình hóa hệ thống](../../../output/chuong-6/6.2-mo-hinh-hoa-he-thong.md) | 4 | 17,4% | 0 | 0,0% |
| 6.3 | [Ngăn deadlock](../../../output/chuong-6/6.3-ngan-deadlock.md) | 1 | 4,3% | 0 | 0,0% |
| 6.4 | [Tránh deadlock](../../../output/chuong-6/6.4-tranh-deadlock.md) | 1 | 4,3% | 1 | 25,0% |
| 6.5 | [Tránh deadlock - Giải thuật Banker](../../../output/chuong-6/6.5-giai-thuat-banker.md) | 4 | 17,4% | 0 | 0,0% |
| 6.6 | [Tránh deadlock - Giải thuật yêu cầu tài nguyên](../../../output/chuong-6/6.6-giai-thuat-yeu-cau-tai-nguyen.md) | 1 | 4,3% | 1 | 25,0% |
| 6.7 | [Phát hiện deadlock](../../../output/chuong-6/6.7-phat-hien-deadlock.md) | 3 | 13,0% | 1 | 25,0% |
| 6.8 | [Phục hồi deadlock](../../../output/chuong-6/6.8-phuc-hoi-deadlock.md) | 1 | 4,3% | 0 | 0,0% |
| 6.1–6.4 | Điều kiện deadlock, chu trình hoặc trạng thái an toàn | 2 | 8,7% | 0 | 0,0% |
| 6.2, 6.7 | Mô hình cấp phát và phát hiện deadlock | 1 | 4,3% | 0 | 0,0% |
| 6.3–6.4 | So sánh ngăn và tránh deadlock | 0 | 0,0% | 1 | 25,0% |
| 6.3–6.7 | So sánh ngăn, tránh và phát hiện deadlock | 1 | 4,3% | 0 | 0,0% |
| 6.3–6.8 | So sánh ngăn, tránh và phục hồi deadlock | 1 | 4,3% | 0 | 0,0% |
| 6.5/6.7 | Đọc bảng cấp phát để xét deadlock | 1 | 4,3% | 0 | 0,0% |
| **Tổng Ch6** | | **23** | **100%** | **4** | **100%** |

## Trắc nghiệm · 23 câu

| Mã đề | Câu | Trang PDF | Mục hoặc chủ đề | Lưu ý |
|---|---|---|---|---|
| CK-2425-1 | 6 | [2](../cache/CK-2425-1.md#trang-2) | 6.5 · Xác định chuỗi an toàn | Dùng bảng chung của câu 6–7. |
| CK-2425-1 | 7 | [2](../cache/CK-2425-1.md#trang-2) | 6.6 · Kiểm yêu cầu cấp phát | Dùng bảng chung của câu 6–7. |
| CK-2425-1 | 9 | [2](../cache/CK-2425-1.md#trang-2) | 6.2 · Chu trình trong đồ thị cấp phát | Chọn phát biểu sai. |
| CK-2425-1 | 18 | [3](../cache/CK-2425-1.md#trang-3) | 6.7 · Độ phức tạp phát hiện deadlock | — |
| CK-2324-2 | 2 | [1](../cache/CK-2324-2.md#trang-1) | 6.5 · Banker: nhận diện chuỗi an toàn | Dùng bảng Allocation, Max và Available. |
| CK-2324-2 | 4 | [2](../cache/CK-2324-2.md#trang-2) | 6.1 · Các điều kiện cần của deadlock | — |
| CK-2324-2 | 10 | [3](../cache/CK-2324-2.md#trang-3) | 6.2, 6.7 · Xét deadlock từ trạng thái giữ và yêu cầu tài nguyên | — |
| CK-2324-1 | 1 | [1](../cache/CK-2324-1.md#trang-1) | 6.1 · Điều kiện cần của deadlock | — |
| CK-2324-1 | 8 | [2](../cache/CK-2324-1.md#trang-2) | 6.4 · Tránh deadlock và trạng thái an toàn | — |
| CK-2324-1 | 18 | [3](../cache/CK-2324-1.md#trang-3) | 6.2 · Tính chất đồ thị cấp phát tài nguyên | — |
| CK-2324-1 | 19 | [3](../cache/CK-2324-1.md#trang-3) | 6.8 · Phục hồi bằng chấm dứt tiến trình | Đề hỏi phương án hiệu quả nhưng chưa nêu tiêu chí; kiểm trước khi chấm. |
| CK-2324-1 | 23 | [4](../cache/CK-2324-1.md#trang-4) | 6.7 · Tính chất đồ thị wait-for | — |
| CK-2223-2 | 5 | [2](../cache/CK-2223-2.md#trang-2) | 6.1–6.4 · Điều kiện deadlock và trạng thái an toàn | — |
| CK-2223-2 | 11 | [2](../cache/CK-2223-2.md#trang-2) | 6.5 · Chọn giải thuật tránh deadlock cho tài nguyên có nhiều thực thể | — |
| CK-2223-2 | 12 | [3](../cache/CK-2223-2.md#trang-3) | 6.5/6.7 · Phân tích cấp phát tài nguyên và câu hỏi deadlock | Bảng cho Max, không cho Request hiện tại; cần làm rõ giả định trước khi chấm |
| CK-2223-2 | 14 | [3](../cache/CK-2223-2.md#trang-3) | 6.2 · Đỉnh, cạnh và chu trình của đồ thị cấp phát tài nguyên | — |
| CK-2223-2 | 18 | [4](../cache/CK-2223-2.md#trang-4) | 6.3–6.7 · So sánh ngăn, tránh và phát hiện deadlock | — |
| CK-2223-1 | 4 | [1](../cache/CK-2223-1.md#trang-1) | 6.1–6.4 · Chu trình trong đồ thị và trạng thái an toàn | — |
| CK-2223-1 | 5 | [2](../cache/CK-2223-1.md#trang-2) | 6.2 · Nhận diện deadlock từ các quan hệ giữ và yêu cầu tài nguyên | — |
| CK-2223-1 | 7 | [2](../cache/CK-2223-1.md#trang-2) | 6.5 · Kiểm tra các chuỗi an toàn trong thuật toán Banker | Xem bảng Allocation, Max và Available |
| CK-2223-1 | 20 | [4](../cache/CK-2223-1.md#trang-4) | 6.7 · Phát hiện deadlock bằng đồ thị wait-for | — |
| CK-2223-1 | 22 | [4](../cache/CK-2223-1.md#trang-4) | 6.3–6.8 · Phân biệt ngăn, tránh và phục hồi deadlock | — |
| CK-2223-1 | 23 | [4](../cache/CK-2223-1.md#trang-4) | 6.3 · Nhận diện phương pháp phá điều kiện cần của deadlock | — |

## Phần tự luận · 4 câu hoặc ý

| Mã đề | Câu | Trang PDF | Mục hoặc chủ đề | Lưu ý |
|---|---|---|---|---|
| CK-2425-1 | 1b | [4](../cache/CK-2425-1.md#trang-4) | 6.4 · Quan hệ giữa trạng thái không an toàn và deadlock | Đúng/Sai. |
| CK-2324-2 | 1b | [3](../cache/CK-2324-2.md#trang-3) | 6.3–6.4 · Phân biệt ngăn và tránh deadlock | Đúng/Sai, đề in ở phần Tự luận. |
| CK-2324-2 | 2b | [4](../cache/CK-2324-2.md#trang-4) | 6.7 · Loại đồ thị dùng để phát hiện deadlock | Trả lời ngắn bằng tiếng Anh, tối đa hai từ theo đề. |
| CK-2324-1 | 1 | [4](../cache/CK-2324-1.md#trang-4) | 6.6 · Banker: kiểm một yêu cầu tài nguyên | Dùng bảng Allocation, Max và Available. |

## Câu từ đề chưa đủ · chưa tính vào tỷ trọng

CK-2526-1 (HK1 2025–2026) mới có phần tự luận, chép từ ảnh. CK-2324-1B là bản khác của đề HK1 2023–2024, chỉ ghi câu không có trong PDF.

| Mã đề | Câu | Bản chép | Mục hoặc chủ đề | Lưu ý |
|---|---|---|---|---|
| CK-2324-1B | 1 | [Câu 1](../cache/CK-2324-1B.md#câu-1) | 6.6 · Banker: kiểm một yêu cầu tài nguyên | 1đ. Cùng dạng CK-2324-1 câu 1, khác số liệu. |
| CK-2526-1 | 1a | [Câu 1](../cache/CK-2526-1.md#tự-luận-câu-1) | 6.2 · Loại đồ thị mô hình hóa việc sử dụng tài nguyên | Trả lời ngắn bằng tiếng Anh, tối đa hai từ theo đề. |
| CK-2526-1 | 2 | [Câu 2](../cache/CK-2526-1.md#tự-luận-câu-2) | 6.6 · Banker: kiểm một yêu cầu tài nguyên | 1.5đ. Dùng bảng Allocation, Max và Available. |

## Câu liên quan từ chương khác

Câu liên môn được tính ở chương chính.

| Mã đề | Câu | Trang PDF | Mục hoặc chủ đề | Lưu ý |
|---|---|---|---|---|
| CK-2425-1 | 12 | [3](../cache/CK-2425-1.md#trang-3) | 5.11 · Deadlock trong Dining Philosophers | Đề in hai nhãn D; kiểm PDF gốc và ghi rõ nếu chuẩn hóa nhãn. Liên hệ Ch6. |
| CK-2223-1 | 6 | [2](../cache/CK-2223-1.md#trang-2) | 5.11 · Đọc mã semaphore của bài toán các triết gia ăn tối | Xem hình mã nguồn trong PDF. Liên hệ Ch6. |
