# TL-W06-10-goi-y

Nguồn: `Cuối Kỳ/Tu_luan_On_tap_HDH_Week06-10.pdf`, gợi ý giải. Trang đánh số theo PDF từ 1.

Phần B, có đáp án. Không mở khi đang ra đề và chưa có câu trả lời.

Văn bản trích tự động bằng pypdfium2. Đồ thị không có trong bản chữ, bảng mất cột trống. Kiểm PDF gốc khi cần.

## Trang 9

```text
Phần B. Gợi ý giải – Week 06, Chương 5: Đồng bộ tiến trình (phần 1)
Câu 6.1. Race condition trên số dư tài khoản
a. P1: r1 = balance; r1 = r1 + 50; balance = r1. P2: r2 = balance; r2 = r2 - 30; balance =
r2.
b. Có ba giá trị: 120, 70, 150.
Giá trị cuối Thứ tự thực thi
120 (đúng) P1 chạy trọn 3 bước rồi đến P2, hoặc ngược lại
70 (mất cập nhật của P1) P1 load 100; P2 load 100; P1 store 150; P2 store 70
150 (mất cập nhật của P2) P1 load 100; P2 load 100; P2 store 70; P1 store 150
c. Vùng tranh chấp là lệnh cập nhật balance. Cả hai tiến trình phải dùng cùng một khóa: acquire(m);
balance = balance + 50; release(m); và acquire(m); balance = balance - 30; release(m);
Câu 6.2. Đánh giá giải pháp phần mềm dùng mảng flag
a. Mutual exclusion: đảm bảo. Pi chỉ vào CS khi flag[i] = true và đọc thấy flag[j] = false. Nếu cả
hai cùng ở trong CS thì tiến trình gán flag sau phải đọc thấy flag của tiến trình kia là false, mâu thuẫn.
Progress: không đảm bảo. P0 gán flag[0] = true, bị ngắt, P1 gán flag[1] = true. Cả hai lặp mãi ở
while dù CS đang trống (deadlock).
Bounded waiting: không đảm bảo, vì trong tình huống trên thời gian chờ là vô hạn.
b. Vi phạm mutual exclusion. P0 thấy flag[1] = false nên thoát while, bị ngắt; P1 thấy flag[0] =
false nên thoát while, gán flag[1] = true và vào CS; P0 chạy tiếp, gán flag[0] = true và cũng vào
CS.
Câu 6.3. Giải pháp Peterson và thứ tự lệnh
a. P0: flag[0] = true; turn = 1; while (flag[1] && turn == 1); CS flag[0] = false;. P1 đối
xứng, thay 0 và 1 cho nhau.
b. Bảng theo dõi:
Bước Lệnh flag[0] flag[1] turn
1 P0: flag[0] = true true false –
2 P1: flag[1] = true true true –
3 P0: turn = 1 true true 1
4 P1: turn = 0 true true 0
5 P0 kiểm tra: turn == 1 sai → vào CS true true 0
6 P1 kiểm tra: flag[0] và turn == 0 đúng → chờ true true 0
P0 vào trước. Tiến trình gán turn sau cùng là tiến trình phải chờ.
c. P0: turn = 1 → P1: turn = 0 → P1: flag[1] = true → P1 kiểm tra: flag[0] = false nên vào CS → P0:
flag[0] = true → P0 kiểm tra: turn == 1 sai nên cũng vào CS. Khắc phục: đặt memory_barrier() giữa
lệnh gán flag[i] và lệnh gán turn, và trước vòng while, để các lệnh ghi hoàn tất đúng thứ tự.
9 / 17
```

## Trang 10

