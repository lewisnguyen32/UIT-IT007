# Toàn cảnh Chương 7 và Chương 8

Sơ đồ cấp bậc để biết mỗi khái niệm nằm ở đâu và nên dồn sức vào đâu. Bài chi tiết: [Chương 7](chuong-7/README.md), [Chương 8](chuong-8/README.md). Xem lại [toàn cảnh Chương 5 và 6](TOAN_CANH_CHUONG_5_6.md).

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

| | Chương 7: Quản lý bộ nhớ | Chương 8: Bộ nhớ ảo |
|---|---|---|
| Giả định | Nạp **toàn bộ** tiến trình rồi mới chạy | Chỉ nạp **một phần** cũng chạy được |
| Câu hỏi chính | Đặt tiến trình vào đâu, đổi địa chỉ thế nào? | Thiếu trang thì nạp trang nào, bỏ trang nào? |
| Điểm nối | Trang, khung, bảng trang | Dùng lại bảng trang, thêm lỗi trang |
| Bài tính | Placement, đổi địa chỉ, số bit, EAT | FIFO, OPT, LRU, working set |

## Chương 7: Quản lý bộ nhớ

```text
CHƯƠNG 7: QUẢN LÝ BỘ NHỚ
│
├── 7.1 Khái niệm cơ sở *
│   └── Input queue, bố cục tiến trình, yêu cầu quản lý bộ nhớ
│
├── 7.2 Các kiểu địa chỉ
│   ├── Vật lý = thực = tuyệt đối; luận lý = ảo         [3 đề] ★ [TỰ LUẬN 241]
│   │   └── Địa chỉ tương đối là một kiểu địa chỉ luận lý
│   ├── Thanh ghi tái định vị trong MMU *
│   └── Chuỗi compiler → linker → loader *
│
├── 7.3 Chuyển đổi địa chỉ
│   ├── Ba thời điểm kết gán: biên dịch, nạp, thực thi  [2 đề]
│   └── Dynamic linking / Dynamic loading               [2 đề] ★ [TỰ LUẬN 232]
│       └── Khác nhau ở thời điểm và hỗ trợ của HĐH (stub, chia sẻ mã)
│
├── 7.4 Mô hình quản lý bộ nhớ
│   ├── Phân mảnh nội / ngoại                           [4 đề, thầy] ★ [TỰ LUẬN 231, 232]
│   ├── Kết khối (compaction): chữa phân mảnh ngoại     [2 đề, thầy] ★ [TỰ LUẬN 232, 241]
│   ├── Phân vùng cố định                               [6 đề] ★ [TỰ LUẬN 251]
│   ├── Phân vùng động                                  [1 đề, thầy]
│   ├── First, Best, Next, Worst-fit                    [6 đề, thầy] ★ [TỰ LUẬN 222, 242]
│   ├── Tổ chức hàng đợi cho từng phân vùng *
│   └── Overlay, phân đoạn đơn giản *
│
├── 7.5 Phân trang
│   ├── Trang, khung, bảng trang; cấp phát không liên tục [2 đề, thầy] ★ [TỰ LUẬN 241]
│   │   └── Mỗi tiến trình có một bảng trang riêng
│   ├── Đổi địa chỉ hai chiều, dựng bảng trang          [4 đề, thầy] ★ [TỰ LUẬN 222, 242]
│   ├── Số bit, số mục, kích thước bảng trang           [4 đề, thầy] ★ [TỰ LUẬN 231]
│   ├── TLB và EAT                                      [4 đề, thầy] ★ [TỰ LUẬN 221]
│   ├── PTBR (vị trí), PTLR (kích thước)                [1 đề]
│   ├── Bit valid / invalid                             [1 đề, thầy] [TỰ LUẬN 231]
│   ├── Bảng trang nhiều cấp                            [thầy]
│   └── Bảng trang nghịch đảo, bit bảo vệ, chia sẻ trang *
│
└── 7.6 Hoán vị (swapping): swap out, swap in *
```

### Các câu tự luận đã ra ở Chương 7

