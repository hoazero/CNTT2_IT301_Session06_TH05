# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sao kê gần nhất | `k` (số nguyên dương) | In tối đa k giao dịch mới nhất theo thứ tự mới nhất trước. Mỗi giao dịch có dạng `mã | nội dung | +/-tiền`. | k không phải số nguyên hoặc k không hợp lệ: thông báo lỗi theo quy định. k lớn hơn số giao dịch: in toàn bộ lịch sử. Lịch sử rỗng: không in giao dịch. |
| 2. Ghi giao dịch | Nội dung (chuỗi), số tiền (chuỗi chuyển thành số nguyên) | Tự sinh mã giao dịch tiếp theo và thông báo đã ghi giao dịch thành công. | Nội dung trống: `Lỗi: Nội dung không được để trống`. Số tiền bằng 0, -0, số thập phân, chữ hoặc chỉ có dấu: `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)`. |
| 3. Quan sát dung lượng list | `n` (số nguyên từ 1 đến 100) | In các mốc số phần tử và dung lượng list bằng `sys.getsizeof()` mỗi khi dung lượng thay đổi. | n không phải số nguyên hoặc nằm ngoài khoảng 1–100: thông báo lỗi theo quy định. |
| 4. Đo bản cũ và bản mới | Không cần nhập dữ liệu | Đo thời gian chạy `statement_slow` và `latest_first` với n lần lượt là 20.000, 40.000 và 80.000. | Nếu có lỗi khi đo hoặc xử lý dữ liệu thì thông báo lỗi, không làm chương trình bị dừng. |
| 5. Thoát | Không có | In thông báo kết thúc và dừng chương trình. | Không có. |
| Menu chính | Lựa chọn từ 1 đến 5 (số nguyên) | Gọi chức năng tương ứng với lựa chọn. | Nhập chữ, số ngoài khoảng hoặc lựa chọn không hợp lệ: thông báo lỗi và hiển thị lại menu. |

## 2. Luồng chương trình

### Bước 1: Khởi tạo dữ liệu

- Gọi `make_txs()` để tạo 5 giao dịch mẫu.
- Lưu các giao dịch vào một list theo thứ tự cũ trước, mới sau.
- Mỗi giao dịch có cấu trúc `[mã, nội dung, số tiền]`.

### Bước 2: Hiển thị menu

In menu gồm 5 chức năng và yêu cầu người dùng nhập lựa chọn.

### Bước 3: Xử lý chức năng

**Chức năng 1 – Xem sao kê gần nhất:**

1. Nhập số lượng giao dịch k.
2. Kiểm tra dữ liệu nhập.
3. Gọi hàm `latest_first()` để tạo danh sách mới nhất trước.
4. Lấy tối đa k giao dịch.
5. Định dạng số tiền có dấu + hoặc - và dấu chấm phân cách hàng nghìn.
6. In từng giao dịch.

**Chức năng 2 – Ghi giao dịch:**

1. Nhập nội dung giao dịch.
2. Nhập số tiền.
3. Kiểm tra nội dung không được để trống.
4. Kiểm tra số tiền phải là số nguyên khác 0.
5. Sinh mã giao dịch tiếp theo.
6. Thêm giao dịch vào cuối list bằng `append()`.
7. Thông báo kết quả.

**Chức năng 3 – Quan sát dung lượng list:**

1. Nhập n trong khoảng 1–100.
2. Tạo một list rỗng.
3. Lấy dung lượng ban đầu bằng `sys.getsizeof()`.
4. Lần lượt thêm n phần tử bằng `append()`.
5. Sau mỗi lần thêm, kiểm tra dung lượng list.
6. Chỉ lưu lại mốc khi dung lượng thay đổi.
7. In bảng kết quả.

**Chức năng 4 – Đo hiệu năng:**

1. Tạo dữ liệu với 20.000 giao dịch.
2. Đo thời gian chạy `statement_slow`.
3. Đo thời gian chạy `latest_first`.
4. Lặp lại với 40.000 và 80.000 giao dịch.
5. In bảng so sánh thời gian thực hiện.

**Chức năng 5 – Thoát:**

- In thông báo kết thúc.
- Dừng vòng lặp menu.

### Bước 4: Xử lý lỗi

Nếu người dùng nhập dữ liệu không hợp lệ, chương trình thông báo lỗi và quay lại menu hoặc yêu cầu nhập lại tùy chức năng. Không để lỗi nhập liệu làm chương trình bị dừng đột ngột.

