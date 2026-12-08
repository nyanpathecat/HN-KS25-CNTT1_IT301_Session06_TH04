# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

Điểm dừng đánh số từ 1 khi giao tiếp với tài xế; trong code dùng chỉ số 0.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | lựa chọn `1` | `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` (không đổi lộ trình) | lộ trình rỗng: in `Lộ trình trống.` (không có điểm nào để in) |
| 2. Chèn điểm dừng | vị trí `pos` (chuỗi → `int`, 1..n+1), tên `name` (chuỗi) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` | pos ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n+1>`; pos không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; tên rỗng/quá 40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3. Xóa điểm dừng | vị trí `pos` (1..n) | `Đã xóa <tên> (dịch <k> điểm).` | pos ngoài khoảng (kể cả lộ trình rỗng): `Lỗi: Vị trí phải từ 1 đến <n>` (rỗng → `... đến 0`); không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| 4. Sắp lại lộ trình | lựa chọn menu phụ `1`/`2`/`0`, với `2` thêm `k` (1..n) | `Đã đảo ngược (<s> lần đổi chỗ).` / `Đã xoay (<s> lần đổi chỗ).` | menu phụ sai: `Lựa chọn không hợp lệ.`; `k` ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n>`; `k` không phải số nguyên: `Lỗi: Vị trí phải là số nguyên` |
| 5. Thoát | lựa chọn `5` | `Chúc tài xế giao hàng thuận lợi!` rồi kết thúc | — |
| Menu chính | lựa chọn 1..5 | quay lại menu sau mỗi thao tác | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (cả khi không phải số) |

Bẫy dữ liệu và cách xử lý:

| Bẫy | Input | Kết quả |
|---|---|---|
| 1 — hai đầu | chèn pos = 1 với n điểm | dịch `n` điểm; chèn pos = n+1 → dịch `0`; xóa pos = n → dịch `0` |
| 2 — chiều dịch | chèn | dịch từ cuối về trước (`route[i] = route[i-1]`), không mất điểm |
| 2 — chiều dịch | xóa | dịch từ trước ra sau (`route[i] = route[i+1]`), rồi `pop()` ô cuối |
| 3 — xoay ở biên | `k = 1` | trả về 0 lần đổi chỗ, lộ trình giữ nguyên |
| 3 — xoay ở biên | `k = n` | điểm cuối lên đầu (2 lần đảo đoạn có tác dụng, đoạn giữa rỗng) |
| 4 — lộ trình dài | 200.000 điểm, `k = 100.001` | đổi chỗ 200.000 lần, xong dưới 2 giây (chỉ một vòng lặp O(n), tại chỗ) |
| 5 — nhập sai | vị trí/lựa chọn không phải số, ngoài khoảng, tên trống, xóa trên lộ trình rỗng | in `Lỗi: ...` hoặc `Lựa chọn không hợp lệ.` và quay lại menu, chương trình không dừng |

## 2. Luồng chương trình

```
route = make_route()
lặp mãi:
    show_menu()
    raw = input("Chọn chức năng (1-5): ")
    nếu raw không phải số nguyên: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."; tiếp tục
    chọn 1: show_route(route)
    chọn 2: đọc pos (read_pos), đọc name; insert_stop(route, pos, name) → in "Đã chèn ..."
    chọn 3: đọc pos; remove_stop(route, pos) → in "Đã xóa <tên> (dịch <k> điểm)."
    chọn 4: in menu phụ; đọc lựa chọn
             0 → quay lại
             1 → reverse_route(route) → in "Đã đảo ngược (<s> lần đổi chỗ)."
             2 → read_pos("Bắt đầu từ điểm thứ: ") → rotate_route(route, k) → in "Đã xoay (<s> lần đổi chỗ)."
             khác → "Lựa chọn không hợp lệ."
    chọn 5: in "Chúc tài xế giao hàng thuận lợi!"; kết thúc
    khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
    mọi ValueError từ khâu xử lý → in "Lỗi: <thông báo>" rồi về menu
```

Các hàm nghiệp vụ (không gọi `input`/`print`):

```
insert_stop(route, pos, name):
    n = len(route); nếu pos < 1 hoặc pos > n + 1: ValueError("Vị trí phải từ 1 đến n+1")
    name = check_name(name); target = pos - 1
    route.append(None)                     # thêm ô trống ở cuối
    i = n; moved = 0
    trong khi i > target: route[i] = route[i-1]; moved += 1; i -= 1
    route[target] = name; trả về moved

