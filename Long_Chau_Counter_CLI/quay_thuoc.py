class DrugArray:
    """Mảng động lưu thuốc dưới dạng [mã thuốc, tên thuốc, số hộp]."""

    def __init__(self, capacity=1):
        if not isinstance(capacity, int) or capacity < 1:
            raise ValueError("Capacity phải là số nguyên dương.")
        self._data = [None] * capacity
        self.size = 0
        self.capacity = capacity
        self.copies = 0
        self.checks = 0

    def _resize(self):
        """Tăng gấp đôi vùng lưu trữ và chép các phần tử đang dùng."""
        new_capacity = self.capacity * 2
        new_data = [None] * new_capacity
        for i in range(self.size):
            new_data[i] = self._data[i]
            self.copies += 1
        self._data = new_data
        self.capacity = new_capacity

    def append(self, item):
        """Thêm một thuốc vào cuối mảng; tự tăng capacity khi đầy."""
        if self.size == self.capacity:
            self._resize()
        self._data[self.size] = item
        self.size += 1

    def find(self, code):
        """Tìm mã thuốc không phân biệt chữ hoa/thường.

        Trả về (vị_trí, thuốc) hoặc (None, None). Mỗi phép so sánh mã
        được tính vào checks.
        """
        self.checks = 0
        normalized_code = str(code).strip().upper()
        for i in range(self.size):
            self.checks += 1
            if self._data[i][0].upper() == normalized_code:
                return i, self._data[i]
        return None, None

    def items(self):
        """Trả về các thuốc đang dùng, không bao gồm những ô None."""
        for i in range(self.size):
            yield self._data[i]

    def get(self, index):
        if not isinstance(index, int) or index < 0 or index >= self.size:
            raise IndexError("Vị trí thuốc không hợp lệ.")
        return self._data[index]


def make_shelf():
    """Tạo quầy thuốc mẫu gồm ba mặt hàng."""
    shelf = DrugArray()
    shelf.append(["LC101", "Panadol Extra", 24])
    shelf.append(["LC102", "Berberin", 15])
    shelf.append(["LC103", "Vitamin C 500mg", 40])
    return shelf


def normalize_code(code):
    """Chuẩn hóa và kiểm tra mã thuốc dạng LC theo sau bởi chữ số."""
    if not isinstance(code, str):
        return None
    code = code.strip().upper()
    if len(code) < 4 or not code.startswith("LC") or not code[2:].isdigit():
        return None
    return code


def validate_quantity(quantity):
    """Chuyển số hộp thành số nguyên dương; trả về None nếu không hợp lệ."""
    if isinstance(quantity, bool):
        return None
    try:
        value = int(str(quantity).strip())
    except (TypeError, ValueError):
        return None
    if str(quantity).strip() != str(value) or value <= 0:
        return None
    return value


def add_drug(shelf, code, name, quantity):
    """Nhập thuốc. Trả về (thành_công, thông_báo). Không in/nhập tại đây."""
    normalized_code = normalize_code(code)
    amount = validate_quantity(quantity)
    if normalized_code is None:
        return False, "Mã thuốc không hợp lệ."
    if amount is None:
        return False, "Số hộp phải là số nguyên dương."

    index, drug = shelf.find(normalized_code)
    if drug is not None:
        drug[2] += amount
        return True, f"Đã cộng thêm {normalized_code}: còn {drug[2]} hộp."

    if not isinstance(name, str) or not name.strip():
        return False, "Tên thuốc không được để trống."
    shelf.append([normalized_code, name.strip(), amount])
    return True, f"Đã thêm mới {normalized_code}: còn {amount} hộp."


def search_drug(shelf, code):
    """Tra cứu và trả về thông báo theo đúng số phép so sánh."""
    normalized_code = normalize_code(code)
    if normalized_code is None:
        shelf.checks = 0
        return f"Không có thuốc này (so sánh {shelf.checks} mã)."
    index, drug = shelf.find(normalized_code)
    if drug is None:
        return f"Không có thuốc này (so sánh {shelf.checks} mã)."
    return (
        f"Vị trí {index + 1}: {drug[1]}, còn {drug[2]} hộp "
        f"(so sánh {shelf.checks} mã)."
    )


def sell_drug(shelf, code, quantity):
    """Bán thuốc, không cho phép số lượng bán vượt tồn kho."""
    normalized_code = normalize_code(code)
    amount = validate_quantity(quantity)
    if normalized_code is None:
        return False, "Mã thuốc không hợp lệ."
    if amount is None:
        return False, "Số hộp phải là số nguyên dương."

    _, drug = shelf.find(normalized_code)
    if drug is None:
        return False, "Không có thuốc này."
    if amount > drug[2]:
        return False, f"Không đủ số hộp. Hiện còn {drug[2]} hộp."
    drug[2] -= amount
    return True, f"Đã bán {amount} hộp {normalized_code}: còn {drug[2]} hộp."
