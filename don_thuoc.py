"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền].
Các thao tác dọn danh sách làm TẠI CHỖ (sửa chính list, không tạo list mới),
trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

import re


SAMPLE = [
    ["PC1001", "MOI", 120000],
    ["PC1002", "HUY", 45000],
    ["PC1003", "MOI", 89000],
    ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1005", "MOI", 56000],
    ["PC1006", "MOI", 310000],
]


def make_orders():
    """Trả về bản sao danh sách mẫu."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """120000 -> '120.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái MOI vào cuối danh sách."""
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    code = code.strip().upper()

    if not re.fullmatch(r"PC[0-9]{4}", code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    try:
        amount_text = str(amount_text).strip()

        if not re.fullmatch(r"[0-9]+", amount_text):
            raise ValueError

        amount = int(amount_text)

        if amount <= 0:
            raise ValueError

    except (ValueError, TypeError):
        raise ValueError("Số tiền phải là số nguyên dương")

    new_order = [code, "MOI", amount]
    orders.append(new_order)

    return new_order


def cancel_order(orders, code):
    """Hủy tất cả đơn có mã code đang ở trạng thái MOI."""
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    code = code.strip().upper()

    if not re.fullmatch(r"PC[0-9]{4}", code):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    cancelled_count = 0

    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1

    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {code} đang chờ")

    return cancelled_count


def compact(orders):
    """Dồn đơn MOI lên đầu, đơn HUY về cuối bằng hai chỉ số."""
    write_idx = 0
    assignment_count = 0

    for read_idx in range(len(orders)):
        if orders[read_idx][1] == "MOI":
            if write_idx != read_idx:
                orders[write_idx], orders[read_idx] = (
                    orders[read_idx],
                    orders[write_idx],
                )
                assignment_count += 2

            write_idx += 1

    return write_idx, assignment_count


def drop_cancelled(orders):
    """Bỏ đơn HUY tại chỗ bằng cách dồn rồi cắt phần đuôi."""
    old_length = len(orders)

    kept_count, _ = compact(orders)

    del orders[kept_count:]

    return old_length - kept_count


def merge_duplicates(orders):
    """Gộp các đơn trùng mã đứng liền nhau, giữ đơn đầu tiên."""
    if not orders:
        return 0

    write_idx = 1

    for read_idx in range(1, len(orders)):
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            if write_idx != read_idx:
                orders[write_idx] = orders[read_idx]

            write_idx += 1

    removed_count = len(orders) - write_idx

    del orders[write_idx:]

    return removed_count


def reverse_in_place(orders):
    """Đảo ngược danh sách tại chỗ bằng hai chỉ số."""
    left_idx = 0
    right_idx = len(orders) - 1

    while left_idx < right_idx:
        orders[left_idx], orders[right_idx] = (
            orders[right_idx],
            orders[left_idx],
        )

        left_idx += 1
        right_idx -= 1
