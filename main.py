"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def show_route(route):
    """In lộ trình dạng 1. A -> 2. B -> ..."""
    if not route:
        print("Lộ trình trống.")
        return
    parts = []
    for index in range(len(route)):
        parts.append(str(index + 1) + ". " + route[index])
    print(" -> ".join(parts))


def do_insert(route):
    """Chức năng 2: đọc vị trí, tên rồi chèn; in số điểm phải dịch."""
    pos = read_pos("Vị trí chèn: ")
    name = input("Tên điểm dừng: ")
    moved = insert_stop(route, pos, name)
    print("Đã chèn vào vị trí " + str(pos) + " (dịch " + str(moved) + " điểm).")


def do_remove(route):
    """Chức năng 3: đọc vị trí rồi xóa; in tên đã xóa và số điểm phải dịch."""
    pos = read_pos("Vị trí xóa: ")
    removed_name, moved = remove_stop(route, pos)
    print("Đã xóa " + removed_name + " (dịch " + str(moved) + " điểm).")


def show_rearrange_menu():
    """In menu phụ của chức năng 4."""
    print()
    print("--- SẮP LẠI LỘ TRÌNH ---")
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")
    print("0. Quay lại menu chính")


def do_rearrange(route):
    """Chức năng 4: menu phụ đảo ngược hoặc xoay lộ trình; in số lần đổi chỗ."""
    show_rearrange_menu()
    raw = input("Chọn chức năng (0-2): ").strip()
    try:
        choice = int(raw)
    except ValueError:
        print("Lựa chọn không hợp lệ.")
        return
    if choice == 0:
        return
    if choice == 1:
        swaps = reverse_route(route)
        print("Đã đảo ngược (" + str(swaps) + " lần đổi chỗ).")
    elif choice == 2:
        start_pos = read_pos("Bắt đầu từ điểm thứ: ")
        swaps = rotate_route(route, start_pos)
        print("Đã xoay (" + str(swaps) + " lần đổi chỗ).")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        raw = input("Chọn chức năng (1-5): ").strip()
        try:
            choice = int(raw)
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        if choice == 1:
            show_route(route)
            continue
        if choice == 2:
            try:
                do_insert(route)
            except ValueError as error:
                print("Lỗi:", error)
            continue
        if choice == 3:
            try:
                do_remove(route)
            except ValueError as error:
                print("Lỗi:", error)
            continue
        if choice == 4:
            try:
                do_rearrange(route)
            except ValueError as error:
                print("Lỗi:", error)
            continue
        if choice == 5:
            print("Chúc tài xế giao hàng thuận lợi!")
            return
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
