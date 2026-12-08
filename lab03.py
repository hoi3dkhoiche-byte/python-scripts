import numpy as np

N = 200
HALF = N // 2


# ======================== PHẦN 1: MÃ HÓA (trả về t, x) ========================

def nrz_l(bits, bitrate=1.0):
    """NRZ-L: bit 0 -> mức cao (1), bit 1 -> mức thấp (0)."""
    # TODO: Hoàn thiện code
    pass


def nrzi(bits, bitrate=1.0):
    """Bài 2 (Mã nguồn 3-2) - NRZI: khởi đầu mức thấp (0); bit 0 giữ mức, bit 1 đảo mức."""
    # TODO: Hoàn thiện code
    pass


def ami(bits, bitrate=1.0):
    """Bipolar-AMI: bit 0 -> 0; bit 1 -> +1, -1 xen kẽ (bit 1 đầu là +1)."""
    # TODO: Hoàn thiện code
    pass


def pseudoternary(bits, bitrate=1.0):
    """Bài 3 (Mã nguồn 3-4) - Pseudoternary: bit 1 -> 0; bit 0 -> +1, -1 xen kẽ (bit 0 đầu là +1)."""
    # TODO: Hoàn thiện code
    pass


def manchester(bits, bitrate=1.0):
    """Manchester: bit 0 -> (+1, -1), bit 1 -> (-1, +1); mỗi nửa dài HALF mẫu."""
    # TODO: Hoàn thiện code
    pass


def diff_manchester(bits, bitrate=1.0):
    """Bài 4 (Mã nguồn 3-6) - Differential Manchester:
    Cặp khởi đầu trước bit 0 là (+1, -1); bit 0 giữ nguyên cặp, bit 1 đảo cặp.
    """
    # TODO: Hoàn thiện code
    pass


def b8zs(bits, bitrate=1.0):
    """B8ZS: dựa trên AMI (last = -1), thay 8 bit 0 liên tiếp bằng 000VB0BV."""
    # TODO: Hoàn thiện code
    pass


def hdb3(bits, bitrate=1.0):
    """Bài 5 (Mã nguồn 3-8) - HDB3: dựa trên AMI (last = -1, ones = 0),
    thay 4 bit 0 liên tiếp bằng 000V (lẻ số 1) hoặc B00V (chẵn số 1).
    """
    # TODO: Hoàn thiện code
    pass


# ======================== PHẦN 2: GIẢI MÃ (Bài 6 - trả về chuỗi bit) ========================

def nrz_l_decode(x):
    """Giải mã NRZ-L từ dạng sóng x (mỗi bit N mẫu)."""
    # TODO: Hoàn thiện code
    pass


def nrzi_decode(x):
    """Giải mã NRZI từ dạng sóng x (mức khởi đầu 0)."""
    # TODO: Hoàn thiện code
    pass


def ami_decode(x):
    """Giải mã Bipolar-AMI từ dạng sóng x."""
    # TODO: Hoàn thiện code
    pass


def pseudoternary_decode(x):
    """Giải mã Pseudoternary từ dạng sóng x."""
    # TODO: Hoàn thiện code
    pass


def manchester_decode(x):
    """Giải mã Manchester từ dạng sóng x."""
    # TODO: Hoàn thiện code
    pass


def diff_manchester_decode(x):
    """Giải mã Differential Manchester từ dạng sóng x (cặp khởi đầu (+1, -1))."""
    # TODO: Hoàn thiện code
    pass
