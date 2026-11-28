# Chương 5 — Đồng bộ tiến trình

Nguồn [W06, 67 slide](<../../Cuối Kỳ/Lý thuyết/pdf/W06.md>) và [W07, 72 slide](<../../Cuối Kỳ/Lý thuyết/pdf/W07.md>). Số slide tính theo thứ tự trình chiếu từ 1. Mỗi mục có thuật ngữ tiếng Anh, dấu hiệu nhận biết, điểm dễ nhầm và vị trí cần xem trong nguồn.

## Phần 01 — Vấn đề tranh chấp

[Ảnh LMS phần 01](../../memory/anh-cau-truc/chuong-5-phan-1.png).

| Mục LMS | Bài ôn | Nguồn |
|---|---|---|
| 5.1 | [Race Condition](5.01-race-condition.md) | W06 slide 4–16 |
| 5.2–5.3 | [Vấn đề vùng tranh chấp](5.02-5.03-vung-tranh-chap.md) | W06 slide 17–28 |
| 5.4 | [Các giải pháp dựa trên ngắt (giải pháp phần mềm)](5.04-giai-phap-phan-mem.md) | W06 slide 29–51 |
| 5.5 | [Các giải pháp phần cứng](5.05-giai-phap-phan-cung.md) | W06 slide 52–56 |

## Phần 02 — Các công cụ đồng bộ từ hệ điều hành

[Ảnh LMS phần 02](../../memory/anh-cau-truc/chuong-5-phan-2.png).

| Mục LMS | Bài ôn | Nguồn |
|---|---|---|
| 5.6 | [Mutex Locks](5.06-mutex-locks.md) | W06 slide 57–65 |
| 5.7.1–5.7.2 | [Semaphores](5.07.1-5.07.2-semaphores.md) | W07 slide 4–17 |
| 5.7.3–5.7.4 | [Ứng dụng của semaphores](5.07.3-5.07.4-ung-dung-semaphores.md) | W07 slide 18–26, liên hệ 27–32 |
| 5.8 | [Monitors](5.08-monitors.md) | W07 slide 33–40 |
| 5.A | [Liveness](5.A-liveness.md) | W07 slide 41–43, mục 5.9 trong PPTX |

## Phần 03 — Các bài toán đồng bộ kinh điển

[Ảnh LMS phần 03](../../memory/anh-cau-truc/chuong-5-phan-3.png).

| Mục LMS | Bài ôn | Nguồn |
|---|---|---|
| 5.9 | [Bài toán Bounded Buffer](5.09-bounded-buffer.md) | W07 slide 44–53, mục 5.10 trong PPTX |
| 5.10 | [Bài toán Readers - Writers](5.10-readers-writers.md) | W07 slide 54–60, mục 5.11 trong PPTX |
| 5.11 | [Bài toán Dining Philosophers](5.11-dining-philosophers.md) | W07 slide 61–70, mục 5.12 trong PPTX |

W06 slide 56 chỉ giao tự nghiên cứu `test_and_set`, `compare_and_swap` và biến đơn nguyên. Bài 5.5 ghi nhận các tên và chỗ liên hệ trong W06, còn chi tiết thực hiện chờ nguồn bổ sung.
