# Tự luận ôn tập Week 06–10 (thầy gửi)

[PDF gốc](../Tu_luan_On_tap_HDH_Week06-10.pdf), 17 trang, 25 câu, mỗi tuần 5 câu. Mã dẫn nguồn **TL-W06-10**. SHA-256 `1bd4bd6471ea166514a303de4180c1d6b1a57eb41353e46697651cf5535de708`.

- **Phần A, câu hỏi:** trang 1–8, [bản chữ câu hỏi](cache/TL-W06-10-cau-hoi.md).
- **Phần B, gợi ý giải:** trang 9–17, [bản chữ gợi ý](cache/TL-W06-10-goi-y.md). Chỉ mở khi chữa, sau khi người dùng đã trả lời.
- Đồ thị đề bài câu 7.1 (trang 3) và 8.1 (trang 5) phải xem trong PDF gốc. Hình câu 8.2 ở trang 12 là lời giải, chỉ mở khi chữa.
- Số câu theo **tuần** của thầy, không theo mục LMS. Câu 6.x là W06 thuộc Ch5, 8.x là W08 thuộc Ch6, 10.x là W10 thuộc Ch8.

| Câu | Trang A / B | Nội dung | Mục LMS |
|---|---|---|---|
| 6.1 | 2 / 9 | Race condition trên `balance`, các giá trị cuối có thể có | 5.1, 5.6 |
| 6.2 | 2 / 9 | Giải pháp dùng mảng `flag`, xét ba yêu cầu | 5.4 |
| 6.3 | 2 / 9 | Peterson, bảng theo dõi, đổi thứ tự lệnh | 5.4, 5.5 |
| 6.4 | 2 / 10 | Điền `test_and_set`, `compare_and_swap` | 5.5 |
| 6.5 | 3 / 10 | Xác định vùng tranh chấp, đặt mutex | 5.2–5.3, 5.6 |
| 7.1 | 3 / 10 | Semaphore theo đồ thị thứ tự | 5.7.3–5.7.4 |
| 7.2 | 3–4 / 10 | Semaphore cho ràng buộc `sells ≤ products ≤ sells + 10` | 5.7.3–5.7.4 |
| 7.3 | 4 / 10–11 | Bounded buffer, đổi thứ tự `wait`/`signal` | 5.9 |
| 7.4 | 4 / 11 | Readers–Writers, ai chờ ở semaphore nào | 5.10 |
| 7.5 | 4–5 / 11 | Dining Philosophers, semaphore `room`, bất đối xứng | 5.11, 6.1 |
| 8.1 | 5 / 11 | RAG có chu trình, nhiều thực thể | 6.2 |
| 8.2 | 5 / 12 | RAG sang wait-for graph, phục hồi | 6.2, 6.7, 6.8 |
| 8.3 | 6 / 12–13 | Banker, chuỗi an toàn, yêu cầu cấp phát | 6.5, 6.6 |
| 8.4 | 6 / 13 | Phát hiện deadlock, so `Request` với `Need` | 6.7, 6.8 |
| 8.5 | 6 / 13 | Tìm `Available` tối thiểu để an toàn | 6.5 |
| 9.1 | 7 / 14 | First/Best/Next/Worst-fit, phân mảnh ngoại | 7.4 |
| 9.2 | 7 / 14 | Đổi địa chỉ luận lý và vật lý, hai chiều | 7.5 |
| 9.3 | 7 / 14 | Số bit địa chỉ, kích thước bảng trang, phân mảnh nội | 7.5 |
| 9.4 | 7 / 14 | EAT, hit ratio tối thiểu | 7.5 |
| 9.5 | 7 / 15 | Bảng trang hai cấp | 7.5 |
| 10.1 | 8 / 15 | Demand paging, các bước xử lý lỗi trang | 8.2 |
| 10.2 | 8 / 15–16 | FIFO, LRU, OPT | 8.3 |
| 10.3 | 8 / 16 | Nghịch lý Belady | 8.3 |
| 10.4 | 8 / 16–17 | Working set, thrashing | 8.5 |
| 10.5 | 8 / 17 | Địa chỉ → chuỗi tham chiếu → LRU, cấp phát khung | 8.2–8.5 |

**Kiểm đáp án (29/12/2026):** đã tính lại bằng script các kết quả số ở câu 6.1, 8.3–8.5, 9.1–9.5, 10.1–10.5, khớp Phần B. Các câu còn lại đã đọc soát và rà độc lập, có các điểm cần chú ý khi chữa ở dưới.

## Ghi chú khi chữa (có lộ đáp án)

- **6.2a:** kết luận về bounded waiting của Phần B theo định nghĩa thời gian chờ (W06 slide 21, 25). Nếu đếm số lượt bị vượt thì lỗi chính của phiên bản 1 là deadlock.
- **6.2b:** Phần B chỉ nêu mutual exclusion. Phiên bản 2 còn không bảo đảm bounded waiting: `Pi` có thể ra rồi vào lại nhiều lần, còn `Pj` lần nào cũng kiểm tra đúng lúc `flag[i]` đang `true`.
- **7.2b:** tổng `s1 + s2` bằng 10 khi không có thao tác dở dang, đúng giả thiết của đề. Giữa `wait(s2)` và `signal(s1)` tổng là 9.

## Lý thuyết bổ sung theo bài ôn

Các bài dưới đây giảng đúng nội dung được hỏi, nên có thể lộ đáp án của câu tương ứng.

- **6.2:** [mảng `flag` và thứ tự hai lệnh đầu](../../output/chuong-5/5.04-giai-phap-phan-mem.md).
- **6.4:** [`test_and_set` và `compare_and_swap`](../../output/chuong-5/5.05-giai-phap-phan-cung.md).
- **7.2:** [semaphore cho ràng buộc hai phía](../../output/chuong-5/5.07.3-5.07.4-ung-dung-semaphores.md), ví dụ dùng `K = 5`.
- **9.5c–d:** [dung lượng bảng trang hai cấp và số lần truy cập bộ nhớ](../../output/chuong-7/7.5-co-che-phan-trang.md), ví dụ dùng 20 MB.
- **10.3b:** [vì sao LRU không gặp nghịch lý Belady](../../output/chuong-8/8.3-giai-thuat-thay-trang.md).
