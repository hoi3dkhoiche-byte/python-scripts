import numpy as np
from scipy import signal

C = 299792458.0


def digital_signal(bits, samples_per_bit=50):
    """Bài 1: Tạo tín hiệu số bậc thang từ chuỗi bit, mỗi bit giữ samples_per_bit mẫu."""
    # TODO: Hoàn thiện code
    pass


def sine_at_quarters(f0, phases_deg):
    """Bài 2: Tính biên độ sóng sin (A=1, tần số f0) với các pha ban đầu (độ)
    tại các thời điểm t = 0, T/4, T/2, 3T/4.
    Trả về mảng 2D kích thước (len(phases_deg), 4).
    """
    # TODO: Hoàn thiện code
    pass


def square_wave_stats(f0, duty, fs=10000, duration=0.1):
    """Bài 3: Tạo sóng vuông tần số f0, duty cycle (0..1).
    Trả về: (high_percent, mean_val) — tỉ lệ % mẫu > 0 và giá trị trung bình.
    """
    # TODO: Hoàn thiện code
    pass


def square_synth(t, amplitude, f0, k_max):
    """Bài 4 (Mã nguồn 2-11): Tổng hợp sóng vuông từ các sóng hài bậc lẻ k = 1, 3, ..., <= k_max."""
    # TODO: Hoàn thiện code (tính out)
    out = np.zeros_like(t, dtype=float)
    return amplitude * (4 / np.pi) * out


def max_nyquist_k(f0, samp_rate):
    """Bài 4c: Tìm k_max lẻ lớn nhất thỏa mãn điều kiện Nyquist (k_max * f0 < samp_rate / 2)."""
    # TODO: Hoàn thiện code
    pass


def fsl_db(d, f):
    """Bài 5: Tính suy hao không gian tự do FSL (dB) với khoảng cách d (m) và tần số f (Hz)."""
    # TODO: Hoàn thiện code
    pass


def received_power(p_tx, g_tx, g_rx, d, f):
    """Bài 5: Tính công suất thu (dBm) theo công thức Friis: P_thu = P_phat + G_phat + G_thu - FSL_dB."""
    # TODO: Hoàn thiện code
    pass


def nrz_encode_bipolar(bits, samples_per_bit=4):
    """Bài 6 (Phát): Mã hóa NRZ lưỡng cực (1 -> +1, 0 -> -1), mỗi bit giữ samples_per_bit mẫu."""
    # TODO: Hoàn thiện code
    pass


def add_awgn(sig, snr_db, rng):
    """Bài 6 (Kênh): Cộng nhiễu Gauss vào tín hiệu sig theo mức snr_db."""
    # TODO: Hoàn thiện code
    pass


def nrz_decode_ber(tx_bits, rx_wave, samples_per_bit=4):
    """Bài 6 (Thu & Đo): Lấy trung bình mỗi bit, quyết định theo ngưỡng 0, trả về (rx_bits, ber)."""
    # TODO: Hoàn thiện code
    pass
