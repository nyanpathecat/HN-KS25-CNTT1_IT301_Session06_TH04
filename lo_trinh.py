"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    count = len(route)
    if pos < 1 or pos > count + 1:
        raise ValueError("Vị trí phải từ 1 đến " + str(count + 1))
    stop_name = check_name(name)
    target = pos - 1
    route.append(None)  # thêm một ô trống ở cuối để có chỗ dịch
    moved = 0
    index = count  # dịch từ cuối về trước, tránh ghi đè điểm dừng
    while index > target:
        route[index] = route[index - 1]
        moved += 1
        index -= 1
    route[target] = stop_name
    return moved


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    count = len(route)
    if pos < 1 or pos > count:
        raise ValueError("Vị trí phải từ 1 đến " + str(count))
    target = pos - 1
    removed_name = route[target]
    moved = 0
    index = target  # dịch từ trước ra sau, mỗi điểm lấy giá trị của điểm kế tiếp
    while index < count - 1:
        route[index] = route[index + 1]
        moved += 1
        index += 1
    route.pop()  # bỏ ô cuối đã bị trùng
    return removed_name, moved


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    count = len(route)
    left = i if i > 0 else 0
    right = j if j < count - 1 else count - 1
    swaps = 0
    while left < right:
        tam = route[left]
        route[left] = route[right]
        route[right] = tam
        swaps += 1
        left += 1
        right -= 1
    return swaps


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    count = len(route)
    if k < 1 or k > count:
        raise ValueError("Vị trí phải từ 1 đến " + str(count))
    if k == 1:
        return 0  # bắt đầu từ điểm 1: giữ nguyên, không đổi chỗ lần nào
    swaps = 0
    swaps += reverse_range(route, 0, k - 2)  # đảo đoạn trước điểm bắt đầu
    swaps += reverse_range(route, k - 1, count - 1)  # đảo đoạn từ điểm bắt đầu đến cuối
    swaps += reverse_range(route, 0, count - 1)  # đảo cả list để hai đoạn về đúng thứ tự
    return swaps
