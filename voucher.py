"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)

CODE_ERR = "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ"
VALUE_ERR = "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    normalized_code = code_text.strip().upper()
    if len(normalized_code) != 8 or not normalized_code.isalnum() or not normalized_code.startswith("LZ"):
        raise ValueError(CODE_ERR)

    cleaned_value = value_text.strip()
    if not cleaned_value.isdigit():
        raise ValueError(VALUE_ERR)
    value_num = int(cleaned_value)
    if value_num not in VALUES:
        raise ValueError(VALUE_ERR)

    # Kiểm tra xong toàn bộ mới ghi vào lô để giữ nguyên dữ liệu khi lỗi
    new_voucher = [normalized_code, value_num]
    vouchers.append(new_voucher)
    return new_voucher


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    return sum(v[1] for v in vouchers)


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    # Giải pháp 1: duyệt các mã duy nhất, đếm bằng list.count() rồi sắp xếp kết quả
    unique_codes = []
    for voucher in vouchers:
        code = voucher[0]
        if code not in unique_codes:
            unique_codes.append(code)

    all_codes = [voucher[0] for voucher in vouchers]
    duplicates = []
    for code in unique_codes:
        freq = all_codes.count(code)
        if freq >= 2:
            duplicates.append((code, freq))

    duplicates.sort(key=lambda item: item[0])
    return duplicates


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    # Giải pháp 2: đếm tần suất một lượt bằng dict (bảng băm) cho độ phức tạp O(n log n)
    freq_map = {}
    for voucher in vouchers:
        code = voucher[0]
        freq_map[code] = freq_map.get(code, 0) + 1

    duplicates = [(code, freq) for code, freq in freq_map.items() if freq >= 2]
    duplicates.sort(key=lambda item: item[0])
    return duplicates


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    rows = []
    for n in sizes:
        big_batch = make_big_vouchers(n)
        t1_sec = timeit.timeit(lambda: find_duplicates_v1(big_batch), number=number)
        t2_sec = timeit.timeit(lambda: find_duplicates_v2(big_batch), number=number)
        rows.append((n, (t1_sec / number) * 1000.0, (t2_sec / number) * 1000.0))
    return rows