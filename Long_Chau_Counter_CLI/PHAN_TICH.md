# PHÂN TÍCH – LONG CHAU COUNTER CLI

## 1. Mô hình dữ liệu

Mỗi thuốc được lưu dưới dạng `[mã thuốc, tên thuốc, số hộp]`.
`DrugArray` sử dụng vùng `_data = [None] * capacity`, `size` là số thuốc
đang lưu, `capacity` là số ô đã cấp phát và `copies` là tổng số phần tử
được chép trong các lần tăng vùng nhớ. Các ô từ `size` đến `capacity - 1`
là ô trống, không phải thuốc.

## 2. Input/Output của từng chức năng

### Chức năng 1 – Xem quầy thuốc
- Input: không có.
- Output: mỗi thuốc một dòng theo thứ tự lưu; dòng cuối hiển thị
  `Đang lưu <size>/<capacity> ô, đã chép <copies> lần`.
- Trường hợp quầy có ô trống: chỉ duyệt từ 0 đến `size - 1`, bỏ qua các ô
  `None`.

### Chức năng 2 – Nhập thuốc
- Input: mã thuốc, tên thuốc, số hộp.
- Mã đã tồn tại (không phân biệt hoa/thường): cộng số hộp vào thuốc cũ,
  không đổi tên; in `Đã cộng thêm <mã>: còn <n> hộp.`
- Mã mới hợp lệ: yêu cầu tên không trống, thêm vào cuối; in
  `Đã thêm mới <mã>: còn <n> hộp.`
- Mã sai dạng: `Mã thuốc không hợp lệ.`
- Số hộp không phải số nguyên dương: `Số hộp phải là số nguyên dương.`
- Tên trống với mã mới: `Tên thuốc không được để trống.`
- Dữ liệu không hợp lệ không làm thay đổi quầy.

### Chức năng 3 – Tra cứu thuốc
- Input: mã thuốc.
- Có thuốc: in `Vị trí <i>: <tên>, còn <n> hộp (so sánh <k> mã).`
  Vị trí hiển thị bắt đầu từ 1.
- Không có thuốc: in `Không có thuốc này (so sánh <k> mã).`
- Bộ đếm `checks` được đặt lại trước mỗi lần tìm.

### Chức năng 4 – Bán thuốc
- Input: mã thuốc và số hộp cần bán.
- Mã không hợp lệ, số lượng không hợp lệ hoặc không tìm thấy thuốc:
  thông báo lỗi tương ứng, không đổi quầy.
- Số lượng bán lớn hơn tồn kho: từ chối bán và giữ nguyên tồn kho.
- Bán hợp lệ: trừ số hộp và thông báo số hộp còn lại.

### Chức năng 5 – Thoát
- Input: lựa chọn `5`.
- Output: `Đã thoát chương trình.` và kết thúc vòng lặp.

## 3. Luồng chương trình (mã giả)

1. Tạo quầy bằng `make_shelf()`.
2. Lặp hiển thị menu và đọc lựa chọn.
3. Nếu chọn 1, duyệt và hiển thị các thuốc.
4. Nếu chọn 2, đọc ba trường và gọi `add_drug`.
5. Nếu chọn 3, đọc mã và gọi `search_drug`.
6. Nếu chọn 4, đọc mã, số hộp và gọi `sell_drug`.
7. Nếu chọn 5, kết thúc.
8. Nếu lựa chọn khác, in thông báo menu không hợp lệ rồi tiếp tục.

Các hàm nghiệp vụ trong `quay_thuoc.py` không gọi `input()` hoặc `print()`.

## 4. Bảng size, capacity, copies sau mỗi lần thêm

Capacity ban đầu bằng 1; khi `size == capacity`, vùng mới có capacity gấp đôi.
`copies` tăng đúng bằng số phần tử đang dùng tại thời điểm chép.

| Lần thêm | size | capacity | copies |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép sau 9 lần thêm là `1 + 2 + 4 + 8 = 15`.
Với n lần thêm, tổng số lần chép nhỏ hơn 2n (theo cấp số nhân).
Do đó chi phí chép trung bình trên mỗi lần thêm là hằng số; `append` có
độ phức tạp khấu hao O(1).

## 5. Số lần so sánh của find

Với n thuốc:
- Mã ở đầu: 1 phép so sánh.
- Mã ở cuối: n phép so sánh.
- Mã không tồn tại: n phép so sánh.

`checks` chỉ đếm phép so sánh mã, không đếm các phép kiểm tra chỉ số.

## 6. Big-O

| Hàm | Trường hợp | Big-O |
|---|---|---|
| `append` | Còn ô trống | O(1) |
| `append` | Phải tăng vùng và chép n phần tử | O(n) |
| `append` | Khấu hao qua nhiều lần thêm | O(1) |
| `find` | Tìm tuyến tính | O(n) |
| `items` | Duyệt size phần tử đang dùng | O(n) |
| `_resize` | Chép size phần tử | O(n) |

## 7. Lưu ý

Bộ mã thuốc trong bản triển khai này được kiểm tra theo dạng `LC` theo sau
bởi ít nhất hai chữ số. Nếu bộ kiểm tra của bài cung cấp docstring với
quy tắc hoặc thông báo lỗi khác, cần ưu tiên đúng quy tắc trong file gốc.
