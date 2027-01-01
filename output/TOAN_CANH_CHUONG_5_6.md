# Toàn cảnh Chương 5 và Chương 6

Sơ đồ cấp bậc để biết mỗi khái niệm nằm ở đâu và nên dồn sức vào đâu. Bài chi tiết: [Chương 5](chuong-5/README.md), [Chương 6](chuong-6/README.md). Xem tiếp [toàn cảnh Chương 7 và 8](TOAN_CANH_CHUONG_7_8.md).

## Ký hiệu

| Ký hiệu | Nghĩa |
|---|---|
| ★ | **Trọng tâm.** Có trong ít nhất 3 đề cũ, hoặc 2 đề cũ và bài ôn của thầy, hoặc từng là câu tự luận từ 1 điểm và còn được hỏi ở một nguồn khác. |
| Không dấu | Cần biết. Có trong đề cũ hoặc bài ôn của thầy nhưng ít hơn. |
| `*` | Đọc thêm. Có trong slide, nhưng chưa thấy câu nào hỏi tới trong các đề cũ và bài ôn của thầy, hoặc bạn đã nói không học. |
| `[n đề]` | Số đề có hỏi, trên 7 đề cuối kỳ 2022–2026. Đề HK2 2024–2025 và HK1 2025–2026 mới có phần tự luận. |
| `[thầy]` | Có trong [25 câu tự luận thầy gửi](<../Cuối Kỳ/Đề thi/tu-luan-on-tap-W06-10.md>). |
| `[TỰ LUẬN 232, 242]` | Từng được hỏi trực tiếp ở **phần tự luận** của các đề đó. Hai số đầu là năm bắt đầu, số cuối là học kỳ: `232` là HK2 2023–2024, ứng với mã đề CK-2324-2. Ý không có nhãn này chưa gặp ở phần tự luận của các đề đang có. |

Dấu `*` dựa trên đề cũ, **không phải lời hứa là đề mới sẽ không hỏi**.

## Hai chương nối với nhau thế nào?

| | Chương 5: Đồng bộ | Chương 6: Deadlock |
|---|---|---|
| Câu hỏi chính | Làm sao để nhiều tiến trình dùng chung dữ liệu mà không sai? | Các tiến trình chờ nhau mãi thì xử lý thế nào? |
| Đối tượng | Dữ liệu dùng chung | Tài nguyên |
| Công cụ | Peterson, lệnh phần cứng, mutex, semaphore, monitor | RAG, wait-for graph, Banker |
| Điểm nối | Dùng `wait` sai thứ tự có thể gây deadlock | Dining Philosophers là ví dụ có đủ bốn điều kiện |

## Chương 5: Đồng bộ tiến trình