```text
Câu 6.4. Điền code: khóa bằng lệnh phần cứng đơn nguyên
(1) test_and_set(&lock) (2) lock = false; (3) compare_and_swap(&lock, 0, 1) != 0 (4) lock = 0;
Mutual exclusion: có. Lệnh là đơn nguyên nên chỉ một tiến trình nhận giá trị cũ là false (hoặc 0).
Progress: có. Khi CS trống, lock được mở; tiến trình ở remainder section không đụng đến lock.
Bounded waiting: không. Khi khóa mở, tiến trình nào chạy lệnh trước thì vào, nên một tiến trình có thể
thua mãi. Muốn khắc phục, dùng thêm mảng waiting[] và trao lượt cho tiến trình đang chờ kế tiếp.
Câu 6.5. Tìm vùng tranh chấp
a. Khi x = 19: A thực hiện x = x + 1, x = 20; B thực hiện x = x + 1, x = 21; A kiểm tra 21 == 20 sai; B kiểm
tra 21 == 20 sai. Từ đây x tăng mãi và không trở về 0.
b. Đoạn code sau khi thêm khóa:
while (1) {
 acquire(m);
 x = x + 1;
 if (x == 20)
 x = 0;
 release(m);
}
Vùng tranh chấp gồm cả lệnh tăng và lệnh kiểm tra, gán lại. Nếu chỉ khóa lệnh tăng, tiến trình kia vẫn
có thể tăng x vào giữa lúc tăng và lúc kiểm tra, tức là đúng tình huống ở câu a.
Phần B. Gợi ý giải – Week 07, Chương 5: Đồng bộ tiến trình (phần 2)
Câu 7.1. Điền semaphore theo đồ thị thứ tự thực thi
a. a = b = c = d = 0. (1) signal(a), (2) wait(b), (3) signal(c), (4) wait(a), (5) signal(b), (6) signal(d), (7)
và (8) wait(c), wait(d) (thứ tự nào cũng được).
b. Mỗi cặp nằm trong cùng một tiến trình, nên thứ tự lệnh trong chương trình đã đảm bảo.
c. Được. Dùng e = 0: (3) và (6) đều là signal(e), (7) và (8) đều là wait(e). S6 chỉ chạy khi đã có đủ hai lần
signal.
Câu 7.2. Điền semaphore đảm bảo điều kiện ràng buộc
a. s1 là số lần sells được phép tăng (products − sells), khởi tạo 0. s2 là số lần products được phép tăng
(sells + 10 − products), khởi tạo 10. (1) wait(s2), (2) signal(s1), (3) wait(s1), (4) signal(s2).
b. s1 = 37 − 30 = 7; s2 = 30 + 10 − 37 = 3. Tổng s1 + s2 luôn bằng 10.
c. products++ và sells++ trở thành vùng tranh chấp. Thêm semaphore khởi tạo bằng 1, bao sát lệnh tăng
và đặt bên trong cặp wait/signal đã có: wait(s2); wait(mutex); products++; signal(mutex);
signal(s1);, tương tự với Consume. Có thể dùng hai mutex riêng vì products và sells là hai biến khác
nhau.
Câu 7.3. Điền code: bài toán bounded-buffer
a. empty = n, full = 0, mutex = 1. (1) wait(empty), (2) wait(mutex), (3) signal(mutex), (4)
signal(full), (5) wait(full), (6) wait(mutex), (7) signal(mutex), (8) signal(empty).
10 / 17
```

## Trang 11

