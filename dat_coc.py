
"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối).
Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0.
Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Đếm số node bằng cách duyệt từ head."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def add_last(self, value):
        """Thêm value vào cuối danh sách."""
        new_node = Node(value)

        # Nếu danh sách đang rỗng
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lấy giá trị tại chỉ số index, đếm từ 0."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        current_index = 0

        while current is not None:
            if current_index == index:
                return current.value

            current = current.next
            current_index += 1

        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chèn value vào vị trí index, đếm từ 0."""
        total = self.count()

        if index < 0 or index > total:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        # Chèn vào đầu danh sách
        if index == 0:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            return

        # Tìm node đứng trước vị trí cần chèn
        previous = self.head
        for _ in range(index - 1):
            previous = previous.next

        # Nối node mới vào danh sách
        new_node.next = previous.next
        previous.next = new_node

        # Nếu chèn vào cuối, cập nhật tail
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node tại chỉ số index, trả về giá trị đã xóa."""
        total = self.count()

        if index < 0 or index >= total:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Xóa node đầu tiên
        if index == 0:
            removed = self.head
            self.head = self.head.next

            # Nếu danh sách hết phần tử
            if self.head is None:
                self.tail = None

            return removed.value

        # Tìm node đứng trước node cần xóa
        previous = self.head
        for _ in range(index - 1):
            previous = previous.next

        removed = previous.next

        # Bỏ qua node cần xóa
        previous.next = removed.next

        # Nếu xóa node cuối, cập nhật tail
        if removed == self.tail:
            self.tail = previous

        return removed.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Chuẩn hóa và kiểm tra mã khách."""
    code = text.strip().upper()

    # Kiểm tra định dạng KH và 3 chữ số
    if len(code) != 5 or code[:2] != "KH" or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    # Kiểm tra mã đã tồn tại
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next

    return code


def parse_position(text, largest):
    """Chuyển vị trí nhập vào thành số nguyên và kiểm tra giới hạn."""
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")

    return position


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)

    position = customers.count() + 1
    customers.add_last(code)

    return code, position


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí được chọn."""
    # Kiểm tra mã trước vị trí theo yêu cầu đề bài
    code = check_code(customers, text)

    # Vị trí chèn hợp lệ từ 1 đến n + 1
    position = parse_position(position_text, customers.count() + 1)

    # Chuyển vị trí từ cách đếm 1 sang chỉ số từ 0
    customers.insert_at(position - 1, code)

    return code, position


def cancel_at(customers, position_text):
    """Hủy suất theo vị trí; trả về (mã, vị trí)."""
    total = customers.count()

    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    position = parse_position(position_text, total)

    # Chuyển vị trí từ cách đếm 1 sang chỉ số từ 0
    code = customers.remove_at(position - 1)

    return code, position


def page(customers, start_text):
    """Lấy tối đa 3 khách từ vị trí bắt đầu."""
    total = customers.count()

    start = parse_position(start_text, total)

    result = []
    current = customers.head
    current_position = 1

    # Duyệt đến vị trí bắt đầu
    while current_position < start:
        current = current.next
        current_position += 1

    # Lấy tối đa 3 khách
    displayed = 0
    while current is not None and displayed < PAGE_SIZE:
        result.append((current_position, current.value))

        current = current.next
        current_position += 1
        displayed += 1

    return result