```text
CHƯƠNG 5: ĐỒNG BỘ TIẾN TRÌNH
│
├── 5.1 Race condition                                  [1 đề, thầy]
│   ├── Kết quả phụ thuộc thứ tự truy cập dữ liệu chung
│   └── count++ = load → tăng → store, có thể bị chen giữa
│
├── 5.2–5.3 Vùng tranh chấp (critical section)
│   ├── Bốn phần: entry → critical → exit → remainder   [1 đề, thầy]
│   ├── Ba yêu cầu của lời giải                         [3 đề, thầy] ★
│   │   ├── Mutual exclusion: mỗi lúc một tiến trình trong CS
│   │   ├── Progress: người ở ngoài CS không cản người muốn vào
│   │   └── Bounded waiting: chờ có giới hạn, không bị đói
│   └── Phân loại giải pháp                             [4 đề] ★ [TỰ LUẬN 232, 241]
│       ├── Theo phần cứng: phần mềm / phần cứng
│       └── Theo HĐH: busy waiting / sleep & wakeup
│
├── 5.4 Giải pháp phần mềm
│   ├── Cấm ngắt: chỉ tác dụng trên CPU đó              [2 đề] [TỰ LUẬN 232]
│   ├── Giải pháp 1: biến turn *
│   ├── Giải pháp 2: mảng flag, có thể deadlock         [thầy]
│   └── Peterson: flag + turn, đạt cả ba yêu cầu        [4 đề, thầy] ★ [TỰ LUẬN 241]
│       └── Sai trên máy hiện đại do đổi thứ tự lệnh
│
├── 5.5 Hỗ trợ phần cứng
│   ├── Mô hình bộ nhớ mạnh / yếu, memory barrier       [3 đề, thầy] ★
│   ├── test_and_set                                    [1 đề, thầy]
│   ├── compare_and_swap                                [thầy]
│   └── Biến đơn nguyên (atomic variable) *
│
├── 5.6 Mutex lock
│   ├── acquire → CS → release, phải đơn nguyên         [1 đề, thầy]
│   ├── Hai kiểu chờ: busy waiting / block–wakeup       [2 đề]
│   ├── 5.6.1 Spinlock trên hệ đơn và đa bộ xử lý        [1 đề] [TỰ LUẬN 251]
│   └── Đọc mã block–wakeup; khai báo, khởi tạo, hủy khóa *
│
├── 5.7 Semaphore
│   ├── wait, signal, giá trị, hàng đợi, hai loại       [6 đề, thầy] ★
│   ├── Ép thứ tự thực thi (khởi tạo 0)                 [2 đề, thầy] ★ [TỰ LUẬN 232, 242]
│   ├── Loại trừ tương hỗ (khởi tạo 1), như mutex       [3 đề, thầy] ★
│   ├── Giữ điều kiện, ví dụ sells ≤ products           [thầy]
│   └── Sai thứ tự hoặc giá trị đầu → chạy sai, deadlock [1 đề, thầy]
│
├── 5.8 Monitor
│   ├── Biến nội bộ, thủ tục; mỗi lúc một tiến trình    [1 đề]
│   ├── Biến điều kiện: x.wait(), x.signal()            [3 đề] ★
│   └── Urgent queue, mẫu dùng biến done *
│
├── 5.A Liveness
│   ├── Liveness: tiến trình thực sự tiến triển         [1 đề] [TỰ LUẬN 241]
│   ├── Starvation: chờ mãi trong khi bên khác vẫn chạy [2 đề, thầy] ★
│   └── Priority inversion, priority inheritance *
│
├── 5.9 Bounded Buffer
│   ├── empty = n, full = 0, mutex = 1                  [2 đề, thầy] ★
│   └── Lỗi hay gặp: quên mutex, dùng while/if          [1 đề]
│
├── 5.10 Readers–Writers
│   ├── Ưu tiên Reader: rw_mutex, mutex, read_count     [2 đề, thầy] ★
│   └── Ưu tiên Writer *
│
└── 5.11 Dining Philosophers
    ├── Cầm đũa trái rồi phải → có thể deadlock         [2 đề, thầy] ★
    ├── Ba cách tránh deadlock                          [2 đề, thầy] ★
    │   └── Tối đa 4 người; chỉ cầm khi đủ hai; bất đối xứng
    └── Lời giải bằng monitor *
```

### Các câu tự luận đã ra ở Chương 5

