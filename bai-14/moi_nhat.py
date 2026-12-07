"""Màn hình "Hoạt động gần đây" của ứng dụng Grab: sự kiện mới nhất hiện trước."""


def latest_first_v1(events):
    """List MỚI các sự kiện theo thứ tự mới nhất trước (events xếp từ cũ tới mới); không sửa events.

    Ý tưởng: Duyệt chỉ số ngược từ cuối về đầu list events và nối dần vào list mới bằng append.
    Độ phức tạp: Thời gian O(n), Bộ nhớ phụ O(n).
    """
    ket_qua = []
    # Duyệt ngược từ phần tử cuối về đầu rồi append -> O(n), không dời phần tử
    for chi_so in range(len(events) - 1, -1, -1):
        ket_qua.append(events[chi_so])
    return ket_qua


def latest_first_v2(events):
    """Cùng kết quả với latest_first_v1, cài theo giải pháp thứ hai.

    Ý tưởng: Duyệt từ cũ tới mới và chèn từng sự kiện vào vị trí 0 của list mới bằng insert(0, ...).
    Độ phức tạp: Thời gian O(n^2) do mỗi lần insert(0, ...) dời phần tử hiện có, Bộ nhớ phụ O(n).
    """
    ket_qua = []
    # Mỗi lần insert(0, su_kien) phải dịch toàn bộ phần tử đang có sang phải -> O(n^2)
    for su_kien in events:
        ket_qua.insert(0, su_kien)
    return ket_qua


def recent_message(events, k):
    """Dòng hiển thị k sự kiện mới nhất, dùng giải pháp đã chọn.

    Ý tưởng: Kiểm tra điều kiện k và danh sách rỗng, lấy danh sách đảo ngược từ latest_first_v1
    rồi cắt tối đa k phần tử đầu tiên để định dạng thông báo.
    Độ phức tạp: Thời gian O(n), Bộ nhớ phụ O(n).
    """
    if type(k) is not int or k <= 0:
        return "Số sự kiện cần hiện phải lớn hơn 0."
    if not events:
        return "Chưa có hoạt động nào."

    danh_sach_moi_nhat = latest_first_v1(events)
    so_luong = min(k, len(danh_sach_moi_nhat))
    cac_su_kien = danh_sach_moi_nhat[:so_luong]
    return f"{so_luong} hoạt động gần nhất: " + ", ".join(str(item) for item in cac_su_kien)


if __name__ == "__main__":
    events = ["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]
    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))
    log = [f"SK{k}" for k in range(200000)]
    print(recent_message(log, 2), "| nhật ký gốc giữ nguyên:", log[0])