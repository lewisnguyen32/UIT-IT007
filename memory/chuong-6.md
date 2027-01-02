# Chương 6 — Deadlock

## 6.5 Giải thuật Banker

- Đã giảng cách kiểm tra an toàn trên bảng W08 slide 43–44, từ tính `Need` và `Available` đến cập nhật `Work` và tìm chuỗi an toàn. Người dùng xác nhận “tôi biết làm rồi”.

## 6.6 Giải thuật yêu cầu tài nguyên

- W08 slide 49, P4 xin `(3,3,0)` từ T0. Người dùng trả lời “Không vì sau khi cho P4 thì Available chỉ còn 0 0 2, không >= need của cái nào nên huỷ đúng không?” Đúng. Sau tạm cấp `Work=(0,0,2)` và `Need[P4]=(1,0,1)`. Không tiến trình nào đủ điều kiện, nên hoàn tác cấp thử và P4 phải chờ.

## CH6-ON-01

Câu tự soạn từ Ch6, W08 slide 4–62. Đang chờ trả lời cả sáu câu trắc nghiệm và hai bài tính.

1. P0 đang giữ máy in và chờ ổ đĩa do P1 giữ. Chi tiết này trực tiếp minh họa điều kiện nào? A. `Circular wait` · B. `No preemption` · C. `Hold and wait` · D. `Safe state`.
2. RAG có chu trình và một loại tài nguyên trong chu trình có hai thực thể. Kết luận nào đúng chỉ từ thông tin này? A. Chắc chắn deadlock · B. Có thể deadlock, cần xét thêm trạng thái cấp phát · C. Chắc chắn không deadlock · D. Mọi tiến trình trong hệ thống đều bị deadlock.
3. Hệ thống đánh số các loại tài nguyên và chỉ cho tiến trình xin theo thứ tự tăng dần. Quy tắc này phá trực tiếp điều kiện nào? A. `Mutual exclusion` · B. `Hold and wait` · C. `No preemption` · D. `Circular wait`.
4. Banker đã thử cấp tài nguyên nhưng không tìm được chuỗi an toàn. Kết luận nào đúng về trạng thái sau khi cấp thử? A. Trạng thái `unsafe` · B. Chắc chắn đã deadlock · C. Trạng thái `safe` vì yêu cầu vừa với `Available` · D. Yêu cầu chắc chắn vượt `Max`.
5. Với nhiều thực thể, giải thuật phát hiện deadlock so hàng nào của tiến trình `Pi` với `Work` để xét nó có thể hoàn tất? A. `Max[i]` · B. `Allocation[i]` · C. `Request[i]` · D. `Need[i]`.
6. Sau khi thu hồi tài nguyên, hệ thống đưa tiến trình về một trạng thái đã lưu trước đó. Thao tác đưa về trạng thái cũ gọi là gì? A. `Victim selection` · B. `Rollback` · C. `Process termination` · D. `Deadlock avoidance`.

**Bài 1 — Banker và yêu cầu tài nguyên.** Tổng tài nguyên `(A,B) = (3,3)`.

| Tiến trình | `Allocation` | `Max` |
|---|---|---|
| P0 | (1,0) | (2,1) |
| P1 | (0,1) | (2,1) |
| P2 | (1,1) | (1,3) |

a) Tính `Available` và `Need`. Trạng thái ban đầu có an toàn không? Ghi một chuỗi an toàn nếu có, cùng `Work` sau mỗi bước.

b) Từ trạng thái ban đầu, P1 xin thêm `(1,0)`. Banker có cấp ngay không? Ghi `Work` ban đầu sau khi cấp thử, `Need` mới của P1 và lý do cho quyết định của bạn.

**Bài 2 — Phát hiện deadlock.** Cho `Available = (0,0)` theo thứ tự `(A,B)`.

| Tiến trình | `Allocation` | `Request` hiện tại |
|---|---|---|
| P0 | (1,0) | (0,2) |
| P1 | (0,1) | (1,0) |
| P2 | (0,1) | (0,0) |
| P3 | (0,0) | (1,0) |

Chạy giải thuật phát hiện deadlock. Ghi `Finish` lúc khởi tạo theo thứ tự P0–P3, các giá trị `Work` và những tiến trình bị deadlock.