```text
b. Deadlock khi buffer đầy (empty = 0): Producer wait(mutex) thành công, rồi bị block ở wait(empty)
trong khi vẫn giữ mutex. Consumer qua được wait(full) nhưng bị block ở wait(mutex), nên không
bao giờ đến được signal(empty).
c. Vẫn đúng, vì signal không làm tiến trình gọi nó bị block. Tuy nhiên Consumer được đánh thức bởi
signal(full) có thể phải chờ thêm ở mutex, nên kém hiệu quả hơn.
Câu 7.4. Điền code: bài toán Readers-Writers
a. (1) read_count == 1, (2) wait(rw_mutex);, (3) read_count == 0, (4) signal(rw_mutex);, (5)
wait(rw_mutex);, (6) signal(rw_mutex);.
b. R1 tăng read_count lên 1 rồi bị block ở rw_mutex trong khi đang giữ mutex. Vì vậy R2, R3, R4 bị block ở
mutex. W2 bị block ở rw_mutex, sau R1.
c. R1 được đánh thức, gọi signal(mutex), rồi R2, R3, R4 lần lượt vào và có thể cùng đọc với R1. W2 chỉ vào
khi Reader cuối cùng ra (read_count = 0). Nếu Readers mới đến liên tục, W2 có thể bị starvation.
Câu 7.5. Bài toán Triết gia ăn tối
a. Cả 5 người cùng lấy đũa trái, rồi mỗi người chờ đũa phải đang bị người bên cạnh giữ. Loại trừ tương hỗ:
mỗi chiếc đũa chỉ một người dùng. Giữ và chờ: giữ đũa trái, chờ đũa phải. Không trưng dụng: không ai bị
lấy lại đũa. Chu trình đợi: P0 → P1 → P2 → P3 → P4 → P0.
b. room = 4, (1) wait(room);, (2) signal(room);. Có 5 chiếc đũa cho tối đa 4 người: dù mỗi người đã giữ 1
chiếc thì vẫn còn 1 chiếc trống, nên ít nhất một người đủ 2 chiếc, ăn xong và trả đũa. Starvation vẫn có
thể xảy ra nếu hàng đợi của semaphore không công bằng.
c. Phá chu trình đợi. Để có vòng chờ khép kín, cả 5 người phải cùng giữ đũa trái và chờ đũa phải, hoặc
cùng giữ đũa phải và chờ đũa trái. Người ngồi vị trí lẻ và vị trí chẵn lấy chiếc đũa đầu tiên ở hai phía khác
nhau, nên cả hai trường hợp đều không thể xảy ra.
Phần B. Gợi ý giải – Week 08, Chương 6: Deadlock
Câu 8.1. Đồ thị cấp phát tài nguyên (RAG) và chu trình
a. Cạnh cấp phát: R1 → P1, R1 → P4, R2 → P2, R3 → P3. Cạnh yêu cầu: P1 → R2, P2 → R3, P3 → R1.
b. Có chu trình P1 → R2 → P2 → R3 → P3 → R1 → P1, nhưng không deadlock, vì P4 giữ một thực thể R1 mà
không chờ gì. P4 xong trả R1 cho P3; P3 xong trả R3 cho P2; P2 xong trả R2 cho P1. Thứ tự: P4, P3, P2,
P1.
c. Xuất hiện thêm chu trình P4 → R2 → P2 → R3 → P3 → R1 → P4. Lúc này cả hai thực thể R1 đều do tiến trình
đang chờ nắm giữ, không tiến trình nào chạy tiếp được: deadlock gồm P1, P2, P3, P4.
11 / 17
```

## Trang 12

