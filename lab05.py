import numpy as np


def tdm_mux_1to1(sig1, sig2):
    """Mã nguồn 5-1: Ghép kênh TDM đồng bộ 2 nguồn tỷ lệ 1 : 1 (mỗi frame 2 slot)."""
    # TODO: Hoàn thiện code
    pass


def tdm_demux_1to1(tdmsig):
    """Mã nguồn 5-1: Tách kênh TDM tỷ lệ 1 : 1. Trả về: (sig1, sig2)."""
    # TODO: Hoàn thiện code
    pass


def tdm_mux_2to1(sig1, sig2):
    """Bài 1: Ghép kênh TDM đồng bộ tỷ lệ 2 : 1 (len(sig1) == 2*l, len(sig2) == l).
    Mỗi frame gồm 3 time slot: 2 mẫu sig1 và 1 mẫu sig2.
    """
    # TODO: Hoàn thiện code
    pass


def tdm_demux_2to1(tdmsig):
    """Bài 1: Tách kênh TDM tỷ lệ 2 : 1. Trả về: (sig1, sig2)."""
    # TODO: Hoàn thiện code
    pass


def tdm_mux(sig1, sig2, r1, r2):
    """Tổng quát: Ghép kênh TDM 2 nguồn tỷ lệ r1 : r2."""
    # TODO: Hoàn thiện code
    pass


def tdm_demux(tdmsig, r1, r2):
    """Tổng quát: Tách kênh TDM 2 nguồn tỷ lệ r1 : r2. Trả về: (sig1, sig2)."""
    # TODO: Hoàn thiện code
    pass
