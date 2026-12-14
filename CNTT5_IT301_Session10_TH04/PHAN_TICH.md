# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| :--- | :--- | :--- | :--- |
| **1. Xem bài đang đọc** | Không có (`None`) | `Đang đọc: <mã_bài>` (ví dụ `Đang đọc: A100`) | Không đổi `current`, `back`, `forward` (Bẫy 4) |
| **2. Mở bài** | Chuỗi mã bài `str` (dạng `A` hoặc `a` + 3 chữ số, ví dụ `a201`, `A202`) | `Đang đọc: <mã_chuẩn_hóa>` (ví dụ `Đang đọc: A201`); xóa sạch `forward`; đẩy bài cũ vào `back` | - Mã sai định dạng: báo lỗi định dạng, giữ nguyên trạng thái (Bẫy 5)<br>- Trùng bài đang đọc: `Lỗi: Bạn đang đọc bài <mã>` (Bẫy 5)<br>- Đã quay lại trước đó: xóa sạch `forward` (Bẫy 1)<br>- `back` đủ 5 bài: rơi bài cũ nhất ở đầu `back` (Bẫy 2) |
| **3. Quay lại** | Không có (`None`) | `Đang đọc: <bài_gần_nhất_trong_back>`; đưa bài cũ lên đỉnh `forward` | - `back` rỗng: `Lỗi: Không có bài để quay lại` (Bẫy 5)<br>- Lấy bài gần nhất vừa đọc trước đó (Bẫy 3) |
| **4. Tiến tới** | Không có (`None`) | `Đang đọc: <bài_vừa_rời_đi_ở_đỉnh_forward>`; đưa bài cũ vào cuối `back` | - `forward` rỗng: `Lỗi: Không có bài để tiến tới` (Bẫy 5)<br>- Lấy bài vừa rời đi bằng Quay lại gần nhất (Bẫy 3) |
| **5. Xem lịch sử (menu phụ)** | Lựa chọn menu phụ `str` (`1`: quay lại được, `2`: tiến tới được) | In danh sách bài tương ứng (với tiến tới: bài sẽ tới trước đứng trước); nếu rỗng in `(trống)` | - Không làm thay đổi `current`, `back`, `forward` (Bẫy 4)<br>- Chọn sai menu phụ: báo lỗi menu phụ không hợp lệ (Bẫy 5) |
| **6. Thoát** | Không có (`None`) | Thông báo thoát chương trình và kết thúc vòng lặp | Nhập sai menu chính (`!= 1..6`): báo lỗi chọn menu, tiếp tục vòng lặp (Bẫy 5) |

---

## 2. Luồng chương trình

1. **Khởi tạo:** Tạo đối tượng `Reader` với `current = "A100"`, `back = deque(maxlen=5)`, `forward = []`. In menu chính (1–6).
2. **Nhận lựa chọn menu chính:** Đọc chuỗi nhập từ bàn phím (`strip()`). Nếu không thuộc `"1"`..`"6"`, in thông báo lỗi và quay lại bước 2.
3. **Xử lý chức năng 1 (Xem bài đang đọc):** In `Đang đọc: {reader.current}`, quay lại bước 2.
4. **Xử lý chức năng 2 (Mở bài):**
   - Đọc mã bài nhập vào.
   - Kiểm tra & chuẩn hóa qua `check_code` (cho phép chữ `a` thường thành `A`, yêu cầu đúng 3 chữ số). Nếu sai định dạng -> in lỗi, quay lại bước 2.
   - Nếu mã chuẩn hóa bằng `reader.current` -> in `Lỗi: Bạn đang đọc bài {ma}`, quay lại bước 2.
   - Ngược lại: `reader.back.append(reader.current)`, `reader.current = ma_moi`, `reader.forward.clear()`, in `Đang đọc: {reader.current}`.
5. **Xử lý chức năng 3 (Quay lại):**
   - Nếu `reader.back` rỗng -> in `Lỗi: Không có bài để quay lại`.
   - Ngược lại: `reader.forward.append(reader.current)`, `reader.current = reader.back.pop()`, in `Đang đọc: {reader.current}`.
6. **Xử lý chức năng 4 (Tiến tới):**
   - Nếu `reader.forward` rỗng -> in `Lỗi: Không có bài để tiến tới`.
   - Ngược lại: `reader.back.append(reader.current)`, `reader.current = reader.forward.pop()`, in `Đang đọc: {reader.current}`.
7. **Xử lý chức năng 5 (Xem lịch sử):**
   - Mở menu phụ chọn danh sách quay lại được hoặc danh sách tiến tới được.
   - Đọc `back` hoặc duyệt ngược `forward` (bài sẽ tới trước đứng trước); in `(trống)` nếu không có phần tử nào. Không sửa đổi `current`, `back`, `forward`.
8. **Xử lý chức năng 6 (Thoát):** In thông báo kết thúc và thoát khỏi vòng lặp `while`.

---

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
| :--- | :--- | :--- | :--- |
| Khởi tạo | `A100` | `[]` | `[]` |
| Chọn `3` (Quay lại khi rỗng) | `A100` | `[]` | `[]` |
| Chọn `2` -> nhập `a201` | `A201` | `['A100']` | `[]` |
| Chọn `2` -> nhập `A202` | `A202` | `['A100', 'A201']` | `[]` |
| Chọn `2` -> nhập `A202` (trùng bài đang đọc) | `A202` | `['A100', 'A201']` | `[]` |

---

## 4. deque(maxlen) và Big-O

- **Vì sao xóa phần tử đầu `list` (`pop(0)`) khi đầy là chậm và dễ sai:**
  - Dùng `list.pop(0)` khi lịch sử đầy phải dịch chuyển các phần tử phía sau về bên trái trong bộ nhớ liền kề, tốn thời gian $O(n)$ thay vì $O(1)$.
  - Tự viết logic cắt phần tử khi đầy rất dễ lệch chỉ số hoặc xóa nhầm phần tử đầu/cuối khi thay đổi giới hạn bộ nhớ.
- **Hành vi của `deque(maxlen=5)` khi `append` lúc đã đủ:**
  - Khi `back` đã có đủ 5 phần tử, gọi `back.append(x)` sẽ tự động loại bỏ phần tử cũ nhất ở đầu (`popleft()`) rồi thêm `x` vào cuối trong $O(1)$ thời gian, đảm bảo luôn giữ tối đa 5 bài gần nhất và bảo toàn bài vừa rời đi.
- **Độ phức tạp Big-O các thao tác:**
  - **Xem bài đang đọc (`current`):** Thời gian $O(1)$, không gian phụ $O(1)$.
  - **Mở bài mới (`back.append`, `forward.clear`):** Thời gian $O(1)$ cho thao tác thêm vào `back` và $O(k)$ cho `forward.clear()` (với $k$ là số phần tử hiện có trong `forward`).
  - **Quay lại (`back.pop` + `forward.append`):** Thời gian $O(1)$, không gian phụ $O(1)$.
  - **Tiến tới (`forward.pop` + `back.append`):** Thời gian $O(1)$, không gian phụ $O(1)$.
  - **Xem lịch sử:** Thời gian $O(m)$ để duyệt và hiển thị tối đa $m$ phần tử ($m \le 5$ với `back`).