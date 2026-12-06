def make_orders():
    """Tạo danh sách 9 đơn mẫu; mỗi đơn gồm [mã đơn, trạng thái, số tiền]."""
    return [
        ["PC1001", "MOI", 150000],
        ["PC1001", "MOI", 150000],
        ["PC1002", "HUY", 220000],
        ["PC1003", "MOI", 180000],
        ["PC1003", "MOI", 180000],
        ["PC1004", "HUY", 95000],
        ["PC1005", "MOI", 310000],
        ["PC1005", "MOI", 310000],
        ["PC1006", "MOI", 275000],
    ]


def normalize_code(code):
    """Chuẩn hóa mã PC theo sau bởi đúng 4 chữ số."""
    if not isinstance(code, str):
        return None
    normalized = code.strip().upper()
    if len(normalized) != 6 or not normalized.startswith("PC"):
        return None
    if not normalized[2:].isdigit():
        return None
    return normalized


def validate_amount(amount):
    """Trả về số tiền nguyên dương hoặc None nếu dữ liệu không hợp lệ."""
    if isinstance(amount, bool):
        return None
    try:
        value = int(str(amount).strip())
    except (TypeError, ValueError):
        return None
    if str(amount).strip() != str(value) or value <= 0:
        return None
    return value


def receive_order(orders, code, amount):
    """Nhận một đơn mới; trả về (thành_công, thông_báo)."""
    normalized = normalize_code(code)
    if normalized is None:
        return False, "Mã đơn không hợp lệ."
    value = validate_amount(amount)
    if value is None:
        return False, "Số tiền phải là số nguyên dương."
    orders.append([normalized, "MOI", value])
    return True, f"Đã nhận đơn {normalized}."


def cancel_order(orders, code):
    """Chuyển tất cả đơn MOI có mã tương ứng thành HUY."""
    normalized = normalize_code(code)
    if normalized is None:
        return False, "Mã đơn không hợp lệ."
    changed = 0
    for order in orders:
        if order[0] == normalized and order[1] == "MOI":
            order[1] = "HUY"
            changed += 1
    if changed == 0:
        return False, "Không tìm thấy đơn MOI cần hủy."
    return True, f"Đã hủy {changed} đơn."


def compact(orders):
    """Dồn đơn MOI lên đầu tại chỗ, giữ thứ tự và trả về số lần gán phần tử."""
    write_index = 0
    assignments = 0

    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            if write_index != read_index:
                orders[write_index] = orders[read_index]
                assignments += 1
            write_index += 1

    # Xóa phần đuôi đã được dồn một lần, không dịch phần tử phía sau.
    del orders[write_index:]
    return assignments


def drop_cancelled(orders):
    """Bỏ tất cả đơn HUY tại chỗ; trả về số đơn đã bỏ."""
    old_size = len(orders)
    compact(orders)
    return old_size - len(orders)


def merge_duplicates(orders):
    """Gộp các đơn trùng mã liền nhau, giữ đơn đầu mỗi nhóm."""
    if len(orders) < 2:
        return 0

    write_index = 1
    removed = 0
    for read_index in range(1, len(orders)):
        if orders[read_index][0] == orders[write_index - 1][0]:
            removed += 1
        else:
            if write_index != read_index:
                orders[write_index] = orders[read_index]
            write_index += 1

    del orders[write_index:]
    return removed


def reverse_in_place(orders):
    """Đảo danh sách tại chỗ bằng cách hoán đổi hai đầu."""
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
