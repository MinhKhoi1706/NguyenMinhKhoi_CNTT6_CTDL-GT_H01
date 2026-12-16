# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 06
- **Họ tên: Nguyễn Minh Khôi**
- **Lớp: CNTT6**
- **Link repository: https://github.com/MinhKhoi1706/NguyenMinhKhoi_CNTT6_CTDL-GT_H01**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Gemini**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://share.gemini.google/h1ujNz1qgn9p**

## 4.6. Hội viên rời hàng chờ

> Chấm trực tiếp trên file fitzone/hang_doi.py (phương thức roi_hang).

- [ X ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file fitzone/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                                                                                 [100%]
2 passed in 0.01s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("GY-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có GY-111, hội viên đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng GY-111, GY-222, GY-333; hội viên cuối rời hàng, sau đó thêm GY-444
   roi_hang trả True; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm GY-444: to_list() = ['GY-111', 'GY-222', 'GY-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng GY-111, GY-222; gọi roi_hang("GY-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 hội viên, hội viên đó rời hàng | Đúng | |
| TH3. Hội viên cuối rời hàng, sau đó thêm 1 hội viên mới | Đúng | |
| TH4. Mã hội viên không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất (node nằm ở cuối hàng hoặc không tồn tại), hàm phải duyệt tuần tự qua toàn bộ n phần tử từ đầu đến cuối danh sách. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần cập nhật lại các con trỏ liên kết (prev.next hoặc head/tail) và giảm biến _size trong số bước cố định không phụ thuộc vào n. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

- Không giảm, độ phức tạp tổng thể vẫn là O(n). Vì phương thức roi_hang(value) nhận vào giá trị value chứ không nhận sẵn tham chiếu đến node cần xóa, nên chương trình vẫn phải duyệt tuần tự từ đầu danh sách (mất O(n)) để tìm đúng node có giá trị đó trước khi thực hiện thao tác gỡ node O(1).