```text
Câu 8.2. Đồ thị wait-for và chu trình đợi
a. RAG
R1
R2 R3
R4
R5
P1 P2
P3
P4
P5
Đồ thị wait-for
P1 P2 P3 P5
P4
b. Chu trình P1 → P2 → P4 → P1, nên P1, P2, P4 bị deadlock. P5 không chờ ai, xong thì trả R5; P3 nhận R5 rồi
hoàn tất. Khi đó P2 có thể nhận R3 nhưng vẫn chờ R4 do P4 giữ.
c. Chấm dứt một tiến trình bất kỳ trong chu trình là đủ. Ví dụ chấm dứt P4: R4 được trả, P2 nhận đủ R3 (sau
khi P3 xong) và R4, hoàn tất và trả R2, rồi P1 hoàn tất. Chọn nạn nhân dựa trên độ ưu tiên, thời gian đã
chạy và số tài nguyên đang giữ.
Câu 8.3. Giải thuật Banker: chuỗi an toàn và yêu cầu cấp phát
a. Need = Max − Allocation: P0 (2, 2, 0, 0); P1 (2, 5, 1, 5); P2 (3, 5, 1, 1); P3 (1, 1, 2, 4); P4 (5, 3, 4, 2).
b. An toàn, một chuỗi là <P0, P3, P4, P1, P2>:
Bước Tiến trình Need Work trước Allocation Work sau
1 P0 (2, 2, 0, 0) (2, 2, 2, 2) (2, 2, 3, 2) (4, 4, 5, 4)
2 P3 (1, 1, 2, 4) (4, 4, 5, 4) (1, 0, 3, 0) (5, 4, 8, 4)
3 P4 (5, 3, 4, 2) (5, 4, 8, 4) (1, 3, 0, 2) (6, 7, 8, 6)
4 P1 (2, 5, 1, 5) (6, 7, 8, 6) (3, 0, 1, 1) (9, 7, 9, 7)
5 P2 (3, 5, 1, 1) (9, 7, 9, 7) (2, 1, 2, 1) (11, 8, 11, 8)
c. (1, 1, 0, 0) ≤ Need0 và ≤ Available. Giả định cấp phát: Available = (1, 1, 2, 2), Allocation0 = (3, 3, 3, 2),
Need0 = (1, 1, 0, 0). Chuỗi <P0, P3, P4, P1, P2> vẫn an toàn, nên cấp phát ngay.
d. (0, 1, 0, 1) ≤ Need1 và ≤ Available. Giả định cấp phát: Available = (2, 1, 2, 1), Need1 = (2, 4, 1, 4). Không
tiến trình nào trong P0 (Need (2, 2, 0, 0)), P1 (Need (2, 4, 1, 4)), P2 (Need (3, 5, 1, 1)), P3 (Need (1, 1, 2, 4)),
12 / 17
```

## Trang 13

```text
P4 (Need (5, 3, 4, 2)) thỏa Need ≤ Work. Trạng thái mới unsafe, nên P1 phải đợi và hệ thống khôi phục
trạng thái cũ.
Câu 8.4. Giải thuật phát hiện deadlock
a. Mọi Allocation khác 0 nên Finish = false cho cả 5 tiến trình.
Bước Tiến trình Request Work trước Allocation Work sau
1 P0 (1, 0, 0) (1, 0, 0) (2, 2, 1) (3, 2, 1)
2 P2 (0, 1, 0) (3, 2, 1) (2, 1, 1) (5, 3, 2)
Với Work = (5, 3, 2): P1, P3, P4 đều cần C = 3 > 2. Vậy P1, P3, P4 bị deadlock.
b. Available = (3, 0, 0). Chạy được P0, P2, Work = (7, 3, 2), nhưng P1 cần (2, 0, 3) và P3 cần (1, 0, 3) vẫn chưa
thỏa: vẫn còn deadlock. Cần chấm dứt thêm tiến trình. Nếu ngay từ đầu chọn chấm dứt P1 thay cho P4
thì các tiến trình còn lại hoàn tất được, nên việc chọn nạn nhân rất quan trọng.
c. Request là yêu cầu hiện tại của tiến trình; Need là lượng tối đa tiến trình còn có thể xin. Giải thuật phát
hiện cho biết deadlock đã xảy ra hay chưa, còn Banker kiểm tra trước khi cấp phát để không đi vào trạng
thái unsafe.
Câu 8.5. Tìm Available tối thiểu để hệ thống an toàn
Bước đầu tiên phải có ít nhất một tiến trình thỏa Need ≤ (1, 1, x, 1):
P0 cần (2, 3, 3, 3): không thỏa vì A, B, D đều thiếu, với mọi x.
P1 cần (0, 1, 3, 2): không thỏa vì D = 1 < 2, với mọi x.
P3 cần (1, 2, 2, 1): không thỏa vì B = 1 < 2, với mọi x.
P2 cần (0, 0, 3, 1): thỏa khi x ≥ 3.
Vậy x nhỏ nhất là 3. Kiểm tra với x = 3:
Bước Tiến trình Need Work trước Allocation Work sau
1 P2 (0, 0, 3, 1) (1, 1, 3, 1) (2, 3, 3, 1) (3, 4, 6, 2)
2 P1 (0, 1, 3, 2) (3, 4, 6, 2) (0, 3, 2, 1) (3, 7, 8, 3)
3 P0 (2, 3, 3, 3) (3, 7, 8, 3) (0, 1, 3, 0) (3, 8, 11, 3)
4 P3 (1, 2, 2, 1) (3, 8, 11, 3) (2, 2, 3, 2) (5, 10, 14, 5)
Chuỗi an toàn: <P2, P1, P0, P3>.
13 / 17
```

