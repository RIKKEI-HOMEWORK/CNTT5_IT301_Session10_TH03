# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Chức năng 1 — Xem các mẫu in | Lựa chọn `"1"` (`str`) | In từng mẫu đánh số từ `1`: `<stt>. <mẫu>` | Không có lỗi nhập; danh sách giữ nguyên các mẫu hiện có |
| Chức năng 2 — Thêm mẫu in | Lựa chọn `"2"` + chuỗi mẫu (`str`) | `Đã thêm mẫu <stt>.` và thêm mẫu đã `clean` vào danh sách | - Bẫy 5 (rỗng/trắng/`>200` ký tự): `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`<br>- Bẫy 1–4 (sai ngoặc/nháy kép): `Lỗi: Vị trí <p>: ...` |
| Chức năng 3 — Kiểm tra một mẫu | Lựa chọn `"3"`, cách kiểm tra `"1"` hoặc `"2"`, chuỗi mẫu (`str`) | - Cách `1`: `Hợp lệ`<br>- Cách `2`: `Hợp lệ` | - Bẫy 1 (`([)]`): cách `1` -> `Không hợp lệ`; cách `2` -> `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`<br>- Bẫy 2 (`"{" "}"` -> `Hợp lệ`; nháy kép chưa đóng -> `Vị trí <q>: dấu nháy kép chưa được đóng`)<br>- Bẫy 3 (`a)(` -> `Vị trí 2: dấu ')' không có dấu mở`)<br>- Bẫy 4 (`{[(`, vị trí 3 -> `Vị trí 3: dấu '(' chưa được đóng`)<br>- Bẫy 5 (menu phụ sai -> `Lựa chọn không hợp lệ.`; mẫu sai độ dài -> `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`) |
| Chức năng 4 — Thoát | Lựa chọn `"4"` (`str`) | `Đã lưu các mẫu in. Tạm biệt!` và thoát vòng lặp | Lựa chọn menu chính khác `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách `templates = make_templates()` trong `main()`.
2. Lặp vô hạn: gọi `show_menu()`, nhận chuỗi `choice = input("Chọn chức năng (1-4): ").strip()`.
3. Nếu `choice == "1"`: duyệt `templates` với `enumerate(..., start=1)` và in từng dòng.
4. Nếu `choice == "2"`: đọc mẫu đầu vào, gọi `add_template(templates, raw_template)`. Nếu hợp lệ thì in `Đã thêm mẫu <len(templates)>.`; nếu gặp `ValueError` thì in `Lỗi: <thông báo>`.
5. Nếu `choice == "3"`: in menu phụ và đọc `mode`. Nếu `mode` không thuộc `{"1", "2"}`, in `Lựa chọn không hợp lệ.` rồi quay lại menu chính. Ngược lại đọc mẫu, gọi `clean(raw_template)` (bắt `ValueError` nếu lỗi độ dài), gọi `check_template(...)` rồi in kết quả theo chế độ `1` hoặc `2`.
6. Nếu `choice == "4"`: in `Đã lưu các mẫu in. Tạm biệt!` và `break`.
7. Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Chạy tay check_template

### Mẫu 1: `Giảm (10%]` (độ dài 10, vị trí đánh số từ 1)

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `Giảm (10%]` | `(` (vị trí 6) | `[('(', 6)]` | Đẩy `'('` cùng vị trí `6` vào ngăn xếp |
| `Giảm (10%]` | `]` (vị trí 10) | `[('(', 6)]` | Dừng ngay: `']'` cần `'['`, nhưng đỉnh là `'('` ở vị trí `6` -> `"Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6"` |

### Mẫu 2: `([)]` (độ dài 4, vị trí đánh số từ 1)

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| `([)]` | `(` (vị trí 1) | `[('(', 1)]` | Đẩy `'('` (vị trí `1`) vào ngăn xếp |
| `([)]` | `[` (vị trí 2) | `[('(', 1), ('[', 2)]` | Đẩy `'['` (vị trí `2`) vào ngăn xếp |
| `([)]` | `)` (vị trí 3) | `[('(', 1)]` | Dừng ngay: `')'` cần `'('`, nhưng đỉnh là `'['` ở vị trí `2` -> `"Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2"` |

## 4. Big-O, bộ nhớ

- **Vì sao chỉ đếm số ngoặc là không đủ:** Việc đếm tổng số ngoặc mở và đóng chỉ kiểm tra điều kiện cần về số lượng mà bỏ qua thứ tự lồng nhau và loại ngoặc. Ví dụ `([)]` có 2 ngoặc mở (`(`, `[`) và 2 ngoặc đóng (`)`, `]`), nhưng thứ tự sai nên không hợp lệ.
- **Độ phức tạp thời gian (Big-O):** Với chuỗi mẫu có độ dài $n$ (sau khi `clean`), `check_template` duyệt qua từng ký tự tối đa một lần, mỗi thao tác `push`, `pop`, `peek`, `is_empty` trên `LinkedStack` tốn $O(1)$, nên thời gian là **$O(n)$** (trường hợp xấu nhất khi mẫu hợp lệ hoặc lỗi nằm ở cuối/sau khi duyệt hết).
- **Bộ nhớ ngăn xếp lớn nhất khi nào:** Bộ nhớ phụ của `LinkedStack` đạt tối đa **$O(n)$** khi chuỗi mẫu chứa toàn ký tự ngoặc mở liên tiếp (ngoài vùng nháy kép) như `((((...` với độ dài $n$, khiến toàn bộ $n$ phần tử đều được đẩy vào ngăn xếp trước khi kết thúc chuỗi.