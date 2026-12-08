# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem toàn bộ danh sách | Lựa chọn (str) | Danh sách khách và tổng số khách | Lựa chọn không hợp lệ |
| Xem một trang | Vị trí bắt đầu (str) | Tối đa 3 khách, kèm vị trí | Vị trí phải là số nguyên; Vị trí phải từ 1 đến n |
| Khách đặt cọc | Mã khách (str) | Đã nhận cọc của KHxxx, vị trí n+1 | Mã khách phải có dạng KH và 3 chữ số; Khách KHxxx đã có trong danh sách |
| Chèn khách ưu tiên | Mã khách (str), vị trí (str) | Đã chèn khách KHxxx vào vị trí k | Mã không hợp lệ hoặc bị trùng; Vị trí phải là số nguyên; Vị trí phải từ 1 đến n+1 |
| Hủy suất | Vị trí (str) | Đã hủy suất KHxxx ở vị trí k | Danh sách đặt cọc đang trống; Vị trí phải là số nguyên; Vị trí phải từ 1 đến n |
| Thoát | Lựa chọn (str) | Đã thoát chương trình | Không có |

Trong đó:
- n: số khách hiện có trong danh sách.
- k: vị trí người dùng muốn thao tác.
- Mã khách có dạng KH và 3 chữ số, ví dụ: KH101.

## 2. Luồng chương trình

1. Khởi tạo danh sách đặt cọc gồm KH101 đến KH105.
2. Hiển thị menu chính.
3. Người dùng nhập lựa chọn từ 1 đến 5.
4. Xử lý chức năng tương ứng:
   - Chọn 1: Xem toàn bộ danh sách hoặc xem một trang tối đa 3 khách.
   - Chọn 2: Kiểm tra mã khách, sau đó thêm khách vào cuối danh sách.
   - Chọn 3: Kiểm tra mã khách, kiểm tra vị trí, sau đó chèn khách vào vị trí được chọn.
   - Chọn 4: Kiểm tra danh sách và vị trí, sau đó xóa khách tại vị trí đó.
   - Chọn 5: Kết thúc chương trình.
5. Nếu dữ liệu không hợp lệ, hiển thị thông báo lỗi và quay lại menu.
6. Tiếp tục cho đến khi người dùng chọn thoát.

## 3. Sơ đồ con trỏ khi chèn, hủy

Danh sách ban đầu:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None
                                             ^
                                            tail
```

### 3.1. Chèn khách KH106 vào đầu danh sách

Trước khi chèn:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None
                                             ^
                                            tail
```

Sau khi chèn:

```text
head
 |
 v
KH106 -> KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None
                                                      ^
                                                     tail
```

Cập nhật:
- `new_node.next = head`
- `head = new_node`
- `tail` giữ nguyên.

### 3.2. Chèn khách KH106 vào giữa danh sách

Chèn KH106 vào vị trí 3:

```text
head
 |
 v
KH101 -> KH102 -> KH106 -> KH103 -> KH104 -> KH105 -> None
                                                      ^
                                                     tail
```

Cập nhật:
- Tìm node đứng trước vị trí cần chèn.
- `new_node.next = previous.next`
- `previous.next = new_node`

### 3.3. Hủy khách cuối danh sách

Trước khi hủy KH105:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> KH104 -> KH105 -> None
                                             ^
                                            tail
```

Sau khi hủy:

```text
head
 |
 v
KH101 -> KH102 -> KH103 -> KH104 -> None
                              ^
                             tail
```

Cập nhật:
- Tìm node đứng trước node cần xóa.
- `previous.next = removed.next`
- `tail = previous`

### 3.4. Hủy khách duy nhất trong danh sách

Trước khi hủy:

```text
head, tail
    |
    v
  KH101 -> None
```

Sau khi hủy:

```text
head = None
tail = None
```

## 4. Số node đi qua và Big-O

Với danh sách liên kết đơn có n node, muốn truy cập vị trí k thì phải đi từ `head` qua các node trước đó.

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `count()` | n node | O(n) |
| `get(k)` | k + 1 node | O(n) |
| `insert_at(0)` | n node do gọi `count()` | O(n) |
| `insert_at(k)` | n node để đếm và tối đa k node để tìm vị trí | O(n) |
| `remove_at(0)` | n node do gọi `count()` | O(n) |
| `remove_at(k)` | n node để đếm và tối đa k node để tìm vị trí | O(n) |
| `add_last()` | 0 node nếu có tail | O(1) |
| `page()` | n node để đếm và tối đa k + 3 node để lấy dữ liệu | O(n) |
| `check_code()` | Tối đa n node | O(n) |

Lưu ý:
- `insert_at()` và `remove_at()` trong code hiện tại gọi `count()` trước khi thao tác, nên ngay cả khi chèn hoặc xóa đầu danh sách vẫn phải duyệt toàn bộ danh sách.
- `add_last()` chỉ cần sử dụng con trỏ `tail` để nối node mới vào cuối, không cần duyệt danh sách.
- Big-O thể hiện tốc độ tăng của số bước khi số lượng node tăng lên.

## 5. So với list Python

| Tiêu chí | Linked List | List Python |
|---|---|---|
| Cấu trúc | Các node liên kết bằng con trỏ `next` | Mảng động |
| Truy cập phần tử | O(n) | O(1) |
| Thêm cuối | O(1) nếu có tail | O(1) trung bình |
| Chèn đầu | O(1) nếu có con trỏ head | O(n) |
| Xóa đầu | O(1) nếu có con trỏ head | O(n) |
| Chèn giữa | O(n) để tìm vị trí | O(n) |
| Bộ nhớ | Mỗi node lưu dữ liệu và con trỏ | Lưu các tham chiếu liên tiếp trong mảng |

### Kết luận

Danh sách liên kết đơn phù hợp với bài toán đặt cọc vì có thể thêm, xóa và chèn khách bằng cách thay đổi các con trỏ liên kết giữa các node.

Ưu điểm là thao tác thêm đầu và xóa đầu có thể thực hiện trong O(1), không cần dịch chuyển các phần tử.

Nhược điểm là muốn truy cập một vị trí bất kỳ phải duyệt từ đầu danh sách, có độ phức tạp O(n).

Trong bài này sử dụng Linked List thay vì list Python để hiểu rõ cách hoạt động của node, head, tail và con trỏ next.