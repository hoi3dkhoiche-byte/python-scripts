import numpy as np


def pcm_encode(s, n, vmin, vmax):
    """Mã nguồn 4-1 & Bài 3: Lượng tử hóa và mã hóa nhị phân PCM (MSB trước).
    Trả về: (coded, q, dl)
    """
    # TODO: Hoàn thiện code
    pass


def pcm_decode(coded, n, vmin, dl):
    """Bài 1: Giải mã PCM từ chuỗi bit coded (mỗi từ mã n bit, MSB trước).
    Công thức: q = vmin + dl / 2 + i * dl.
    Trả về mảng NumPy tín hiệu sau giải mã.
    """
    # TODO: Hoàn thiện code
    pass


def pcm_metrics(s, q, coded, n, vmin, vmax):
    """Bài 3: Tính các thông số PCM: (L, dl, total_bits, max_error)."""
    # TODO: Hoàn thiện code
    pass


def dm_encode(x, delta):
    """Mã nguồn 4-2 & Bài 4: Điều chế Delta (bắt đầu từ xn[0] = 0).
    Nếu x[i] >= xn[i]: bit 1 và +delta; ngược lại: bit 0 và -delta.
    Trả về: (d, xn) với len(xn) == len(d) + 1.
    """
    # TODO: Hoàn thiện code
    pass


def dm_decode(d, delta):
    """Bài 2: Giải mã Delta từ chuỗi bit d (bắt đầu từ 0; bit 1 cộng delta, bit 0 trừ delta).
    Trả về mảng NumPy hàm bậc thang xn (độ dài len(d) + 1).
    """
    # TODO: Hoàn thiện code
    pass
