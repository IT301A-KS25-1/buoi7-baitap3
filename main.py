"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity.
Chạy: python main.py
"""

from don_thuoc import (
    make_orders,
    money,
    add_order,
    cancel_order,
    drop_cancelled,
    merge_duplicates,
    reverse_in_place,
)


def show_menu():
    """In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Hiển thị danh sách đơn."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for i, order in enumerate(orders, start=1):
        code, status, amount = order
        print(f"{i}. {code} | {status} | {money(amount)}")

    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Menu phụ để dọn danh sách."""
    print()
    print("===== DỌN DANH SÁCH =====")
    print("1. Bỏ đơn hủy")
    print("2. Gộp đơn trùng liền nhau")
    print("3. Đảo thứ tự danh sách")
    print("4. Quay lại")

    choice = input("Chọn chức năng: ").strip()

    if choice == "1":
        count = drop_cancelled(orders)
        print(f"Đã bỏ {count} đơn hủy. Còn {len(orders)} đơn.")

    elif choice == "2":
        count = merge_duplicates(orders)
        print(f"Đã gộp {count} đơn trùng. Còn {len(orders)} đơn.")

    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")

    elif choice == "4":
        return

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính."""
    orders = make_orders()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        try:
            if choice == "1":
                show_orders(orders)

            elif choice == "2":
                code = input("Nhập mã đơn: ")
                amount = input("Nhập số tiền: ")

                add_order(orders, code, amount)
                print("Đã nhận đơn thành công.")

            elif choice == "3":
                code = input("Nhập mã đơn cần hủy: ")

                count = cancel_order(orders, code)
                print(f"Đã hủy {count} đơn.")

            elif choice == "4":
                clean_menu(orders)

            elif choice == "5":
                print("Đã chốt danh sách đơn. Tạm biệt!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