## Trang 14

```text
Phần B. Gợi ý giải – Week 09, Chương 7: Quản lý bộ nhớ
Câu 9.1. Phân chia động và chiến lược placement
a. Next-fit bắt đầu quét từ vùng vừa cấp phát lần trước.
Tiến trình First-fit Best-fit Next-fit Worst-fit
350K vùng 600K vùng 350K vùng 600K vùng 600K
110K vùng 300K vùng 200K vùng 600K vùng 450K
450K vùng 450K vùng 450K vùng 450K phải chờ
360K phải chờ vùng 600K phải chờ phải chờ
Vùng trống còn
lại
190K, 250K, 200K,
350K
300K, 240K,
90K
300K, 140K, 200K,
350K
300K, 250K, 200K, 340K,
350K
b. Best-fit cấp phát được cho cả 4 tiến trình. Kết quả này chỉ đúng với bộ số liệu đang xét, không phải lúc
nào cũng vậy.
c. Ví dụ với First-fit, tiến trình 360K phải chờ dù tổng vùng trống còn 990K. Vùng trống đủ nhưng không liên
tục là phân mảnh ngoại; khắc phục bằng kết khối (compaction) hoặc dùng cơ chế cấp phát không liên
tục như phân trang.
Câu 9.2. Chuyển đổi địa chỉ trong phân trang
a. p = địa chỉ div 2048, d = địa chỉ mod 2048, địa chỉ vật lý = khung × 2048 + d.
Luận lý p d Khung Địa chỉ vật lý
500 0 500 3 3 × 2048 + 500 = 6644
4100 2 4 1 1 × 2048 + 4 = 2052
7777 3 1633 12 12 × 2048 + 1633 = 26209
12288 6 0 – Bất hợp lệ (trang không thuộc tiến trình)
b. 17000 = 8 × 2048 + 616, tức khung 8, độ dời 616. Khung 8 chứa trang 1, nên địa chỉ luận lý = 1 × 2048 +
616 = 2664.
Câu 9.3. Số bit địa chỉ, bảng trang và phân mảnh nội
a. Offset 12 bit (4 KB = 2
12
). Luận lý: 6 + 12 = 18 bit. Vật lý: 9 + 12 = 21 bit.
b. 64 mục × 4 byte = 256 byte.
c. Trang 4 KB: ⌈50000 / 4096⌉ = 13 trang, phân mảnh nội 53248 − 50000 = 3248 byte. Trang 2 KB: 25 trang,
phân mảnh nội 1200 byte. Trang nhỏ hơn thường giảm phân mảnh nội nhưng làm bảng trang dài hơn.
Câu 9.4. Thời gian truy xuất hiệu dụng (EAT)
a. 2 × 120 = 240 ns (một lần cho bảng trang, một lần cho dữ liệu).
b. EAT = (2 − α)x + ε = (2 − 0.85) × 120 + 10 = 148 ns. Tính trực tiếp: 0.85 × 130 + 0.15 × 250 = 148.
c. (2 − α) × 120 + 10 ≤ 136 ⇒ 2 − α ≤ 1.05 ⇒ α ≥ 0.95.
14 / 17
```

