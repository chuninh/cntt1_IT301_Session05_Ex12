
"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """
    Xóa tại chỗ mọi đơn đã hủy, giữ thứ tự các đơn còn lại.

    Trả về số đơn đã xóa.
    Sử dụng hai chỉ số đọc/ghi để chỉ duyệt danh sách một lần.
    """
    read_index = 0
    write_index = 0
    original_size = len(orders)

    # Chỉ duyệt mỗi phần tử đúng một lần.
    for read_index in range(original_size):
        order = orders[read_index]

        if not is_cancelled(order[1]):
            # Ghi đè vào vị trí trống hoặc vị trí đã đọc qua.
            orders[write_index] = order
            write_index += 1

    # Xóa phần đuôi không còn sử dụng.
    # Xóa lát cắt giúp giữ nguyên đối tượng list ban đầu.
    del orders[write_index:]

    return original_size - write_index


def keep_last(orders, k):
    """
    Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự.

    Trả về số đơn đã bỏ.
    """
    original_size = len(orders)

    # k <= 0: xóa toàn bộ danh sách tại chỗ.
    if k <= 0:
        del orders[:]
        return original_size

    # k >= số phần tử: không cần thay đổi danh sách.
    if k >= original_size:
        return 0

    # Vị trí bắt đầu của k phần tử cuối.
    start_index = original_size - k

    # Dời k phần tử cuối lên đầu.
    # Ghi từ trái sang phải để không ghi đè dữ liệu nguồn
    # chưa được đọc: vị trí đích luôn nhỏ hơn vị trí nguồn.
    for offset in range(k):
        orders[offset] = orders[start_index + offset]

    # Xóa phần đuôi thừa, giữ nguyên đối tượng list.
    del orders[k:]

    return original_size - k


def cleanup_message(orders, k):
    """
    Dọn đơn đã hủy rồi giữ k đơn mới nhất.
    Trả về dòng thông báo kết quả.
    """
    removed_cancelled = remove_cancelled(orders)
    removed_old = keep_last(orders, k)
    remaining = len(orders)

    return (
        f"Đã xóa {removed_cancelled} đơn hủy, "
        f"bỏ {removed_old} đơn cũ, còn {remaining} đơn."
    )


if __name__ == "__main__":
    orders = [
        ("GF1", "DONE"),
        ("GF2", "CANCELLED"),
        ("GF3", " cancelled "),
        ("GF4", "DONE"),
        ("GF5", "PENDING"),
        ("GF6", "Cancelled"),
        ("GF7", "DONE"),
    ]

    same = orders

    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)

    big = [
        (f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE")
        for k in range(200000)
    ]

    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])
