# Separate Raven Boy from Shadow Pup in frames where they're drawn joined (the special's pointing frame, the super's launch):
# a top-to-bottom seam through the fewest drawn pixels between them (like the dragon's autosplit), keep the side Raven is on.
import numpy as np
from scipy import ndimage as nd
def seam(alpha, x, half):
    h, w = alpha.shape; lo, hi = max(0, x - half), min(w, x + half)
    C = alpha[:, lo:hi].astype(float) * 10 + 0.01; D = C.copy(); back = np.zeros(C.shape, int)
    for y in range(1, h):
        prev = np.stack([np.r_[np.inf, D[y - 1, :-1]] + 0.3, D[y - 1], np.r_[D[y - 1, 1:], np.inf] + 0.3])
        k = prev.argmin(0); D[y] += prev[k, np.arange(C.shape[1])]; back[y] = k - 1
    xs = [int(np.argmin(D[-1] + 0.02 * np.abs(np.arange(C.shape[1]) - (x - lo))))]
    for y in range(h - 1, 0, -1): xs.append(xs[-1] + back[y, xs[-1]])
    return [lo + v for v in xs[::-1]]   # seam x for each row, top to bottom
def keep_left(img, frac, half_frac=0.18, top=0.0):
    """Raven is on the left (they face right). frac = where to look for the gap, as a fraction of the width.
    top: rows above this fraction of the height are kept whole (Raven's raised fist reaches over the pup's head)."""
    a = img[..., 3] > 0; h, w = a.shape; y0 = int(h * top)
    xs = seam(a[y0:], int(w * frac), int(w * half_frac))
    m = np.zeros_like(a); m[:y0] = True
    for y, x in enumerate(xs): m[y0 + y, :x] = True
    out = img.copy(); out[~m] = 0
    lab, n = nd.label(out[..., 3] > 0)   # drop crumbs of the pup left on Raven's side
    if n > 1:
        sz = nd.sum(out[..., 3] > 0, lab, range(1, n + 1))
        for i, s in enumerate(sz):
            if s < 0.04 * sz.max(): out[lab == i + 1] = 0
    return out