| Mục | Đề hỏi gì | Dạng | Đề và câu |
|---|---|---|---|
| 7.2 | Tên kiểu địa chỉ theo định nghĩa | Thuật ngữ tiếng Anh | CK-2425-1B câu 2c |
| 7.3 | Dynamic linking: định nghĩa, lợi ích, so với dynamic loading | Giải thích | CK-2324-2 câu 3 (lần 1), CK-2324-2B câu 3 |
| 7.4 | Tên cơ chế theo đặc điểm phân vùng | Thuật ngữ tiếng Anh | CK-2526-1 câu 1b |
| 7.4 | Chọn vùng nhớ theo first, best, next, worst-fit | Bài tính | CK-2223-2 câu 1, CK-2425-2 câu 27 |
| 7.4 | Kết khối dùng để làm gì, chữa loại phân mảnh nào | Giải thích, Đúng/Sai | CK-2425-1 câu 3, CK-2324-2 câu 1c |
| 7.5 | Phân trang có phân mảnh không, loại nào | Giải thích | CK-2324-1 câu 3, CK-2324-1B câu 3 |
| 7.5 | Phân trang cấp phát liên tục hay không | Đúng/Sai | CK-2425-1 câu 1c |
| 7.5 | Dựng bảng trang, đổi địa chỉ thành số trang | Bài tính | CK-2223-2 câu 2, CK-2425-2 câu 28a |
| 7.5 | Số địa chỉ ảo, số bit của một mục có bit valid | Bài tính | CK-2324-1 câu 2 |
| 7.5 | Vai trò của TLB và lý do sử dụng | Giải thích | CK-2223-1 câu 2 |

### Các chiến lược chọn vùng trống

| Chiến lược | Chọn vùng nào? |
|---|---|
| First-fit | Vùng đủ chỗ đầu tiên, dò từ **đầu bộ nhớ** |
| Next-fit | Vùng đủ chỗ đầu tiên, dò từ **vị trí cấp phát gần nhất** |
| Best-fit | Vùng **nhỏ nhất** đủ chỗ |
| Worst-fit | Vùng **lớn nhất** |

- **Bẫy hay gặp:** đề cho vị trí con trỏ nhưng hỏi first-fit hoặc best-fit. Chỉ next-fit mới dùng con trỏ.
- **Phân vùng cố định:** tiến trình chiếm trọn cả vùng. **Phân vùng động:** phần dư thành vùng trống mới, phải cập nhật trước khi xét tiến trình sau.

### Phân mảnh

| Cơ chế | Phân mảnh nội | Phân mảnh ngoại |
|---|---|---|
| Phân vùng cố định | Có | Không phải vấn đề chính nêu trong slide |
| Phân vùng động | Không (cấp đúng dung lượng cần) | Có |
| Phân trang | Có, ở trang cuối | Không |

Kết khối chỉ chữa phân mảnh **ngoại**.

### Dynamic linking và Dynamic loading

| | Dynamic linking | Dynamic loading |
|---|---|---|
| Làm gì | Liên kết tới module ngoài (.dll, .so) | Nạp một thủ tục vào bộ nhớ |
| Thời điểm | Sau khi đã tạo load module, lúc thực thi | Khi thủ tục được gọi |
| Hỗ trợ của HĐH | **Cần**, để kiểm tra thủ tục đã nạp hay chia sẻ được chưa | Chủ yếu do người lập trình thiết kế, HĐH cung cấp thủ tục thư viện |
| Tiết kiệm nhờ đâu | Nhiều tiến trình **dùng chung** một bản module ngoài, nên tiết kiệm bộ nhớ và đĩa | Thủ tục không được gọi thì không chiếm chỗ trong bộ nhớ |

### Công thức cần nhớ

| Cần tính | Công thức |
|---|---|
| Số trang, độ dời | `p = ⌊A / kích thước trang⌋`, `d = A mod kích thước trang` |
| Địa chỉ vật lý | `f × kích thước trang + d` |
| Vật lý → luận lý | Tính `f` và `d`, tra ngược khung `f` chứa trang `p`, rồi `p × kích thước trang + d` |
| Số địa chỉ ảo | `số trang × kích thước trang` |
| Số bit địa chỉ luận lý | `⌈log₂(số trang)⌉ + log₂(kích thước trang)` |
| Số bit địa chỉ vật lý | `⌈log₂(số khung)⌉ + log₂(kích thước trang)` |
| Kích thước bảng trang một cấp | `số trang × kích thước một mục` |
| Số bit tối thiểu của một mục | `⌈log₂(số khung)⌉`, cộng thêm các bit phụ như valid |
| Phân mảnh nội | `số trang cấp × kích thước trang − kích thước tiến trình` |
| EAT có TLB, bảng một cấp | `EAT = (2 − α)x + ε` |
| Không có TLB, bảng `k` cấp | `(k + 1)x` |

