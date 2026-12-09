import numpy as np

def pcm_encode(s, n, vmin, vmax):
    s = np.asarray(s, dtype=float)
    L = 2 ** n
    dl = (vmax - vmin) / L
    part = np.linspace(vmin, vmax, L + 1)
    code = np.linspace(vmin - dl / 2, vmax + dl / 2, L + 2)
    ind = np.searchsorted(part, s)
    q = code[ind].copy()
    ind = np.where(ind != 0, ind - 1, ind)
    q = np.where(q == vmin - dl / 2, vmin + dl / 2, q)
    coded = [int(b) for idx in ind for b in np.binary_repr(idx, width=n)]
    return coded, q, dl

def pcm_decode(coded, n, vmin, dl):
    bits = np.asarray(coded).reshape(-1, n)
    ind = bits @ (2 ** np.arange(n - 1, -1, -1))
    return vmin + dl / 2 + ind * dl

x = np.linspace(0, 4 * np.pi, 101)
s = 8 * np.sin(x)
coded, q, dl = pcm_encode(s, n=4, vmin=-8, vmax=8)
q_dec = pcm_decode(coded, n=4, vmin=-8, dl=dl)
print("Khớp quantized signal:", np.allclose(q_dec, q))
print("10 bit đầu:", coded[:10])