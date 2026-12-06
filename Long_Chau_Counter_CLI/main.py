from quay_thuoc import make_shelf, add_drug, search_drug, sell_drug


def show_shelf(shelf):
    for index, drug in enumerate(shelf.items(), start=1):
        code, name, quantity = drug
        print(f"{index}. {code} | {name} | {quantity} hộp")
    print(
        f"Đang lưu {shelf.size}/{shelf.capacity} ô, "
        f"đã chép {shelf.copies} lần"
    )


def show_menu():
    print("\n[menu chính]")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def read_choice():
    try:
        return input("Chọn chức năng (1-5): ").strip()
    except (EOFError, KeyboardInterrupt):
        return "5"


def main():
    shelf = make_shelf()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")

    while True:
        print("1. Xem quầy thuốc")
        print("2. Nhập thuốc")
        print("3. Tra cứu thuốc")
        print("4. Bán thuốc")
        print("5. Thoát")
        choice = read_choice()

        if choice == "1":
            show_shelf(shelf)
        elif choice == "2":
            try:
                code = input("Mã thuốc: ")
                name = input("Tên thuốc: ")
                quantity = input("Số hộp: ")
                _, message = add_drug(shelf, code, name, quantity)
                print(message)
            except (EOFError, KeyboardInterrupt):
                print("Đã hủy thao tác nhập thuốc.")
        elif choice == "3":
            try:
                code = input("Mã thuốc cần tra cứu: ")
                print(search_drug(shelf, code))
            except (EOFError, KeyboardInterrupt):
                print("Đã hủy thao tác tra cứu.")
        elif choice == "4":
            try:
                code = input("Mã thuốc: ")
                quantity = input("Số hộp cần bán: ")
                _, message = sell_drug(shelf, code, quantity)
                print(message)
            except (EOFError, KeyboardInterrupt):
                print("Đã hủy thao tác bán thuốc.")
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        show_menu()


if __name__ == "__main__":
    main()