| Mục | Đề hỏi gì | Dạng | Đề và câu |
|---|---|---|---|
| 5.4 | Peterson là giải pháp phần cứng hay phần mềm | Đúng/Sai | CK-2425-1 câu 1a |
| 5.4 | Giải pháp dựa trên ngắt có cần phần cứng không | Đúng/Sai | CK-2324-2 câu 1d |
| 5.6.1 | Vì sao spinlock kém phù hợp trên hệ đơn bộ xử lý và thường dùng trên hệ nhiều bộ xử lý | Giải thích ngắn (1 điểm) | [CK-2526-1 câu 3](<../Cuối Kỳ/Đề thi/cache/CK-2526-1.md#tự-luận-câu-3>) |
| 5.7 | Đặt `wait`, `signal` để ép thứ tự chạy | Điền mã | CK-2324-2 câu 3 (lần 2), CK-2425-2 câu 26 |
| 5.A | Tên yêu cầu bảo đảm tiến trình thực sự chạy | Thuật ngữ tiếng Anh | CK-2425-1 câu 2a |

**Về Giải pháp 1 (`turn`):** đánh `*` vì chưa thấy đề hay bài ôn của thầy hỏi. Vẫn nên hiểu ý tưởng, vì Peterson dùng lại biến này.

### Giải pháp nào đạt yêu cầu nào?

| Giải pháp | Mutual exclusion | Progress | Bounded waiting |
|---|---|---|---|
| `turn` * | Có | Không | Không |
| `flag[]` | Có | Không | Không |
| Peterson | Có | Có | Có |
| Khóa `test_and_set`, `compare_and_swap` cơ bản | Có | Có | Không |

Kết luận về bounded waiting của `turn` và `flag[]` theo cách trình bày trong slide.

### Phân loại giải pháp

| Theo HĐH | Đặc điểm | Ví dụ |
|---|---|---|
| Busy waiting | Lặp kiểm tra điều kiện, không cần HĐH hỗ trợ | Peterson, Bakery, `test_and_set`, cấm ngắt |
| Sleep & wakeup | HĐH cho ngủ rồi đánh thức | Semaphore, monitor, critical region |

| Theo phần cứng | Ví dụ |
|---|---|
| Phần mềm | Peterson, Bakery, Dekker |
| Phần cứng | `test_and_set`, `compare_and_swap`, cấm ngắt |

- **Mutex** có thể cài theo cả hai kiểu chờ. CK-2324-2 câu 5 xếp mutex vào nhóm **cần** HĐH hỗ trợ.
- **Cấm ngắt** không cần HĐH hỗ trợ nên xếp cùng nhóm với busy waiting, dù nó không lặp kiểm tra điều kiện. LMS đặt nó ở mục 5.4, nhưng nó cần phần cứng hỗ trợ.

### Đọc giá trị semaphore

| Giá trị S (bản có hàng đợi) | Ý nghĩa |
|---|---|
| S > 0 | Còn S lần `wait` không bị chặn |
| S = 0 | Hết lượt, `wait` tiếp theo bị chặn |
| S = −k | Có **k** tiến trình đang chờ |

`wait` giảm 1 rồi chặn nếu kết quả **âm**. `signal` tăng 1 và đánh thức nếu có người chờ.

**Bẫy trước và sau khi giảm:** **trước** khi giảm, S ≤ 0 thì phải chờ. **Sau** khi giảm, S < 0 mới bị chặn, còn S = 0 vẫn được đi tiếp.

### Ba bài toán kinh điển

| Bài toán | Semaphore và giá trị đầu | Điểm hay bị hỏi |
|---|---|---|
| Bounded Buffer | `empty = n`, `full = 0`, `mutex = 1` | `wait(empty)` hoặc `wait(full)` phải đứng **trước** `wait(mutex)` |
| Readers–Writers | `rw_mutex = 1`, `mutex = 1`, `read_count = 0` | Writer đang ghi, n Reader chờ: 1 ở `rw_mutex`, n − 1 ở `mutex` |
| Dining Philosophers | `chopstick[5]`, đều bằng 1 | Tránh được deadlock vẫn có thể còn starvation |

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Progress / Bounded waiting | CS trống thì có ai vào được không / Riêng tôi phải chờ tối đa bao lâu |
| Race condition / Critical section | Hiện tượng sai / Đoạn mã cần bảo vệ |
| Memory model / Memory barrier | Quy định cách thấy thay đổi bộ nhớ / Chỉ thị buộc thay đổi phải hiện ra cho CPU khác |
| `wait` / `signal` | Xin dùng tài nguyên / Trả tài nguyên |
| `signal` của semaphore / của biến điều kiện | Luôn tăng giá trị / Không ai chờ thì không có tác dụng |
| `mutex` / `rw_mutex` | Bảo vệ `read_count` / Ngăn Writer với Writer và với nhóm Reader |
| Deadlock / Starvation | Cả nhóm kẹt vì chờ nhau / Một tiến trình chờ mãi, hệ thống vẫn phục vụ bên khác |
| Liveness / Deadlock | Yêu cầu tiến trình phải tiến triển / Một cách vi phạm yêu cầu đó |

## Chương 6: Deadlock

```text
CHƯƠNG 6: DEADLOCK
│
├── 6.1 Vấn đề deadlock
│   ├── Định nghĩa: chờ sự kiện không bao giờ xảy ra    [2 đề]
│   ├── Trì hoãn vô hạn định *
│   └── Bốn điều kiện cần, phải có đủ cả bốn            [3 đề, thầy] ★
│       ├── Mutual exclusion: tài nguyên không chia sẻ
│       ├── Hold and wait: đang giữ mà còn chờ thêm
│       ├── No preemption: không bị lấy lại cưỡng bức
│       └── Circular wait: chờ thành vòng
│
├── 6.2 Đồ thị cấp phát tài nguyên (RAG)                [6 đề, thầy] ★ [TỰ LUẬN 251]
│   ├── Đỉnh: tiến trình, loại tài nguyên
│   ├── Cạnh yêu cầu P → R, cạnh cấp phát R → P
│   ├── Quan hệ giữa chu trình và deadlock
│   └── Chu kỳ yêu cầu → sử dụng → hoàn trả *
│
├── CÁC CÁCH XỬ LÝ: phân biệt ngăn / tránh / phục hồi   [4 đề] ★ [TỰ LUẬN 232]
│   │
│   ├── 6.3 Ngăn (prevention): phá một trong bốn điều kiện
│   │   ├── Xin tất cả một lần; xin theo thứ tự tăng    [2 đề]
│   │   └── Phá mutual exclusion, trả hết rồi mới xin, thu hồi *
│   │
│   ├── Tránh (avoidance): không để vào trạng thái unsafe
│   │   ├── 6.4 Trạng thái safe / unsafe                [4 đề, thầy] ★ [TỰ LUẬN 241]
│   │   ├── Chọn giải thuật theo số thực thể            [1 đề]
│   │   │   ├── Một thực thể: giải thuật RAG
│   │   │   ├── Nhiều thực thể: Banker
│   │   │   └── Cách vẽ cạnh khai báo (claim edge) *
│   │   ├── 6.5 Banker: tìm chuỗi an toàn               [5 đề, thầy] ★
│   │   └── 6.6 Banker: xét một yêu cầu cấp phát        [3 đề, thầy] ★ [TỰ LUẬN 231, 251]
│   │
│   ├── 6.7 Phát hiện (detection)
│   │   ├── Một thực thể: wait-for graph                [4 đề, thầy] ★ [TỰ LUẬN 232]
│   │   └── Nhiều thực thể: Available, Allocation, Request [2 đề, thầy] ★
│   │
│   ├── 6.8 Phục hồi (recovery)
│   │   ├── Chấm dứt lần lượt từng tiến trình           [2 đề, thầy] ★
│   │   ├── Tiêu chí chọn nạn nhân                      [thầy]
│   │   └── Thu hồi tài nguyên, rollback *
│   │
│   └── Bỏ qua deadlock *
```

### Các câu tự luận đã ra ở Chương 6

| Mục | Đề hỏi gì | Dạng | Đề và câu |
|---|---|---|---|
| 6.2 | Tên đồ thị mô hình hóa việc dùng tài nguyên | Thuật ngữ tiếng Anh | CK-2526-1 câu 1a |
| 6.3–6.4 | Phân biệt ngăn và tránh deadlock | Đúng/Sai | CK-2324-2 câu 1b |
| 6.4 | Unsafe có chắc chắn là deadlock không | Đúng/Sai | CK-2425-1 câu 1b |
| 6.6 | Có cấp phát theo yêu cầu không, vì sao | Bài tính | CK-2324-1 câu 1, CK-2324-1B câu 1, CK-2526-1 câu 2 |
| 6.7 | Tên đồ thị dùng để phát hiện deadlock | Thuật ngữ tiếng Anh | CK-2324-2 câu 2b |

Bài tính 6.6 có thể phải tìm chuỗi an toàn, nên cần luyện cả 6.5.

### Chu trình có nghĩa là deadlock không?

| Đồ thị | Kết luận |
|---|---|
| RAG không có chu trình | Không deadlock |
| RAG có chu trình, mỗi loại **một** thực thể | Có deadlock |
| RAG có chu trình, có loại **nhiều** thực thể | **Có thể** có deadlock |
| Wait-for graph có chu trình | Có deadlock (chỉ dùng khi mỗi loại một thực thể) |

### Ngăn, tránh, phát hiện

| | Ngăn | Tránh | Phát hiện và phục hồi |
|---|---|---|---|
| Ý chính | Phá một điều kiện cần | Giữ hệ thống ở trạng thái safe | Để xảy ra rồi xử lý |
| Cần biết trước | Quy tắc xin tài nguyên | Nhu cầu **tối đa** của mỗi tiến trình | Yêu cầu hiện tại |
| Dấu hiệu nhận ra | “Xin theo thứ tự”, “xin một lần” | “Chuỗi an toàn”, Banker | Wait-for graph, chấm dứt tiến trình |

### Ba phép kiểm bằng bảng

| Phép kiểm | So sánh | Kết luận |
|---|---|---|
| Chuỗi an toàn | `Need ≤ Work`, với `Need = Max − Allocation` | Chọn được hết: safe |
| Xét yêu cầu | `Request ≤ Need` → `Request ≤ Available` → cấp thử, tìm chuỗi an toàn | Còn safe mới cấp |
| Phát hiện deadlock | Bỏ qua tiến trình có `Allocation = 0`, rồi xét `Request ≤ Work` | Tiến trình còn sót lại bị deadlock |

Sau mỗi bước chọn được `Pi`: `Work = Work + Allocation[i]`.

**Kiểm một chuỗi trong trắc nghiệm:** chạy đúng thứ tự đề cho, gặp tiến trình có một cột `Need > Work` thì loại ngay chuỗi đó.

### Độ phức tạp

| Giải thuật | Thời gian | Ký hiệu |
|---|---|---|
| Tìm chu trình trong wait-for graph | `O(n²)` | n: số đỉnh |
| Phát hiện deadlock, nhiều thực thể | `O(m·n²)` | n: số tiến trình, m: số loại tài nguyên |

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Unsafe / Deadlock | Có thể dẫn tới deadlock / Đã bị kẹt |
| Ngăn / Tránh | Phá điều kiện cần / Kiểm trạng thái trước khi cấp |
| `Need` / `Request` | Tối đa còn có thể xin / Đang xin lúc này |
| Cạnh yêu cầu / Cạnh cấp phát | P → R / R → P |
| RAG / Wait-for graph | Đỉnh gồm tiến trình và tài nguyên / Đỉnh chỉ gồm tiến trình |

## Có trong đề cũ nhưng slide không giảng kỹ

| Nội dung | Đề | Cần nhớ |
|---|---|---|
| Mã `test_and_set`, `compare_and_swap` | CK-2223-2 câu 8, thầy câu 6.4 | Slide chỉ nêu tên và giao tự nghiên cứu. Xem [bài 5.5](chuong-5/5.05-giai-phap-phan-cung.md). |
| Giải thuật Bakery | CK-2223-2 câu 7 | Slide chỉ nêu tên. Là giải pháp phần mềm, busy waiting như Peterson. |
| Critical region: `region v when B do S` | CK-2223-2 câu 6, CK-2223-1 câu 12 | Slide không có. Khi `B` đúng thì `S` được chạy, và trong lúc đó không tiến trình nào khác truy cập `v`. Thuộc nhóm sleep & wakeup. |

## Nguồn

- W06, W07 cho Chương 5; W08 cho Chương 6. Slide cụ thể của từng mục nằm trong bài chi tiết.
- Số đề đếm từ [chỉ mục câu theo chương](<../Cuối Kỳ/Đề thi/theo-chuong/README.md>), 5 PDF đề và phần tự luận của HK2 2024–2025, HK1 2025–2026. Mỗi đề tính một lần cho mỗi ý, dù có nhiều câu. Hai bản của cùng một đề (HK1 và HK2 2023–2024, HK1 2024–2025) tính là một đề.
- Phần giải thích critical region là bổ sung ngoài slide.
