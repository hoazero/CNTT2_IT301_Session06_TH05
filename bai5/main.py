
"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in Lỗi: <thông báo>."""
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Chức năng 1: Xem sao kê gần nhất.
            try:
                k = int(input("Số giao dịch: "))

                if k < 1:
                    print("Lỗi: Số giao dịch phải là số nguyên dương")
                    continue

                result = latest_first(txs, k)

                for tx in result:
                    print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")

            except ValueError:
                print("Lỗi: Số giao dịch phải là số nguyên dương")

        elif choice == "2":
            # Chức năng 2: Ghi giao dịch mới.
            content = input("Nội dung: ")
            amount_text = input("Số tiền (âm là tiền ra): ")

            try:
                tx = add_tx(txs, content, amount_text)
                print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chức năng 3: Quan sát dung lượng list.
            try:
                n = int(input("Số phần tử (1-100): "))

                if not 1 <= n <= 100:
                    raise ValueError

                steps = capacity_steps(n)

                print("số phần tử | getsizeof (byte)")
                for count, size in steps:
                    print(f"{count} | {size}")

            except ValueError:
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")

        elif choice == "4":
            # Chức năng 4: Đo hiệu năng hai thuật toán.
            print("n | insert(0) (ms) | đọc từ cuối (ms)")

            try:
                rows = benchmark(SIZES)

                for n, slow_ms, fast_ms in rows:
                    print(f"{n} | {slow_ms:.2f} | {fast_ms:.2f}")

            except Exception as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            # Chức năng 5: Thoát chương trình.
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