remove_stop(route, pos):
    n = len(route); nếu pos < 1 hoặc pos > n: ValueError("Vị trí phải từ 1 đến n")
    saved = route[pos-1]; i = pos - 1; moved = 0
    trong khi i < n - 1: route[i] = route[i+1]; moved += 1; i += 1
    route.pop(); trả về (saved, moved)

reverse_range(route, i, j): hai chỉ số left/right; trong khi left < right: đổi chỗ, left += 1, right -= 1; trả về swaps
reverse_route(route): reverse_range(route, 0, len(route) - 1)
rotate_route(route, k): kiểm tra 1 <= k <= n; nếu k == 1 trả về 0;
    reverse_range(0, k-2) + reverse_range(k-1, n-1) + reverse_range(0, n-1)
```

## 3. Số điểm phải dịch

Với lộ trình n điểm, chèn vào vị trí i phải dịch `n - i + 1` điểm, xóa ở vị trí i phải dịch `n - i` điểm.

| Thao tác | Vị trí 1 | Giữa (i ≈ n/2) | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n điểm | n/2 điểm | 0 điểm (vị trí n+1) | O(n) thời gian, O(1) bộ nhớ phụ (chỉ thêm 1 ô) |
| Xóa | n-1 điểm | n/2 điểm | 0 điểm (vị trí n) | O(n) thời gian, O(1) bộ nhớ phụ |

Ví dụ n = 5: chèn vào 1 → dịch 5; chèn vào 3 → dịch 3; chèn vào 6 → dịch 0. Xóa ở 1 → dịch 4; xóa ở 3 → dịch 2; xóa ở 5 → dịch 0.

## 4. Xoay bằng ba lần đảo

Mẫu A B C D E (A = Kho Quận 1, B = Chợ Bến Thành, C = Nhà thờ Đức Bà, D = Landmark 81, E = Thảo Điền), k = 3 → bắt đầu từ C.

| Bước | Lộ trình sau bước | Số lần đổi chỗ |
|---|---|---|
| Ban đầu | A B C D E | 0 |
| Đảo đoạn đầu [1..k-1] = [A, B] | B A C D E | 1 |
| Đảo đoạn sau [k..n] = [C, D, E] | B A E D C | 1 |
| Đảo cả list [1..n] | C D E A B | 2 |
| Tổng | C D E A B | **4** |

Vì sao ba lần đảo cho đúng kết quả: gọi P là phần trước điểm bắt đầu (A B) và S là phần còn lại (C D E). Lộ trình cần có là S + P. Đảo riêng P và S được P' + S' (thứ tự trong mỗi phần bị ngược), rồi đảo toàn bộ sẽ đảo cả hai phần và đảo thứ tự hai phần: (P' S')' = S P — đúng phần S giữ nguyên thứ tự gốc, phần P xuống cuối và giữ nguyên thứ tự gốc.

Số lần đổi chỗ (n điểm, bắt đầu từ điểm k): `⌊(k-1)/2⌋ + ⌊(n-k+1)/2⌋ + ⌊n/2⌋`.
- n = 5, k = 3: 1 + 1 + 2 = 4 (khớp bảng trên).
- n = 5, k = 1: 0 (không đảo lần nào).
- n = 5, k = 5: 2 + 0 + 2 = 4.
- n = 200.000, k = 100.001: 50.000 + 50.000 + 100.000 = 200.000 lần đổi chỗ, mỗi lần O(1) → O(n).

Bộ nhớ phụ: ba lần đảo chỉ dùng một biến tạm khi hoán đổi hai ô → O(1). Cách cắt lát `route[k-1:] + route[:k-1]` (hoặc `route[::-1]` rồi xoay) tạo list mới n phần tử → O(n) bộ nhớ phụ, với 200.000 điểm là thêm 200.000 ô nhớ và phải cấp phát lại liên tục; ngoài ra đề cấm cắt lát vì lý do này. Cách tại chỗ cũng không làm thay đổi đối tượng list mà tài xế đang dùng (cùng `id`), nên mọi nơi khác đang giữ lộ trình đều thấy kết quả mới.
