# PHÂN TÍCH – PHARMACITY ORDER CLEANUP CLI

## 1. Cấu trúc dữ liệu và Input/Output

Mỗi đơn có dạng `[mã đơn, trạng thái, số tiền]`; trạng thái là `MOI` hoặc
`HUY`. Danh sách giữ thứ tự thời gian nhận đơn.

### Chức năng 1 – Xem danh sách
- Input: danh sách đơn hiện tại.
- Output: số thứ tự, mã đơn, trạng thái và số tiền từng đơn.
- Danh sách rỗng: in `Danh sách đơn trống.`

### Chức năng 2 – Nhận đơn
- Input: mã đơn và số tiền.
- Mã hợp lệ: `PC` viết hoa/ thường đều được, theo sau đúng 4 chữ số.
- Số tiền phải là số nguyên dương.
- Thành công: thêm `[mã đã chuẩn hóa, "MOI", số tiền]` vào cuối và in
  `Đã nhận đơn <mã>.`
- Sai mã: `Mã đơn không hợp lệ.`
- Sai số tiền: `Số tiền phải là số nguyên dương.`
- Dữ liệu sai không làm thay đổi danh sách.

### Chức năng 3 – Hủy đơn
- Input: mã đơn.
- Tất cả đơn có mã tương ứng và trạng thái `MOI` được đổi thành `HUY`.
- Thành công: `Đã hủy <k> đơn.`
- Mã sai: `Mã đơn không hợp lệ.`
- Không có đơn MOI tương ứng (không tồn tại hoặc đã hủy):
  `Không tìm thấy đơn MOI cần hủy.`

### Chức năng 4 – Dọn danh sách
Menu phụ có ba thao tác:
1. Bỏ đơn HUY: `Đã bỏ <k> đơn hủy. Còn <n> đơn.`
2. Gộp đơn trùng liền nhau, so sánh mã đơn và giữ đơn đầu nhóm:
   `Đã gộp <k> đơn trùng. Còn <n> đơn.`
