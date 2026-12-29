# TL-W06-10-cau-hoi

Nguồn: `Cuối Kỳ/Tu_luan_On_tap_HDH_Week06-10.pdf`, câu hỏi. Trang đánh số theo PDF từ 1.

Phần A. Lời giải ở tệp riêng `TL-W06-10-goi-y.md`, chỉ mở khi chữa.

Văn bản trích tự động bằng pypdfium2. Đồ thị không có trong bản chữ, bảng mất cột trống. Kiểm PDF gốc khi cần.

## Trang 1

```text
Câu hỏi tự luận ôn tập Hệ điều hành
Week 06 đến Week 10, soạn theo bài giảng của Trường Đại học Công nghệ Thông tin, ĐHQG-HCM.
Phần A là câu hỏi, Phần B là gợi ý giải. Nên tự làm Phần A trước, rồi mới đối chiếu với Phần B.
Bài giảng Nội dung các câu Phần A Phần B
Week 06
Chương 5: Đồng bộ tiến trình
(phần 1)
1. Race condition trên số dư tài khoản
2. Đánh giá giải pháp phần mềm dùng mảng flag
3. Giải pháp Peterson và thứ tự lệnh
4. Điền code: khóa bằng lệnh phần cứng đơn
nguyên
5. Tìm vùng tranh chấp
Câu hỏi Gợi ý
Week 07
Chương 5: Đồng bộ tiến trình
(phần 2)
1. Điền semaphore theo đồ thị thứ tự thực thi
2. Điền semaphore đảm bảo điều kiện ràng buộc
3. Điền code: bài toán bounded-buffer
4. Điền code: bài toán Readers-Writers
5. Bài toán Triết gia ăn tối
Câu hỏi Gợi ý
Week 08
Chương 6: Deadlock
1. Đồ thị cấp phát tài nguyên (RAG) và chu trình
2. Đồ thị wait-for và chu trình đợi
3. Giải thuật Banker: chuỗi an toàn và yêu cầu cấp
phát
4. Giải thuật phát hiện deadlock
5. Tìm Available tối thiểu để hệ thống an toàn
Câu hỏi Gợi ý
Week 09
Chương 7: Quản lý bộ nhớ
1. Phân chia động và chiến lược placement
2. Chuyển đổi địa chỉ trong phân trang
3. Số bit địa chỉ, bảng trang và phân mảnh nội
4. Thời gian truy xuất hiệu dụng (EAT)
5. Bảng trang nhiều cấp
Câu hỏi Gợi ý
Week 10
Chương 8: Bộ nhớ ảo
1. Phân trang theo yêu cầu và lỗi trang
2. Giải thuật thay trang FIFO, LRU, OPT
3. Nghịch lý Belady
4. Tập làm việc và thrashing
5. Tổng hợp: từ địa chỉ đến lỗi trang và cấp phát
khung trang
Câu hỏi Gợi ý
1 / 17
```

## Trang 2