## 3. insert(0) và đọc từ cuối

### 3.1. Phân tích số phần tử bị dịch

Với `statement_slow`, mỗi lần gọi `insert(0, ...)`, các phần tử đã có trong list phải dịch sang vị trí kế tiếp.

Khi có n giao dịch, tổng số phần tử phải dịch là:

0 + 1 + 2 + ... + (n - 1)

Công thức:

**Số phần tử bị dịch = n × (n - 1) / 2**

Ví dụ với 5 giao dịch:

0 + 1 + 2 + 3 + 4 = 10 lần dịch chuyển phần tử.

Với 80.000 giao dịch:

80.000 × 79.999 / 2 = 3.199.960.000 lần dịch chuyển phần tử.

Điều này khiến phương pháp cũ chậm khi lịch sử giao dịch tăng lên.

### 3.2. So sánh độ phức tạp

| Tiêu chí | statement_slow | latest_first |
|---|---|---|
| Cách thực hiện | Dùng `insert(0, ...)` | Đọc list từ cuối về đầu và dùng `append()` |
| Số lần duyệt | n lần | n lần |
| Số phần tử phải dịch | n(n-1)/2 | 0 |
| Độ phức tạp thời gian | O(n²) | O(n) |
| Độ phức tạp bộ nhớ | O(n) | O(n) |
| Thay đổi lịch sử ban đầu | Không | Không |

### 3.3. Kết quả benchmark

Phiên bản Python: **Điền phiên bản Python đang sử dụng.**

Máy đo: **Điền tên máy tính đang sử dụng.**

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---:|---:|---:|
| 20.000 | Điền kết quả | Điền kết quả |
| 40.000 | Điền kết quả | Điền kết quả |
| 80.000 | Điền kết quả | Điền kết quả |

### 3.4. Nhận xét

- Khi số giao dịch tăng gấp đôi, thời gian chạy của `statement_slow` có xu hướng tăng khoảng 4 lần do độ phức tạp O(n²).
- Thời gian chạy của `latest_first` có xu hướng tăng khoảng 2 lần do độ phức tạp O(n).
- Thời gian thực tế có thể khác nhau tùy cấu hình máy tính, phiên bản Python và tình trạng hệ thống.
- `latest_first` phù hợp hơn với lịch sử giao dịch lớn vì chỉ duyệt dữ liệu một lần và không phải dịch chuyển các phần tử trong list.

## 4. Mốc dung lượng list (n = 40)

### 4.1. Bảng kết quả

Bảng dưới đây là các mốc tham khảo thường gặp trên CPython 64-bit. Cần chạy `capacity_steps(40)` trên máy thực tế để lấy số liệu chính xác.

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---:|---:|---:|
| 0 | 56 | - |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

### 4.2. Nhận xét về dung lượng list

- Khi list còn rỗng, dung lượng ban đầu là 56 byte trên môi trường tham khảo.
- Khi thêm phần tử bằng `append()`, dung lượng không tăng sau mỗi lần thêm.
- Python cấp phát thêm vùng nhớ theo từng đợt để dự phòng cho các phần tử tiếp theo.
- Khi số phần tử vượt quá sức chứa hiện tại, Python cấp phát một vùng nhớ mới lớn hơn và chuyển các tham chiếu phần tử sang vùng nhớ đó.
- Vì vậy, `getsizeof()` chỉ thay đổi tại một số mốc nhất định chứ không tăng đều theo từng phần tử.

### 4.3. Vì sao append tính trung bình vẫn nhanh?

Thao tác `append()` thông thường chỉ cần thêm phần tử vào vị trí trống tiếp theo nên có độ phức tạp O(1).

Tuy nhiên, đôi khi list đã hết vùng nhớ dự phòng. Python phải cấp phát vùng nhớ mới lớn hơn và sao chép các tham chiếu phần tử cũ sang vùng nhớ mới. Lần thêm đó có thể tốn O(n).

Nhưng việc cấp phát lại không xảy ra sau mỗi lần thêm phần tử. Python dự phòng thêm dung lượng để giảm số lần phải cấp phát và sao chép.

Vì vậy, xét trên nhiều lần thêm liên tiếp, `append()` có độ phức tạp trung bình khấu hao là **O(1)**.

Đây là lý do phương pháp đọc từ cuối và sử dụng `append()` có hiệu năng tốt hơn nhiều so với việc liên tục sử dụng `insert(0, ...)` để tạo sao kê.