3. Đảo thứ tự bằng hai chỉ số: `Đã đảo thứ tự danh sách.`
Lựa chọn phụ ngoài 1–3: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`

### Chức năng 5 – Thoát
- Input: lựa chọn 5.
- Output: `Đã thoát chương trình.`

Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình (mã giả)

1. Tạo danh sách bằng `make_orders()`.
2. Lặp hiển thị menu chính và nhận lựa chọn.
3. Lựa chọn 1: hiển thị danh sách.
4. Lựa chọn 2: đọc mã và số tiền, gọi `receive_order`.
5. Lựa chọn 3: đọc mã, gọi `cancel_order`.
6. Lựa chọn 4: hiển thị menu phụ; gọi một trong ba hàm dọn.
7. Lựa chọn 5: kết thúc.
8. Lựa chọn không hợp lệ: in thông báo và tiếp tục.

Các hàm nghiệp vụ trong `don_thuoc.py` không gọi `input()` hoặc `print()`.

## 3. Chạy tay compact trên 9 đơn mẫu

Danh sách ban đầu (chỉ số 0 đến 8):
- 0 PC1001 MOI
- 1 PC1001 MOI
- 2 PC1002 HUY
- 3 PC1003 MOI
- 4 PC1003 MOI
- 5 PC1004 HUY
- 6 PC1005 MOI
- 7 PC1005 MOI
- 8 PC1006 MOI

`compact` đọc từ trái sang phải, chỉ ghi khi gặp MOI. `write` là vị trí kế
tiếp cần ghi. Nếu `write == read`, phần tử đã ở đúng vị trí nên không cần gán.

| Bước | read | Phần tử đọc | write trước | Hành động | List sau bước (đuôi chưa cắt có thể còn bản sao) |
|---:|---:|---|---:|---|---|
| 0 | - | - | 0 | Ban đầu | 1001, 1001, 1002H, 1003, 1003, 1004H, 1005, 1005, 1006 |
| 1 | 0 | 1001 MOI | 0 | Không gán; write=1 | như ban đầu |
| 2 | 1 | 1001 MOI | 1 | Không gán; write=2 | như ban đầu |
| 3 | 2 | 1002 HUY | 2 | Bỏ qua | như ban đầu |
| 4 | 3 | 1003 MOI | 2 | Gán orders[2]; write=3 | 1001, 1001, 1003, 1003, 1003, 1004H, 1005, 1005, 1006 |
| 5 | 4 | 1003 MOI | 3 | Gán orders[3]; write=4 | 1001, 1001, 1003, 1003, 1003, 1004H, 1005, 1005, 1006 |
| 6 | 5 | 1004 HUY | 4 | Bỏ qua | như bước 5 |
| 7 | 6 | 1005 MOI | 4 | Gán orders[4]; write=5 | 1001, 1001, 1003, 1003, 1005, 1005, 1005, 1005, 1006 |
| 8 | 7 | 1005 MOI | 5 | Gán orders[5]; write=6 | 1001, 1001, 1003, 1003, 1005, 1005, 1005, 1005, 1006 |
| 9 | 8 | 1006 MOI | 6 | Gán orders[6]; write=7 | 1001, 1001, 1003, 1003, 1005, 1005, 1006, 1005, 1006 |

Có 5 phép gán phần tử vào vị trí khác. Cuối cùng `del orders[7:]` cắt
phần đuôi một lần, danh sách còn 7 đơn MOI theo đúng thứ tự ban đầu.
Lưu ý: số phép gán là 5; sau đó thao tác xóa lát cắt chỉ loại bỏ đuôi.

## 4. So sánh hai cách bỏ đơn hủy

### Xóa bằng remove trong vòng lặp
Mỗi lần `remove` phải tìm phần tử và dịch các phần tử phía sau sang trái.
Nếu có k phần tử bị xóa trong danh sách n phần tử, tổng số phần tử dịch
có thể lên đến O(n²) trong trường hợp xấu; danh sách lớn dễ chậm.

### Dồn tại chỗ bằng compact
Dùng hai chỉ số `read_index` và `write_index`. Mỗi phần tử được đọc đúng
một lần; đơn MOI được ghi tối đa một lần. Sau vòng lặp, xóa phần đuôi
bằng một thao tác `del orders[write_index:]`.
Thời gian O(n), bộ nhớ phụ O(1), giữ nguyên thứ tự các đơn MOI.

### Vì sao del ở cuối được chấp nhận?
Các phần tử cần giữ đã nằm liên tục ở đầu danh sách. `del orders[k:]`
chỉ cắt phần đuôi, không phải dịch các phần tử còn lại về trái; thực hiện
một lần sau lượt dồn nên không phá vỡ tính O(n).

## 5. Các thuật toán còn lại và Big-O

- `merge_duplicates`: một lượt đọc/ghi, chỉ so mã hiện tại với mã của nhóm
  cuối đã giữ; `A, B, A` không bị gộp. O(n) thời gian, O(1) bộ nhớ phụ.
- `reverse_in_place`: hoán đổi phần tử ở hai đầu rồi tiến hai chỉ số vào
  giữa. Không dùng `reverse`, slicing đảo hoặc `reversed`. O(n) thời gian,
  O(1) bộ nhớ phụ; danh sách 0 hoặc 1 phần tử không đổi.
- `compact` / `drop_cancelled`: O(n) thời gian, O(1) bộ nhớ phụ.
- `receive_order`: O(1) trung bình cho thêm cuối; `cancel_order`: O(n).

## 6. Các bẫy dữ liệu

- Giữ thứ tự: compact chỉ ghi đơn MOI theo thứ tự đọc.
- Chỉ gộp liền nhau: chỉ so mã với phần tử cuối của nhóm đã giữ.
- Danh sách rỗng/một đơn: vòng lặp đảo không chạy hoặc chỉ có một phần tử.
- 200.000 đơn: compact đọc mỗi đơn một lần, không xóa giữa danh sách.
- Mã và số tiền sai: hàm nghiệp vụ trả thông báo, không thay đổi dữ liệu.