## Trang 15

```text
Câu 9.5. Bảng trang nhiều cấp
a. Offset 12 bit nên trang có kích thước 4 KB; số trang là 2
20
(khoảng 1 triệu trang). Số trang chỉ phụ thuộc
tổng số bit của các cấp (hay số bit offset), không phụ thuộc cách chia giữa các cấp.
b. 0x00C07A10 = 0000000011 | 0000000111 | 101000010000 ⇒ p1 = 3, p2 = 7, d = 0xA10. Địa chỉ vật lý:
0x0005BA10.
c. 1 cấp: 2
20 × 4 byte = 4 MB. 2 cấp: 12 MB / 4 KB = 3072 trang, cần 3072 / 1024 = 3 bảng cấp 2 và 1 bảng cấp
1, mỗi bảng 4 KB, tổng cộng 16 KB.
d. 3 lần: bảng cấp 1, bảng cấp 2, rồi đến dữ liệu. Vì vậy TLB càng quan trọng với bảng trang nhiều cấp.
Phần B. Gợi ý giải – Week 10, Chương 8: Bộ nhớ ảo
Câu 10.1. Phân trang theo yêu cầu và lỗi trang
a. p = địa chỉ div 1024, d = địa chỉ mod 1024.
Luận lý p d Kết quả
1000 0 1000 5 × 1024 + 1000 = 6120
1100 1 76 Invalid: page fault
2500 2 452 9 × 1024 + 452 = 9668
5200 5 80 Trang không thuộc tiến trình: lỗi truy cập
b. Phần cứng gây ra page-fault trap. PFSR chuyển tiến trình sang blocked; yêu cầu đọc trang 1 từ đĩa vào
một khung trống, trong lúc đó CPU được cấp cho tiến trình khác; khi I/O xong, đĩa gây ngắt, PFSR cập
nhật bảng trang (trang 1 → khung 3, valid) và chuyển tiến trình sang ready. Lệnh bị lỗi được thực hiện lại:
3 × 1024 + 76 = 3148.
c. Dùng giải thuật thay trang chọn trang hy sinh (victim), ghi trang đó lên đĩa, cập nhật bảng trang và bảng
khung, rồi mới đọc trang cần dùng vào khung vừa giải phóng.
Câu 10.2. Giải thuật thay trang FIFO, LRU, OPT
Dấu * là lỗi trang, ô tô đậm là trang vừa được nạp.
a. Bảng thay trang:
FIFO 2 1 3 2 4 1 5 2 1 3 4 5 2 3
Khung 1 2 2 2 2 2 2 5 5 5 5 4 4 4 4
Khung 2 1 1 1 1 1 1 2 2 2 2 5 5 5
Khung 3 3 3 3 3 3 3 1 1 1 1 2 2
Khung 4 4 4 4 4 4 3 3 3 3 3
Lỗi trang * * * * * * * * * * *
15 / 17
```

## Trang 16