`α`: hit ratio, `x`: một lần truy xuất bộ nhớ, `ε`: thời gian tìm trong TLB. Đề có thể cho EAT rồi hỏi ngược `ε`, `x` hoặc `α`.

`⌈ ⌉` là làm tròn lên, cần khi số trang hoặc số khung không phải lũy thừa của 2. Ví dụ 12 trang cần 4 bit.

Phép chia lấy số trang như trên áp dụng khi đơn vị địa chỉ là byte. Trang và khung đánh số từ 0, trừ khi đề nói khác.

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Trang / Khung | Phần của bộ nhớ luận lý / Phần của bộ nhớ vật lý |
| Số trang / Số khung | Quyết định số mục bảng trang / Quyết định số bit của chỉ số khung |
| PTBR / PTLR | Bảng nằm ở đâu / Bảng dài bao nhiêu |
| Kết gán lúc biên dịch / lúc nạp | Đổi địa chỉ thì biên dịch lại / Đổi địa chỉ nền thì nạp lại |
| Phân mảnh nội / ngoại | Thừa bên trong vùng đã cấp / Trống đủ nhưng rải rác |

## Chương 8: Bộ nhớ ảo

```text
CHƯƠNG 8: BỘ NHỚ ẢO
│
├── 8.1 Tổng quan
│   ├── Định nghĩa: chạy khi chưa nạp toàn bộ           [3 đề] ★ [TỰ LUẬN 232]
│   ├── Lợi ích: nhiều tiến trình hơn, lớn hơn RAM      [3 đề] ★
│   └── Swap space *
│
├── 8.2 Cài đặt bộ nhớ ảo
│   ├── Điều kiện: phần cứng hỗ trợ, HĐH chuyển trang   [2 đề]
│   ├── Hai kỹ thuật: demand paging, demand segmentation [1 đề]
│   ├── Demand paging: cần mới nạp                      [3 đề, thầy] ★
│   ├── Các bước xử lý lỗi trang (PFSR)                 [1 đề, thầy]
│   ├── Quy trình thay trang, tên gọi trang hy sinh     [1 đề, thầy] [TỰ LUẬN 251]
│   └── Chi tiết phân đoạn theo yêu cầu *
│
├── 8.3 Giải thuật thay trang                           [6 đề, thầy] ★ [TỰ LUẬN 221, 241, 242]
│   ├── Mục tiêu: ít lỗi trang nhất                     [1 đề]
│   ├── FIFO: bỏ trang nạp sớm nhất                     ★ [TỰ LUẬN 221]
│   ├── OPT: bỏ trang lâu dùng lại nhất trong tương lai ★ [TỰ LUẬN 221, 241, 242]
│   ├── LRU: bỏ trang lâu chưa dùng nhất                ★ [TỰ LUẬN 241, 242]
│   └── Nghịch lý Belady                                [1 đề, thầy]
│
├── 8.4 Cấp phát khung trang
│   ├── Ít khung: nhiều lỗi trang; nhiều: giảm đa chương [1 đề]
│   ├── Tĩnh / động theo tỷ lệ lỗi trang                [1 đề, thầy]
│   ├── Bằng nhau, theo tỷ lệ kích thước                [thầy]
│   └── Theo độ ưu tiên *
│
└── 8.5 Thrashing
    ├── Thrashing: trang bị chuyển vào/ra liên tục      [2 đề, thầy] ★ [TỰ LUẬN 232, 241]
    │   └── Xuất hiện khi tổng kích thước locality > bộ nhớ
    ├── Locality: nhóm trang dùng gần nhau              [3 đề, thầy] ★
    └── Working set: WS, WSS, cửa sổ Δ                  [3 đề, thầy] ★ [TỰ LUẬN 241]
```

### Các câu tự luận đã ra ở Chương 8

