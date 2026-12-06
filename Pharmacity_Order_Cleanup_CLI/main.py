from don_thuoc import (
    make_orders,
    receive_order,
    cancel_order,
    drop_cancelled,
    merge_duplicates,
    reverse_in_place,
)


def show_orders(orders):
    if not orders:
        print("Danh sách đơn trống.")
        return
    for index, order in enumerate(orders, start=1):
        code, status, amount = order
        print(f"{index}. {code} | {status} | {amount} đồng")


def show_main_menu():
    print("\n[menu chính]")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def cleanup_menu(orders):
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    try:
        choice = input("Chọn thao tác: ").strip()
    except (EOFError, KeyboardInterrupt):
        print("Thao tác không hợp lệ, vui lòng nhập số từ 1 đến 3.")
        return

    if choice == "1":
        removed = drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        removed = merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")


def main():
    orders = make_orders()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")

    while True:
        print("1. Xem danh sách đơn")
        print("2. Nhận đơn")
        print("3. Hủy đơn")
        print("4. Dọn danh sách")
        print("5. Thoát")
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            choice = "5"

        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            try:
                code = input("Mã đơn: ")
                amount = input("Số tiền: ")
                _, message = receive_order(orders, code, amount)
                print(message)
            except (EOFError, KeyboardInterrupt):
                print("Đã hủy thao tác nhận đơn.")
        elif choice == "3":
            try:
                code = input("Mã đơn: ")
                _, message = cancel_order(orders, code)
                print(message)
            except (EOFError, KeyboardInterrupt):
                print("Đã hủy thao tác hủy đơn.")
        elif choice == "4":
            cleanup_menu(orders)
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        show_main_menu()


if __name__ == "__main__":
    main()
