"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in 'Lỗi: <thông báo>'."""
    customers = make_list()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            # Chức năng 1: Xem danh sách
            if choice == "1":
                print("1. Toàn bộ  2. Một trang 3 khách")
                view_choice = input("Chọn cách xem: ").strip()

                if view_choice == "1":
                    print(customers.to_text())
                    print(f"Tổng: {customers.count()} khách")

                elif view_choice == "2":
                    start_text = input("Từ vị trí: ")
                    result = page(customers, start_text)

                    for position, code in result:
                        print(f"{position}. {code}")

                else:
                    print("Lựa chọn không hợp lệ.")

            # Chức năng 2: Khách đặt cọc
            elif choice == "2":
                code_text = input("Mã khách: ")
                code, position = deposit(customers, code_text)

                print(f"Đã nhận cọc của {code}, vị trí {position}.")

            # Chức năng 3: Chèn khách ưu tiên
            elif choice == "3":
                code_text = input("Mã khách: ")
                position_text = input("Vị trí muốn chèn: ")

                code, position = prioritize(
                    customers,
                    code_text,
                    position_text
                )

                print(f"Đã chèn khách {code} vào vị trí {position}.")

            # Chức năng 4: Hủy suất theo vị trí
            elif choice == "4":
                position_text = input("Vị trí muốn hủy: ")
                code, position = cancel_at(customers, position_text)

                print(f"Đã hủy suất {code} ở vị trí {position}.")

            # Chức năng 5: Thoát
            elif choice == "5":
                print("Đã thoát chương trình.")
                break

            # Lựa chọn menu không hợp lệ
            else:
                print("Lựa chọn không hợp lệ.")

        except ValueError as error:
            print(f"Lỗi: {error}")

        except IndexError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
