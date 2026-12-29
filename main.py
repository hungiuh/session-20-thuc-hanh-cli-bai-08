"""Chương trình menu dòng lệnh tính tốc độ bốc dỡ Gemadept. Chạy: python main.py"""
from toc_do_boc_do import make_ships, hours_needed, check_hours, choose, add_ship, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GEMADEPT - TỐC ĐỘ BỐC DỠ NHỎ NHẤT =====")
    print("1. Xem hàng chờ cập bến")
    print("2. Thêm tàu")
    print("3. Chọn giải pháp")
    print("4. Tìm tốc độ nhỏ nhất")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    ships = make_ships()
    solution = 2
    show_menu()
    while True:
        choice = input("Chọn chức năng (1-6): ").strip()
        try:
            if choice == "1":
                for code, count in ships:
                    print(f"{code} | {count} container")
            elif choice == "2":
                code = input("Mã tàu: ").strip()
                count_text = input("Số container: ").strip()
                try:
                    added = add_ship(ships, code, count_text)
                    print(f"Đã thêm {added}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            elif choice == "3":
                print("1. Thử lần lượt")
                print("2. Tìm nhị phân trên tốc độ")
                selected = input("Chọn giải pháp (1-2): ").strip()
                try:
                    selected_function = choose(selected)
                    solution = int(selected)
                    if solution == 1:
                        print("Đang dùng giải pháp 1")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            elif choice == "4":
                hours_text = input("Số giờ cho phép: ").strip()
                try:
                    hours = check_hours(hours_text)
                    finder = choose(str(solution))
                    speed, checks = finder(ships, hours)
                    total = hours_needed(ships, speed)
                    for code, count in ships:
                        ship_hours = (count + speed - 1) // speed
                        print(f"{code} | {count} container | {ship_hours} giờ")
                    print(f"Tốc độ nhỏ nhất: {speed} container/giờ, tổng {total}/{hours} giờ")
                    print(f"Giải pháp {solution}: {checks} lần kiểm tra")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            elif choice == "5":
                print("n | giải pháp 1 (ms) | giải pháp 2 (ms) | kiểm tra 1 | kiểm tra 2")
                for row in benchmark():
                    print(" | ".join(str(value) for value in row))
            elif choice == "6":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except Exception as error:
            print(f"Lỗi: {error}")
        print()
        print("[menu chính]")


if __name__ == "__main__":
    main()
