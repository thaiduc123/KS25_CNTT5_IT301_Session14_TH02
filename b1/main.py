"""Chương trình menu dòng lệnh bán hàng Phúc Long."""

from ban_hang import make_menu, money, sell, shift_report, best_sellers


def show_menu():
    """In menu chính."""
    print()
    print("===== PHÚC LONG - QUẦY BÁN =====")
    print("1. Xem thực đơn")
    print("2. Bán món")
    print("3. Thống kê ca")
    print("4. Món bán chạy nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu chính."""

    menu = make_menu()
    sales = {}

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":

            # In thực đơn.
            for code in menu:
                name, price = menu[code]
                print(f"{code} | {name} | {money(price)}đ")

        elif choice == "2":

            # Nhập thông tin bán hàng.
            code = input("Mã món: ")
            qty = input("Số ly: ")

            try:
                name, total_qty = sell(menu, sales, code, qty)
                print(f"Đã bán {name}. Trong ca: {total_qty} ly")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":

            # In thống kê ca.
            lines = shift_report(menu, sales)

            for line in lines:
                print(line)

        elif choice == "4":

            # In món bán chạy nhất.
            try:
                names, qty = best_sellers(menu, sales)

                result = ", ".join(
                    f"{name} ({qty} ly)" for name in names
                )

                print(f"Bán chạy nhất: {result}")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":

            # Kết thúc ca.
            print("Đã chốt ca. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()