```text
Phần A. Câu hỏi – Week 06, Chương 5: Đồng bộ tiến trình (phần 1)
Câu 6.1. Race condition trên số dư tài khoản
Biến chia sẻ balance = 100. Tiến trình P1 thực hiện balance = balance + 50, tiến trình P2 thực hiện
balance = balance - 30, mỗi lệnh chạy đúng một lần và không có đồng bộ.
a. Phân rã mỗi lệnh thành các bước load, tính toán, store.
b. Liệt kê mọi giá trị cuối cùng có thể có của balance. Với mỗi giá trị, đưa ra một thứ tự thực thi dẫn đến giá
trị đó.
c. Chỉ ra vùng tranh chấp và dùng mutex lock để kết quả luôn đúng.
Câu 6.2. Đánh giá giải pháp phần mềm dùng mảng flag
Xét giải pháp cho hai tiến trình Pi và Pj, flag[0] = flag[1] = false.
Phiên bản 1
while (true) {
 flag[i] = true;
 while (flag[j]);
 /* critical section */
 flag[i] = false;
 /* remainder section */
}
Phiên bản 2 (đổi thứ tự hai lệnh đầu)
while (true) {
 while (flag[j]);
 flag[i] = true;
 /* critical section */
 flag[i] = false;
 /* remainder section */
}
a. Với phiên bản 1, xét từng yêu cầu: mutual exclusion, progress, bounded waiting.
b. Phiên bản 2 vi phạm yêu cầu nào? Đưa ra một thứ tự thực thi để chứng minh.
Câu 6.3. Giải pháp Peterson và thứ tự lệnh
a. Viết phần entry section và exit section của P0 và P1 theo giải pháp Peterson.
b. Lập bảng theo dõi flag[0], flag[1], turn khi P0 và P1 xen kẽ từng lệnh, P0 chạy trước. Tiến trình
nào vào CS trước?
c. Giả sử vi xử lý đổi thứ tự hai lệnh đầu thành turn = j; flag[i] = true;. Chỉ ra một thứ tự thực thi làm
cả hai cùng vào CS. Khắc phục bằng cách nào?
Câu 6.4. Điền code: khóa bằng lệnh phần cứng đơn nguyên
Điền vào các chỗ trống (1) đến (4). Ban đầu lock = false (bên trái) và lock = 0 (bên phải).
Dùng test_and_set(&lock)
while (true) {
 while ( __(1)__ );
 /* critical section */
 __(2)__
 /* remainder section */
}
Dùng compare_and_swap(&lock, expected, new)
while (true) {
 while ( __(3)__ );
 /* critical section */
 __(4)__
 /* remainder section */
}
Sau khi điền: lời giải đảm bảo yêu cầu nào trong ba yêu cầu? Vì sao?
2 / 17
```

## Trang 3

```text
Câu 6.5. Tìm vùng tranh chấp
Hai tiến trình A và B dùng chung biến x = 0 và cùng chạy đoạn code sau. Yêu cầu: x luôn nhỏ hơn 20 sau mỗi
vòng lặp.
while (1) {
 x = x + 1;
 if (x == 20)
 x = 0;
}
a. Chỉ ra một thứ tự thực thi khiến x vượt quá 20.
b. Thêm mutex lock vào đoạn code. Vì sao không thể chỉ khóa riêng lệnh x = x + 1?
Phần A. Câu hỏi – Week 07, Chương 5: Đồng bộ tiến trình (phần 2)
Câu 7.1. Điền semaphore theo đồ thị thứ tự thực thi
Sáu thao tác S1 đến S6 phải chạy đúng thứ tự theo đồ thị dưới đây (mũi tên X → Y nghĩa là X phải xong trước
khi Y bắt đầu). Các semaphore a, b, c, d dùng cho các cạnh S1→S3, S3→S4, S4→S6, S5→S6.
S1
S2
S3
S4
S5
S6
P1
S1;
__(1)__
S2;
__(2)__
S4;
__(3)__
P2
__(4)__
S3;
__(5)__
S5;
__(6)__
P3
__(7)__
__(8)__
S6;
a. Cho biết giá trị khởi tạo của a, b, c, d và điền các chỗ trống.
b. Vì sao các cạnh S1→S2, S2→S4, S3→S5 không cần semaphore?
c. Có thể thay c và d bằng một semaphore duy nhất không? Nếu có, viết lại P1, P2, P3.
Câu 7.2. Điền semaphore đảm bảo điều kiện ràng buộc
Ban đầu products = 0, sells = 0. Cần đồng bộ để luôn có sells ≤ products ≤ sells + 10.
Produce
while (1) {
 __(1)__
 products++;
 __(2)__
}
Consume
while (1) {
 __(3)__
 sells++;
 __(4)__
}
3 / 17
```

## Trang 4

