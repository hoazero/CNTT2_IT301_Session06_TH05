
"""Nghiệp vụ sao kê tài khoản trên ứng dụng MB Bank.

Lịch sử giao dịch là list, cũ trước mới sau; mỗi giao dịch là [mã, nội dung, số tiền] (số tiền âm là tiền ra).
Sao kê hiển thị mới nhất trước.
"""
import sys
import timeit

SAMPLE = [
    ["MB001", "Lương tháng 10", 15000000], ["MB002", "Tiền điện", -650000], ["MB003", "Chuyển khoản cho mẹ", -2000000],
    ["MB004", "Hoàn tiền Shopee", 120000], ["MB005", "Tiền nhà", -4500000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"MB{k + 1:06d}", "Giao dịch", (k % 7 - 3) * 10000] for k in range(n)]


def money(amount):
    """Có sẵn. -650000 -> "-650.000đ", 120000 -> "+120.000đ"."""
    return ("+" if amount > 0 else "-") + f"{abs(amount):,}".replace(",", ".") + "đ"


def statement_slow(txs):
    """Có sẵn. Bản cũ: list mọi giao dịch, mới nhất trước, dựng bằng insert(0, ...)."""
    result = []
    for tx in txs:
        result.insert(0, tx)
    return result


def add_tx(txs, content, amount_text):
    """Ghi giao dịch vào cuối, mã "MB" + số thứ tự 3 chữ số (ít nhất)."""
    # Chuẩn hóa nội dung.
    content = content.strip()

    if not content:
        raise ValueError("Nội dung không được để trống")

    # Kiểm tra số tiền là số nguyên khác 0.
    try:
        amount = int(amount_text)
    except (ValueError, TypeError):
        raise ValueError(
            "Số tiền phải là số nguyên khác 0 (âm là tiền ra)"
        )

    if amount == 0:
        raise ValueError(
            "Số tiền phải là số nguyên khác 0 (âm là tiền ra)"
        )

    # Tìm số thứ tự giao dịch tiếp theo.
    max_id = 0

    for tx in txs:
        try:
            number = int(tx[0][2:])
            if number > max_id:
                max_id = number
        except (ValueError, TypeError, IndexError):
            continue

    code = f"MB{max_id + 1:03d}"
    new_tx = [code, content, amount]

    # Thêm giao dịch vào cuối lịch sử.
    txs.append(new_tx)

    return new_tx


def latest_first(txs, k):
    """List k giao dịch gần nhất, mới nhất trước, không làm đổi lịch sử."""
    result = []

    # Chỉ duyệt tối đa k phần tử từ cuối danh sách.
    start = max(0, len(txs) - k)

    for i in range(len(txs) - 1, start - 1, -1):
        result.append(txs[i])

    return result


def capacity_steps(n):
    """Ghi nhận dung lượng list khi bắt đầu và mỗi khi dung lượng thay đổi."""
    data = []
    steps = []

    # Ghi nhận dung lượng ban đầu.
    old_size = sys.getsizeof(data)
    steps.append((0, old_size))

    # Thêm lần lượt n phần tử.
    for i in range(1, n + 1):
        data.append(0)

        new_size = sys.getsizeof(data)

        # Chỉ ghi nhận khi dung lượng thay đổi.
        if new_size != old_size:
            steps.append((i, new_size))
            old_size = new_size

    return steps


def benchmark(sizes, number=3):
    """Đo thời gian bản cũ và bản mới, trả về thời gian mili giây."""
    rows = []

    for n in sizes:
        txs = make_big_txs(n)

        # Đo thời gian bản cũ.
        slow_time = timeit.timeit(
            lambda: statement_slow(txs),
            number=number
        )

        # Đo thời gian bản mới.
        fast_time = timeit.timeit(
            lambda: latest_first(txs, n),
            number=number
        )

        # Quy đổi giây sang mili giây và lấy trung bình mỗi lần chạy.
        slow_ms = slow_time * 1000 / number
        fast_ms = fast_time * 1000 / number

        rows.append((n, slow_ms, fast_ms))

    return rows
