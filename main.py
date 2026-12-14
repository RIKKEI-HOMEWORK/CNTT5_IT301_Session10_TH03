"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def handle_view_templates(templates):
    """Chức năng 1: In danh sách các mẫu in hiện có."""
    for idx, template in enumerate(templates, start=1):
        print(f"{idx}. {template}")


def handle_add_template(templates):
    """Chức năng 2: Nhập và thêm mẫu in mới nếu hợp lệ."""
    raw_template = input("Nhập mẫu in mới: ")
    try:
        new_index = len(templates) + 1
        add_template(templates, raw_template)
        print(f"Đã thêm mẫu {new_index}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_check_template():
    """Chức năng 3: Menu phụ kiểm tra mẫu in."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    mode = input("Chọn cách kiểm tra: ").strip()
    if mode not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    raw_template = input("Mẫu in: ")
    try:
        cleaned_template = clean(raw_template)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    error_message = check_template(cleaned_template)
    if mode == "1":
        print("Hợp lệ" if is_balanced(cleaned_template) else "Không hợp lệ")
    else:
        if error_message is None:
            print("Hợp lệ")
        else:
            print(error_message)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            handle_view_templates(templates)
        elif choice == "2":
            handle_add_template(templates)
        elif choice == "3":
            handle_check_template()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()