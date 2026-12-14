"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def _xem_lich_su(reader: Reader) -> None:
    """Hiển thị menu phụ xem lịch sử mà không làm thay đổi trạng thái reader."""
    print("1. Danh sách quay lại được")
    print("2. Danh sách tiến tới được")
    sub_choice = input("Chọn danh sách (1-2): ").strip()

    if sub_choice == "1":
        items = history(reader, "back")
        print("Quay lại được:", ", ".join(items) if items else "(trống)")
    elif sub_choice == "2":
        items = history(reader, "forward")
        print("Tiến tới được:", ", ".join(items) if items else "(trống)")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    show_menu()

    while True:
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            raw_code = input("Mã bài: ")
            try:
                current_code = visit(reader, raw_code)
                print(f"Đang đọc: {current_code}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "3":
            try:
                current_code = go_back(reader)
                print(f"Đang đọc: {current_code}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "4":
            try:
                current_code = go_forward(reader)
                print(f"Đang đọc: {current_code}")
            except ValueError as exc:
                print(f"Lỗi: {exc}")
        elif choice == "5":
            _xem_lich_su(reader)
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()