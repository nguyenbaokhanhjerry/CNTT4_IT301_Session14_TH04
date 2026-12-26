"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    show = make_show()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            ticket = input("Mã vé: ")
            try:
                seat = scan(show, ticket)
                print(f"Mời vào, ghế {seat}.")
            except ValueError as e:
                print("Lỗi:", e)

        elif choice == "2":
            ticket = input("Mã vé: ")
            try:
                refund(show, ticket)
                print("Hoàn vé thành công.")
            except ValueError as e:
                print("Lỗi:", e)

        elif choice == "3":
            print("1. Đã vào")
            print("2. Vé chưa vào")
            sub_choice = input("Chọn thống kê (1-2): ")

            if sub_choice == "1":
                print(f"Đã vào {len(arrived_line(show))}/{len(show['tickets'])} khách")
            elif sub_choice == "2":
                tickets = not_arrived(show)
                if tickets:
                    print("Vé chưa vào:", ", ".join(tickets))
                else:
                    print("Vé chưa vào: không có")
            else:
                print("Lựa chọn không hợp lệ")

        elif choice == "4":
            print("Số khách đã vào:", len(arrived_line(show)))
            break

        else:
            print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()