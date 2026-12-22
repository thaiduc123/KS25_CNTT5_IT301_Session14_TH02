# Phân tích và thiết kế: bán hàng Phúc Long

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thực đơn | Không cần nhập | In mã món, tên món và giá tiền | Không có |
| Bán món | Mã món (`str`), số ly (`str`) | In tên món và tổng số ly đã bán trong ca | Mã không tồn tại: `Không có món <MÃ>`; số ly nhỏ hơn 1, lớn hơn 20 hoặc không phải số nguyên: `Số ly phải từ 1 đến 20` |
| Thống kê ca | Không cần nhập | In số ly, doanh thu của từng món theo thứ tự thực đơn và tổng doanh thu | Chưa bán món nào: vẫn in `Tổng doanh thu: 0đ` |
| Món bán chạy nhất | Không cần nhập | In tên món bán chạy nhất và số ly đã bán | Chưa bán món nào: `Ca này chưa bán món nào`; nếu nhiều món bằng số ly cao nhất thì in tất cả |
| Thoát | Lựa chọn `5` | In `Đã chốt ca. Tạm biệt!` và kết thúc chương trình | Nhập lựa chọn ngoài 1 đến 5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Các bẫy cần xử lý

- Mã món có thể chứa chữ thường hoặc khoảng trắng ở đầu, cuối. Cần dùng `strip().upper()` để chuẩn hóa.
- Mã món không có trong thực đơn thì báo lỗi và không thay đổi `sales`.
- Số ly phải là số nguyên từ 1 đến 20.
- Không chấp nhận số ly bằng 0, số âm, lớn hơn 20, số thập phân hoặc chữ.
- Khi nhập số ly sai, không được cập nhật `sales`.
- Khi chưa bán món nào, thống kê vẫn in tổng doanh thu bằng 0đ.
- Khi chưa bán món nào, chức năng tìm món bán chạy nhất phải báo lỗi.
- Nếu nhiều món có cùng số ly bán cao nhất, phải trả về tất cả món đó theo thứ tự thực đơn.

## 2. Luồng chương trình

### Bước 1: Khởi tạo

- Gọi `make_menu()` để tạo thực đơn.
- Tạo dict `sales = {}` để lưu số lượng đã bán của từng món trong ca.
- Hiển thị menu chức năng.

### Bước 2: Xem thực đơn

- Duyệt các món trong `menu`.
- In mã món, tên món và giá tiền đã định dạng.

### Bước 3: Bán món

- Nhập mã món và số ly.
- Chuẩn hóa mã món bằng `strip().upper()`.
- Kiểm tra mã món có tồn tại trong `menu` không.
  - Nếu không tồn tại, báo lỗi.
- Chuyển số ly sang kiểu `int`.
  - Nếu không chuyển đổi được, báo lỗi.
- Kiểm tra số ly nằm trong khoảng từ 1 đến 20.
  - Nếu không hợp lệ, báo lỗi.
- Nếu món chưa có trong `sales`, khởi tạo số lượng bằng 0.
- Cộng số ly vừa bán vào số lượng cũ.
- Trả về tên món và tổng số ly đã bán trong ca.

### Bước 4: Thống kê ca

- Khởi tạo `total = 0`.
- Duyệt các món theo thứ tự trong `menu`.
- Nếu món có trong `sales`:
  - Lấy số lượng đã bán.
  - Tính doanh thu bằng số lượng nhân giá bán.
  - In tên món, số ly và doanh thu.
  - Cộng doanh thu vào `total`.
- In tổng doanh thu của ca.

### Bước 5: Tìm món bán chạy nhất

- Nếu `sales` rỗng, báo lỗi `Ca này chưa bán món nào`.
- Tìm số lượng bán lớn nhất bằng `max(sales.values())`.
- Duyệt thực đơn để lấy tên tất cả món có số lượng bằng số lượng lớn nhất.
- Trả về danh sách tên món và số lượng bán cao nhất.

### Bước 6: Thoát

- Nếu người dùng chọn `5`, in thông báo chốt ca.
- Kết thúc vòng lặp và chương trình.

## 3. Dict sales sau từng lần bán

Theo màn hình kiểm thử, các lần bán hợp lệ là:

| Lần bán | Mã món | Số ly bán thêm | sales sau lần bán |
|---|---|---:|---|
| 1 | TD02 | 2 | `{"TD02": 2}` |
| 2 | CF03 | 3 | `{"TD02": 2, "CF03": 3}` |
| 3 | TD02 | 1 | `{"TD02": 3, "CF03": 3}` |

Các lần nhập `XX99` và số ly `25` không hợp lệ nên không làm thay đổi dict `sales`.

Sau lần bán thứ ba:

- Trà đào: 3 ly × 50.000đ = 150.000đ.
- Cà phê sữa: 3 ly × 45.000đ = 135.000đ.
- Tổng doanh thu: 285.000đ.
- Hai món đồng hạng bán chạy nhất, mỗi món 3 ly.

Lưu ý: Dict `sales` chỉ lưu mã món và số lượng bán, không lưu từng lần bán riêng lẻ.

## 4. So sánh list các lần bán và dict đếm

Giả sử có `n` lần bán trong ca và `m` món trong thực đơn.

| Tiêu chí | Cách cũ: List các lần bán | Cách mới: Dict đếm |
|---|---|---|
| Cách lưu | Lưu từng lần bán thành một phần tử trong list | Lưu mã món và tổng số ly đã bán |
| Khi bán một món | Thêm một phần tử vào list | Tìm mã món và cộng số lượng |
| Thời gian mỗi lần bán | O(1) nếu chỉ thêm vào cuối list | O(1) trung bình khi truy cập dict |
| Dung lượng lưu trữ | O(n), vì lưu toàn bộ n lần bán | O(m), với m là số món đã bán |
| Thống kê cuối ca | Phải duyệt n lần bán để đếm từng món, sau đó có thể duyệt thực đơn | Duyệt m món trong thực đơn để lấy số lượng và tính doanh thu |
| Thời gian thống kê | O(n + m) nếu đếm bằng dict phụ; O(n × m) nếu duyệt list riêng cho từng món | O(m) |
| Tìm món bán chạy nhất | Cần đếm số lần xuất hiện rồi tìm giá trị lớn nhất | O(nếu duyệt dict) hoặc O(m nếu duyệt thực đơn) |

### Kết luận

- Cách dùng list phù hợp khi cần lưu lại lịch sử chi tiết của từng lần bán.
- Cách dùng dict phù hợp khi mục tiêu chính là theo dõi tổng số lượng của từng món.
- Với dict, mỗi lần bán chỉ cần cập nhật số lượng theo mã món, không cần duyệt toàn bộ danh sách bán.
- Thống kê cuối ca chỉ cần duyệt thực đơn một lần, giúp giảm thời gian xử lý.
- Trong bài này, dùng dict `sales` giúp chương trình gọn hơn và đáp ứng yêu cầu xử lý 100.000 lần bán trong thời gian ngắn.