| Mục | Đề hỏi gì | Dạng | Đề và câu |
|---|---|---|---|
| 8.1 | Tên kỹ thuật chạy tiến trình chưa nạp toàn bộ | Thuật ngữ tiếng Anh | CK-2324-2 câu 2a |
| 8.2 | Tên trang bị chọn khi hết khung trống | Thuật ngữ tiếng Anh | CK-2526-1 câu 1c |
| 8.3 | FIFO: trang bị thay | Bài tính | CK-2223-1 câu 1a |
| 8.3 | OPT: trang hy sinh, kẻ bảng đếm lỗi | Bài tính | CK-2223-1 câu 1b, CK-2425-1 câu 4a, CK-2425-2 câu 28c |
| 8.3 | LRU: kẻ bảng đếm lỗi, trang hy sinh nhiều nhất | Bài tính | CK-2425-1 câu 4b, CK-2425-2 câu 28b |
| 8.5 | Khi nào xuất hiện thrashing | Đúng/Sai | CK-2324-2 câu 1a |
| 8.5 | Tên hiện tượng trang vào/ra liên tục | Thuật ngữ tiếng Anh | CK-2425-1 câu 2b |
| 8.5 | Working set và mức độ đa chương | Đúng/Sai | CK-2425-1 câu 1d |

### Ba giải thuật thay trang

| | FIFO | OPT | LRU |
|---|---|---|---|
| Nhìn vào | Lúc **nạp** | **Tương lai** | **Quá khứ** |
| Trang bị bỏ | Nạp sớm nhất | Lâu nữa mới dùng, hoặc không dùng nữa | Lần dùng gần nhất đã lâu nhất |
| Khi hit | Không đổi thứ tự | Không đổi | Cập nhật lần dùng cuối |
| Belady | Có thể gặp | Không | Không |
| Ghi chú | Dễ cài | Không cài được trong thực tế, dùng để so sánh | Cần phần cứng hỗ trợ |

**Cách làm bài:**
1. Khung ban đầu trống thì các lần nạp đầu **cũng là lỗi trang**.
2. Chỉ chọn trang hy sinh khi hết khung trống.
3. Đọc kỹ câu hỏi: hỏi trang hy sinh, tổng số lỗi, hay số lỗi **trước** một thời điểm.

### Các bước xử lý lỗi trang (PFSR)

1. Chuyển tiến trình sang **blocked**.
2. Yêu cầu đọc trang từ đĩa vào khung trống. Trong lúc chờ, CPU chạy tiến trình khác. Hết khung trống thì chọn trang hy sinh trước.
3. Đọc xong, đĩa gây ngắt. HĐH cập nhật bảng trang và chuyển tiến trình sang **ready**.

### Cấp phát khung và thrashing

| Cần tính hoặc xét | Cách làm |
|---|---|
| Cấp phát theo tỷ lệ | `aᵢ = (sᵢ / S) × m` |
| `WS(t)` | Tập các trang **khác nhau** trong Δ lần tham chiếu gần nhất |
| `WSS` | Số trang trong `WS` |
| Có thrashing không? | `D = Σ WSSᵢ`. Nếu `D > m` thì có, cần tạm dừng một tiến trình |
| Cấp phát động | Lỗi trang nhiều thì cấp thêm khung, ít thì bớt khung |

`m`: số khung có thể cấp, `sᵢ`: kích thước tiến trình, `S`: tổng kích thước.

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Demand paging / Dynamic loading | Nạp **trang** khi cần / Nạp **thủ tục** khi được gọi |
| Locality / Working set | Nhóm trang chương trình đang dùng / Tập trang trong cửa sổ Δ để xấp xỉ locality |
| Δ / WSS | Số **lần tham chiếu** / Số **trang khác nhau** |
| TLB miss / Page fault | Không có trong TLB / Trang chưa có trong RAM |
| Lỗi trang / Lần thay trang | Tính cả lần nạp vào khung trống / Chỉ tính khi phải bỏ một trang |
| Cấp phát tĩnh / bằng nhau | Số khung không đổi khi chạy / Mỗi tiến trình được số khung như nhau |

## Nguồn

- W09 cho Chương 7; W10 cho Chương 8. Slide cụ thể của từng mục nằm trong bài chi tiết.
- Số đề đếm từ [chỉ mục câu theo chương](<../Cuối Kỳ/Đề thi/theo-chuong/README.md>), 5 PDF đề và phần tự luận của HK2 2024–2025, HK1 2025–2026. Mỗi đề tính một lần cho mỗi ý, dù có nhiều câu. Hai bản của cùng một đề (HK1 và HK2 2023–2024, HK1 2024–2025) tính là một đề.
- Ý OPT và LRU không gặp Belady dựa trên bài ôn của thầy và kiến thức bổ sung, xem [bài 8.3](chuong-8/8.3-giai-thuat-thay-trang.md).