```text
a. Xác định các semaphore, giá trị khởi tạo và điền chỗ trống.
b. Khi products = 37, sells = 30 và không có thao tác nào dở dang, các semaphore có giá trị bao nhiêu?
c. Nếu có nhiều tiến trình Produce và nhiều tiến trình Consume cùng chạy, cần bổ sung gì? Đặt ở đâu?
Câu 7.3. Điền code: bài toán bounded-buffer
Buffer có n phần tử, ban đầu rỗng, biến count được chia sẻ.
Producer
while (1) {
 __(1)__
 __(2)__
 /* add to buffer[] */
 count++;
 __(3)__
 __(4)__
}
Consumer
while (1) {
 __(5)__
 __(6)__
 /* remove from buffer[] */
 count--;
 __(7)__
 __(8)__
}
a. Khai báo, khởi tạo các semaphore và điền chỗ trống.
b. Nếu Producer đổi chỗ (1) và (2) thì có thể xảy ra vấn đề gì? Mô tả tình huống cụ thể.
c. Nếu đổi chỗ (3) và (4) thì chương trình còn đúng không?
Câu 7.4. Điền code: bài toán Readers-Writers
Giải pháp ưu tiên Readers, với rw_mutex = 1, mutex = 1, read_count = 0.
Reader
wait(mutex);
read_count++;
if ( __(1)__ )
 __(2)__
signal(mutex);
/* đọc dữ liệu */
wait(mutex);
read_count--;
if ( __(3)__ )
 __(4)__
signal(mutex);
Writer
__(5)__
/* cập nhật dữ liệu */
__(6)__
a. Điền các chỗ trống.
b. Writer W1 đang ở trong CS. Lần lượt R1, R2, R3, W2, R4 đến. Mỗi tiến trình đang chờ ở semaphore nào?
read_count bằng bao nhiêu?
c. Khi W1 gọi signal(rw_mutex), giả sử hàng đợi theo thứ tự FIFO, các tiến trình còn lại chạy theo thứ tự
nào? Nhận xét về W2.
Câu 7.5. Bài toán Triết gia ăn tối
Năm Triết gia, chopstick[0..4] = 1. Triết gia i gọi wait(chopstick[i]), rồi wait(chopstick[(i+1)%5]),
ăn, rồi trả hai chiếc đũa.
a. Mô tả tình huống deadlock và chỉ ra bốn điều kiện cần của deadlock đều thỏa.
4 / 17
```

## Trang 5

```text
b. Bổ sung một semaphore room để cho phép tối đa 4 Triết gia ngồi vào bàn. Điền (1), (2) và giá trị khởi tạo.
Vì sao cách này tránh được deadlock?
__(1)__
wait(chopstick[i]);
wait(chopstick[(i+1)%5]);
/* ăn */
signal(chopstick[i]);
signal(chopstick[(i+1)%5]);
__(2)__
c. Giải pháp bất đối xứng (người ngồi vị trí lẻ lấy đũa trái trước, vị trí chẵn lấy đũa phải trước) phá điều kiện
nào?
Phần A. Câu hỏi – Week 08, Chương 6: Deadlock
Câu 8.1. Đồ thị cấp phát tài nguyên (RAG) và chu trình
Cho RAG sau. R1 có 2 thực thể, R2 và R3 mỗi loại có 1 thực thể.
R1
R2 R3
P1 P2 P3 P4
a. Liệt kê các cạnh cấp phát và các cạnh yêu cầu.
b. Đồ thị có chu trình không? Hệ thống có deadlock không? Nếu không, đưa ra một thứ tự hoàn tất của các
tiến trình.
c. Nếu P4 yêu cầu thêm 1 thực thể R2 thì kết luận thay đổi thế nào?
Câu 8.2. Đồ thị wait-for và chu trình đợi
Hệ thống có 5 loại tài nguyên R1 đến R5, mỗi loại 1 thực thể. P1 giữ R1, yêu cầu R2. P2 giữ R2, yêu cầu R3 và
R4. P3 giữ R3, yêu cầu R5. P4 giữ R4, yêu cầu R1. P5 giữ R5, không yêu cầu gì.
a. Vẽ RAG và đồ thị wait-for tương ứng.
b. Tìm chu trình đợi. Tiến trình nào bị deadlock, tiến trình nào không?
c. Đề xuất một cách phục hồi mà chỉ chấm dứt một tiến trình.
5 / 17
```

## Trang 6

