# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi lượt tham gia | Chuỗi mã người dùng (`str`, ép sang `int` từ `0` đến `999999`, chấp nhận có số `0` ở đầu như `000999`) | `Đã ghi lượt của <mã 6 chữ số>. Tổng <n> lượt.` | Âm, vượt `999999`, chứa chữ hoặc rỗng: `Lỗi: Mã người dùng phải là số từ 0 đến 999999`<br>Mã biên `0` (`000000`) và `999999` vẫn ghi hợp lệ |
| 2. Danh sách người chơi | Chuỗi chọn giải pháp (`"1"` hoặc `"2"`) | `1. Giải pháp 1  2. Giải pháp 2`<br>`<k> người chơi: <tối đa 10 mã đầu, mỗi mã 6 chữ số>` | Chọn khác `"1"`, `"2"`: `Lựa chọn không hợp lệ.`<br>Danh sách lượt rỗng: trả `[]` (`0 người chơi.`)<br>Người chơi lắc nhiều lần: chỉ xuất hiện 1 lần tại vị trí lượt đầu tiên |
| 3. Số lượt của một người | Chuỗi mã người dùng (`str`, ép sang `int` từ `0` đến `999999`) | `<mã 6 chữ số> đã lắc <số lượt> lượt.` | Mã ngoài `0..999999`, có chữ, âm, rỗng: `Lỗi: Mã người dùng phải là số từ 0 đến 999999`<br>Mã hợp lệ nhưng chưa tham gia: `<mã> đã lắc 0 lượt.` |
| 4. Đo so sánh hai giải pháp | Không nhập thêm (chạy trên `SIZES = (2000, 4000, 8000)`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` | Dữ liệu lớn 300.000 lượt: giải pháp 2 xử lý trong ~14,8 ms (< 1 giây) |
| 5. Thoát & chọn menu sai | Chuỗi lựa chọn menu (`"1"`–`"5"`) | Chọn `5`: `Đã khóa minigame. Tạm biệt!` và kết thúc | Nhập ngoài `"1"`–`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` (chương trình tiếp tục chạy) |

## 2. Luồng chương trình

```text
Khởi tạo turns = make_turns()  # 8 lượt mẫu
Lặp vô hạn:
    In menu chính (show_menu)
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    Nếu choice == "1":
        Đọc mã -> gọi add_turn(turns, raw_id)
        Hợp lệ -> in "Đã ghi lượt của <mã 6 số>. Tổng <len(turns)> lượt."
        ValueError -> in "Lỗi: Mã người dùng phải là số từ 0 đến 999999"
    Nếu choice == "2":
        In "1. Giải pháp 1  2. Giải pháp 2" và đọc lựa chọn giải pháp
        "1" -> unique_v1(turns); "2" -> unique_v2(turns); khác -> in "Lựa chọn không hợp lệ."
        In "<len(players)> người chơi: " + tối đa 10 mã đầu dạng 6 chữ số
    Nếu choice == "3":
        Đọc mã -> parse_user_id -> nếu hợp lệ in "<mã 6 số> đã lắc <count_turns> lượt."
        Nếu ValueError -> in "Lỗi: Mã người dùng phải là số từ 0 đến 999999"
    Nếu choice == "4":
        Gọi benchmark((2000, 4000, 8000)) -> in bảng so sánh ms
    Nếu choice == "5":
        In "Đã khóa minigame. Tạm biệt!" -> thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Hai giải pháp

### Giải pháp 1

- **Ý tưởng:** Duyệt từng lượt `user_id` trong `turns`; với mỗi mã, dò tuyến tính xem đã nằm trong danh sách kết quả `players` chưa (`user_id not in players`). Nếu chưa có thì thêm vào cuối `players`.
- **Minh họa trên 8 lượt mẫu** `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`:
  1. `100245`: chưa có trong `[]` → `players = [100245]` (dò 0 phần tử)
  2. `532001`: chưa có trong `[100245]` → `players = [100245, 532001]` (dò 1 phần tử)
  3. `100245`: trùng tại vị trí 0 → bỏ qua (dò 1 phần tử)
  4. `777777`: chưa có → `players = [100245, 532001, 777777]` (dò 2 phần tử)
  5. `532001`: trùng tại vị trí 1 → bỏ qua (dò 2 phần tử)
  6. `100245`: trùng tại vị trí 0 → bỏ qua (dò 1 phần tử)
  7. `3`: chưa có → `players = [100245, 532001, 777777, 3]` (dò 3 phần tử)
  8. `888120`: chưa có → `players = [100245, 532001, 777777, 3, 888120]` (dò 4 phần tử)
- **Mã giả:**
  ```text
  players = []
  với mỗi user_id trong turns:
      nếu user_id chưa có trong players:
          thêm user_id vào players
  trả về players
  ```
- **Trường hợp xấu nhất:** Khi tất cả $n$ lượt là $n$ người dùng khác nhau, ở lượt thứ $i$ ($0 \le i < n$) phải kiểm tra đủ $i$ phần tử trong `players`. Tổng số phần tử phải xét là $\frac{n(n-1)}{2}$ (độ phức tạp $O(n^2)$).

### Giải pháp 2

- **Ý tưởng:** Dựa vào đặc điểm mã người dùng là **số nguyên không âm trong phạm vi cố định và hữu hạn từ `0` đến `MAX_ID = 999999`**. Ta dùng một danh sách đánh dấu `seen = [False] * (MAX_ID + 1)` để dùng chính `user_id` làm chỉ số truy cập trực tiếp $O(1)$ thay vì dò tuần tự hoặc dùng `dict`/`set`.
- **Minh họa trên 8 lượt mẫu:**
  - Khởi tạo `seen` toàn `False` (1.000.000 ô) và `players = []`.
  1. `100245`: `seen[100245]` là `False` → bật `True`, `players = [100245]`
  2. `532001`: `seen[532001]` là `False` → bật `True`, `players = [100245, 532001]`
  3. `100245`: `seen[100245]` đã là `True` → bỏ qua
  4. `777777`: `seen[777777]` là `False` → bật `True`, `players = [100245, 532001, 777777]`
  5. `532001`: `seen[532001]` đã là `True` → bỏ qua
  6. `100245`: `seen[100245]` đã là `True` → bỏ qua
  7. `3`: `seen[3]` là `False` → bật `True`, `players = [100245, 532001, 777777, 3]`
  8. `888120`: `seen[888120]` là `False` → bật `True`, `players = [100245, 532001, 777777, 3, 888120]`
- **Mã giả:**
  ```text
  nếu turns rỗng: trả về []
  seen = mảng (MAX_ID + 1) phần tử False
  players = []
  với mỗi user_id trong turns:
      nếu seen[user_id] == False:
          seen[user_id] = True
          thêm user_id vào players
  trả về players
  ```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | $O(n \cdot k)$, xấu nhất $O(n^2)$. Khi `n` tăng gấp đôi, thời gian tăng ~4 lần (`4.8 ms → 23.4 ms → 90.8 ms`) | $O(n + M)$ với $M = 1.000.000$. Với `n` nhỏ gần như không đổi (`2.6–3.5 ms` do chi phí khởi tạo `seen`); với `n = 300.000` chỉ mất `14.8 ms` |
| Bộ nhớ phụ (getsizeof) | Không cần mảng phụ ngoài `players` ($O(1)$ ngoài kết quả) | Cần thêm mảng `seen` dài `1.000.000` phần tử: `sys.getsizeof(seen) = 8.000.056` byte ($\approx 7{,}63\text{ MiB}$, vì trên Python 64-bit mỗi ô là 1 con trỏ 8 byte trỏ tới singleton `False`/`True`) |
| Độ dễ đọc | Rất ngắn gọn, trực quan cho người mới học | Dễ hiểu, rõ ràng nhờ kỹ thuật mảng đánh dấu trực tiếp |
| Dễ bảo trì | Dễ sửa nhưng không phụ thuộc miền giá trị của mã | Cần giữ ràng buộc mã là số nguyên `0..MAX_ID`; nếu miền ID tăng lên hàng tỷ thì phải đổi sang cấu trúc khác |
| Phù hợp đợt 12.12 | Không phù hợp: hàng trăm nghìn lượt sẽ mất hàng chục giây đến hàng phút | Rất phù hợp: xử lý 300.000 lượt chỉ mất ~14,8 ms (đạt xa ngưỡng 1 giây) mà không cần `dict`, `set` |

Phiên bản Python, máy đo: Python 3.14.6, Windows 64-bit, Intel Core i5-13500HX, RAM 16 GB.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 4.8 | 2.7 |
| 4.000 | 23.4 | 3.5 |
| 8.000 | 90.8 | 2.6 |

Lựa chọn và lý do: Chọn **Giải pháp 2** cho hệ thống vận hành đợt 12.12. Dù tốn cố định khoảng **8.000.056 byte** ($\approx 7{,}63\text{ MiB}$) cho mảng đánh dấu `seen` (mức rất nhỏ so với RAM hiện đại), giải pháp 2 giảm độ phức tạp tra cứu mỗi lượt từ $O(k)$ xuống $O(1)$, xử lý 300.000 lượt chỉ trong **14,8 ms**, giữ nguyên thứ tự tham gia đầu tiên và tuân thủ hoàn toàn quy định chỉ dùng `list` (không dùng `dict`, `set`).