```text
LRU 2 1 3 2 4 1 5 2 1 3 4 5 2 3
Khung 1 2 2 2 2 2 2 2 2 2 2 2 5 5 5
Khung 2 1 1 1 1 1 1 1 1 1 1 1 2 2
Khung 3 3 3 3 3 5 5 5 5 4 4 4 4
Khung 4 4 4 4 4 4 3 3 3 3 3
Lỗi trang * * * * * * * * *
OPT 2 1 3 2 4 1 5 2 1 3 4 5 2 3
Khung 1 2 2 2 2 2 2 2 2 2 2 2 2 2 2
Khung 2 1 1 1 1 1 1 1 1 1 4 4 4 4
Khung 3 3 3 3 3 3 3 3 3 3 3 3 3
Khung 4 4 4 5 5 5 5 5 5 5 5
Lỗi trang * * * * * *
Số lỗi trang: FIFO 11, LRU 9, OPT 6. Với OPT, khi có nhiều trang không còn được tham chiếu nữa thì chọn
trang nào cũng được, số lỗi trang không đổi.
b. OPT cho số lỗi trang ít nhất có thể, nên là mốc so sánh. Nó cần biết trước chuỗi tham chiếu trong tương
lai nên không cài đặt được trong hệ thống thực.
Câu 10.3. Nghịch lý Belady
a. FIFO với 3 khung và 4 khung:
FIFO 2 1 3 5 4 1 4 3 2 1 3 5 4 2
Khung 1 2 2 2 5 5 5 5 3 3 3 3 3 4 4
Khung 2 1 1 1 4 4 4 4 2 2 2 2 2 2
Khung 3 3 3 3 1 1 1 1 1 1 5 5 5
Lỗi trang * * * * * * * * * *
FIFO 2 1 3 5 4 1 4 3 2 1 3 5 4 2
Khung 1 2 2 2 2 4 4 4 4 4 4 4 5 5 5
Khung 2 1 1 1 1 1 1 1 2 2 2 2 4 4
Khung 3 3 3 3 3 3 3 3 1 1 1 1 2
Khung 4 5 5 5 5 5 5 5 3 3 3 3
Lỗi trang * * * * * * * * * * *
FIFO: 3 khung có 10 lỗi, 4 khung có 11 lỗi. Thêm khung trang mà số lỗi trang tăng: đây là nghịch lý
Belady.
b. LRU: 3 khung có 12 lỗi, 4 khung có 9 lỗi. LRU không gặp nghịch lý này, vì tập trang trong bộ nhớ khi có n
khung (n trang được dùng gần đây nhất) luôn là tập con của tập trang khi có n + 1 khung.
Câu 10.4. Tập làm việc và thrashing
a. Lấy 5 tham chiếu gần nhất tính đến t:
16 / 17
```

## Trang 17

```text
t 5 tham chiếu gần nhất WS(t) WSS(t)
6 2, 1, 3, 2, 1 {1, 2, 3} 3
11 5, 6, 5, 6, 5 {5, 6} 2
15 5, 7, 5, 6, 7 {5, 6, 7} 3
b. Δ = 2: WS = {5, 6}. Δ = 10: WS = {1, 2, 3, 5, 6}. Δ quá nhỏ có thể không bao phủ hết locality; Δ quá lớn gộp
cả locality cũ (1, 2, 3) với locality hiện tại (5, 6).
c. D = 8 + 14 + 11 + 10 = 43 > 36, sẽ xảy ra thrashing. Tạm dừng một tiến trình, chuyển các trang của nó ra
đĩa và thu hồi khung trang. Cần giảm ít nhất 7 khung, nên chỉ cần tạm dừng tiến trình có WSS = 8: D còn
35 ≤ 36.
Câu 10.5. Tổng hợp: từ địa chỉ đến lỗi trang và cấp phát khung trang
a. Bằng nhau: 75 / 3 = 25 khung mỗi tiến trình; P1 chỉ có 20 trang nên thừa 5 khung, trong khi P3 thiếu
nhiều. Theo tỉ lệ (S = 250): P1 = 20/250 × 75 = 6, P2 = 50/250 × 75 = 15, P3 = 180/250 × 75 = 54.
b. Số hiệu trang = địa chỉ div 512: 0, 2, 0, 4, 2, 1, 4.
LRU 0 2 0 4 2 1 4
Khung 1 0 0 0 0 0 1 1
Khung 2 2 2 2 2 2 2
Khung 3 4 4 4 4
Lỗi trang * * * *
LRU gây ra 4 lỗi trang.
c. Cấp thêm khung trang cho P1, có thể lấy bớt từ P2. Nếu không còn khung nào để cấp mà tỷ lệ lỗi trang
vẫn cao thì cần tạm dừng một tiến trình để tránh thrashing.
17 / 17
```