```text
Câu 8.3. Giải thuật Banker: chuỗi an toàn và yêu cầu cấp phát
Hệ thống có 5 tiến trình và 4 loại tài nguyên A, B, C, D. Available = (2, 2, 2, 2).
Allocation (A, B, C, D) Max (A, B, C, D)
P0 (2, 2, 3, 2) (4, 4, 3, 2)
P1 (3, 0, 1, 1) (5, 5, 2, 6)
P2 (2, 1, 2, 1) (5, 6, 3, 2)
P3 (1, 0, 3, 0) (2, 1, 5, 4)
P4 (1, 3, 0, 2) (6, 6, 4, 4)
a. Tính ma trận Need.
b. Hệ thống có an toàn không? Nếu có, đưa ra chuỗi an toàn và trình bày từng bước.
c. P0 yêu cầu thêm (1, 1, 0, 0). Có cấp phát ngay được không?
d. Từ trạng thái ban đầu, P1 yêu cầu thêm (0, 1, 0, 1). Có cấp phát ngay được không?
Câu 8.4. Giải thuật phát hiện deadlock
Hệ thống có 5 tiến trình, 3 loại tài nguyên A, B, C. Available = (1, 0, 0).
Allocation (A, B, C) Request (A, B, C)
P0 (2, 2, 1) (1, 0, 0)
P1 (0, 1, 1) (2, 0, 3)
P2 (2, 1, 1) (0, 1, 0)
P3 (1, 0, 0) (1, 0, 3)
P4 (2, 0, 0) (3, 1, 3)
a. Chạy giải thuật phát hiện deadlock và chỉ ra các tiến trình bị deadlock (nếu có).
b. Nếu chấm dứt P4 và thu hồi tài nguyên của nó thì hệ thống còn deadlock không?
c. So sánh ma trận Request ở đây với ma trận Need của giải thuật Banker.
Câu 8.5. Tìm Available tối thiểu để hệ thống an toàn
Hệ thống có 4 tiến trình và 4 loại tài nguyên. Available = (1, 1, x, 1).
Allocation (A, B, C, D) Need (A, B, C, D)
P0 (0, 1, 3, 0) (2, 3, 3, 3)
P1 (0, 3, 2, 1) (0, 1, 3, 2)
P2 (2, 3, 3, 1) (0, 0, 3, 1)
P3 (2, 2, 3, 2) (1, 2, 2, 1)
Tìm giá trị nhỏ nhất của x để hệ thống ở trạng thái an toàn và đưa ra một chuỗi an toàn tương ứng.
6 / 17
```

## Trang 7

```text
Phần A. Câu hỏi – Week 09, Chương 7: Quản lý bộ nhớ
Câu 9.1. Phân chia động và chiến lược placement
Bộ nhớ có các vùng trống theo thứ tự: 300K, 600K, 200K, 450K, 350K. Các tiến trình có kích thước 350K, 110K,
450K, 360K đến lần lượt. Phần còn lại của một vùng trống sau khi cấp phát vẫn có thể dùng tiếp.
a. Trình bày kết quả cấp phát theo First-fit, Best-fit, Next-fit, Worst-fit.
b. Chiến lược nào phục vụ được nhiều tiến trình nhất trong trường hợp này?
c. Với tiến trình phải chờ (nếu có), tổng vùng trống còn lại có đủ không? Đây là hiện tượng gì và khắc phục
thế nào?
Câu 9.2. Chuyển đổi địa chỉ trong phân trang
Kích thước trang là 2 KB (2048 byte). Tiến trình có 6 trang với bảng trang:
Trang 0 1 2 3 4 5
Khung 3 8 1 12 6 0
a. Đổi các địa chỉ luận lý 500, 4100, 7777, 12288 sang địa chỉ vật lý.
b. Địa chỉ vật lý 17000 tương ứng với địa chỉ luận lý nào của tiến trình này?
Câu 9.3. Số bit địa chỉ, bảng trang và phân mảnh nội
Không gian địa chỉ luận lý có 64 trang, mỗi trang 4 KB, ánh xạ vào bộ nhớ vật lý có 512 khung trang. Mỗi mục
bảng trang chiếm 4 byte.
a. Địa chỉ luận lý và địa chỉ vật lý có bao nhiêu bit?
b. Bảng trang có bao nhiêu mục và chiếm bao nhiêu byte?
c. Tiến trình có kích thước 50000 byte cần bao nhiêu trang? Phân mảnh nội là bao nhiêu? So sánh với
trường hợp trang 2 KB và nhận xét.
Câu 9.4. Thời gian truy xuất hiệu dụng (EAT)
Bảng trang nằm trong bộ nhớ chính, một lần truy xuất bộ nhớ mất 120 ns.
a. Không có TLB, một thao tác truy xuất dữ liệu mất bao lâu?
b. Thêm TLB có thời gian tìm kiếm 10 ns và hit ratio 85%. Tính EAT.
c. Hit ratio tối thiểu là bao nhiêu để EAT không vượt quá 136 ns?
Câu 9.5. Bảng trang nhiều cấp
Địa chỉ ảo 32 bit, bảng trang 2 cấp: 10 bit cấp 1, 10 bit cấp 2, còn lại là offset. Mỗi mục bảng trang chiếm 4
byte.
a. Kích thước trang và số trang của không gian địa chỉ ảo là bao nhiêu?
b. Phân tách địa chỉ ảo 0x00C07A10 thành p1, p2, d. Nếu trang này nằm ở khung 0x0005B thì địa chỉ vật lý
là gì?
c. Một tiến trình chỉ dùng 12 MB liên tục từ địa chỉ 0. So sánh bộ nhớ dành cho bảng trang khi dùng bảng 1
cấp và 2 cấp.
d. Khi không có TLB, một thao tác truy xuất dữ liệu cần mấy lần truy cập bộ nhớ?
7 / 17
```

