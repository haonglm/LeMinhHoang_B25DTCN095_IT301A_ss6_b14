# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `latest_first_v1(events)` | `events: list` (cũ -> mới) | `list` mới đảo ngược (mới nhất trước) | `[]` -> `[]`; 1 phần tử -> list 1 phần tử; trùng tên vẫn giữ nguyên; không sửa `events`; 200.000 phần tử chạy nhanh |
| `latest_first_v2(events)` | `events: list` (cũ -> mới) | `list` mới giống `latest_first_v1` | Giống `v1` ở dữ liệu nhỏ; chậm nhanh theo `n^2` khi `n` lớn |
| `recent_message(events, k)` | `events: list`, `k: int` | `"k hoạt động gần nhất: s1, s2, ..."` | `k <= 0` -> `"Số sự kiện cần hiện phải lớn hơn 0."`; `events` rỗng -> `"Chưa có hoạt động nào."`; `k > len(events)` -> hiện đủ số sự kiện có; 200.000 sự kiện chạy `< 1s` |

## 2. Giải pháp 1

**Ý tưởng:**
Duyệt chỉ số ngược từ cuối về đầu list `events` và dùng `append` thêm từng phần tử vào list mới. Mỗi phần tử chỉ thêm một lần vào cuối nên không phải dịch các phần tử đã có.

**Minh họa trên ví dụ ở mục 1:**
Với `["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`, duyệt ngược ra `['Nhận ưu đãi', 'Đặt GrabFood', 'Đánh giá 5 sao', 'Thanh toán 25.000đ', 'Đặt GrabBike']`; với `k = 3` in `"3 hoạt động gần nhất: Nhận ưu đãi, Đặt GrabFood, Đánh giá 5 sao"`.

**Mã giả:**

```text
ham latest_first_v1(events):
    ket_qua <- []
    voi i tu len(events) - 1 giam ve 0:
        ket_qua.append(events[i])
    tra ve ket_qua
```

## 3. Giải pháp 2

**Ý tưởng:**
Duyệt xuôi từng phần tử của `events` và gọi `insert(0, item)` để chèn vào đầu list mới. Cách này giữ đúng thứ tự mới nhất trước nhưng mỗi lần chèn đầu phải dịch các phần tử hiện có sang phải.

**Minh họa trên ví dụ ở mục 1:**
Chèn lần lượt từ đầu đến cuối vào vị trí `0` của list mới ra `['Nhận ưu đãi', 'Đặt GrabFood', 'Đánh giá 5 sao', 'Thanh toán 25.000đ', 'Đặt GrabBike']`.

**Mã giả:**

```text
ham latest_first_v2(events):
    ket_qua <- []
    voi item trong events:
        ket_qua.insert(0, item)
    tra ve ket_qua
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 25.000 | 0.002295 | 0.085665 | 25.000 lần `append` (0 lần dịch) | 312.487.500 tham chiếu dịch |
| 50.000 | 0.004501 | 0.360422 | 50.000 lần `append` (0 lần dịch) | 1.249.975.000 tham chiếu dịch |
| 100.000 | 0.009271 | 1.382603 | 100.000 lần `append` (0 lần dịch) | 4.999.950.000 tham chiếu dịch |

**Phiên bản Python và máy đo:** Python 3.14.6 trên máy LENOVO (Model 83JC), AMD Ryzen 5 7235HS, 24576MB RAM, Windows 11 Home Single Language 64-bit (số đo chạy mô phỏng; hãy chạy lại trên máy của bạn trước khi nộp).

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | `O(n)` | `O(n^2)` |
| Bộ nhớ phụ (Big-O) | `O(n)` | `O(n)` |
| Kết quả đo | Nhanh, tăng tuyến tính theo `n` | Chậm dần theo `n^2` khi `n` lớn |
| Dễ đọc, dễ bảo trì | Rõ ràng, dễ theo dõi chỉ số ngược | Ngắn gọn nhưng dễ chậm khi `n` lớn |
| Phù hợp với bối cảnh | Rất phù hợp với nhật ký tới 200.000 sự kiện cần `< 1s` | Không phù hợp với nhật ký lớn |

**Giải pháp được chọn và lý do:**
Chọn Giải pháp 1 (`latest_first_v1`) cho `recent_message` vì chạy `O(n)` không tốn chi phí dịch tham chiếu và hoàn thành nhanh hơn nhiều giới hạn 1 giây trên 200.000 sự kiện, trong khi Giải pháp 2 tốn `O(n^2)` lượt dịch tham chiếu.

## 6. Chạy tay

Chạy tay trên `["A", "B", "C", "D"]`:

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | `i = 3 ("D")`: `["D"]` (dịch 0) | Chèn `"A"` đầu: `["A"]` (dịch 0) |
| 2 | `i = 2 ("C")`: `["D", "C"]` (dịch 0) | Chèn `"B"` đầu: `["B", "A"]` (dịch 1) |
| 3 | `i = 1 ("B")`: `["D", "C", "B"]` (dịch 0) | Chèn `"C"` đầu: `["C", "B", "A"]` (dịch 2) |
| 4 | `i = 0 ("A")`: `["D", "C", "B", "A"]` (dịch 0) | Chèn `"D"` đầu: `["D", "C", "B", "A"]` (dịch 3) |

Số tham chiếu phải dịch: giải pháp 1 `0`, giải pháp 2 `6`.