## Trang 8

```text
Phần A. Câu hỏi – Week 10, Chương 8: Bộ nhớ ảo
Câu 10.1. Phân trang theo yêu cầu và lỗi trang
Kích thước trang là 1 KB (1024 byte). Tiến trình có 5 trang, bảng trang hiện tại:
Trang 0 1 2 3 4
Khung 5 – 9 7 –
Valid/invalid valid invalid valid valid invalid
Các trang invalid thuộc tiến trình nhưng đang ở trên đĩa.
a. Xác định kết quả khi tiến trình truy xuất các địa chỉ luận lý 1000, 1100, 2500, 5200.
b. Với truy xuất gây lỗi trang, trình bày các bước xử lý của hệ điều hành. Nếu trang được nạp vào khung 3
thì địa chỉ vật lý là bao nhiêu?
c. Nếu không còn khung trang trống thì các bước xử lý thay đổi thế nào?
Câu 10.2. Giải thuật thay trang FIFO, LRU, OPT
Tiến trình được cấp 4 khung trang, ban đầu đều trống. Chuỗi tham chiếu: 2, 1, 3, 2, 4, 1, 5, 2, 1, 3, 4, 5, 2, 3.
a. Vẽ bảng thay trang và đếm số lỗi trang theo FIFO, LRU, OPT.
b. Vì sao OPT được dùng để đánh giá các giải thuật khác dù khó cài đặt trong thực tế?
Câu 10.3. Nghịch lý Belady
Cho chuỗi tham chiếu: 2, 1, 3, 5, 4, 1, 4, 3, 2, 1, 3, 5, 4, 2. Các khung trang ban đầu đều trống.
a. Tính số lỗi trang của FIFO với 3 khung và 4 khung. Nhận xét.
b. Tính số lỗi trang của LRU với 3 khung và 4 khung. LRU có gặp nghịch lý Belady không? Vì sao?
Câu 10.4. Tập làm việc và thrashing
Tiến trình P có chuỗi tham chiếu trang (từ t = 1 đến t = 15): 1, 2, 1, 3, 2, 1, 5, 6, 5, 6, 5, 7, 5, 6, 7.
a. Với Δ = 5, xác định WS(t) và WSS(t) ngay sau lần tham chiếu tại t = 6, t = 11, t = 15.
b. Tại t = 11, xác định WS khi Δ = 2 và khi Δ = 10. Nhận xét về việc chọn Δ.
c. Hệ thống có m = 36 khung trang và 4 tiến trình với WSS lần lượt là 8, 14, 11, 10. Có xảy ra thrashing
không? Nên xử lý thế nào?
Câu 10.5. Tổng hợp: từ địa chỉ đến lỗi trang và cấp phát khung trang
Hệ thống có 75 khung trang dành cho ba tiến trình P1, P2, P3 có kích thước lần lượt 20, 50, 180 trang.
a. Tính số khung trang của mỗi tiến trình theo cách cấp phát bằng nhau và theo tỉ lệ. Nhận xét.
b. Một tiến trình khác có kích thước trang 512 byte, được cấp 3 khung trang (ban đầu trống) và truy xuất
lần lượt các địa chỉ 250, 1100, 260, 2300, 1500, 700, 2310. Viết chuỗi tham chiếu trang và tính số lỗi trang
theo LRU.
c. Khi đang chạy, tỷ lệ page fault của P1 rất cao còn của P2 rất thấp. Theo chiến lược cấp phát động, hệ
điều hành nên làm gì?
8 / 17
```
