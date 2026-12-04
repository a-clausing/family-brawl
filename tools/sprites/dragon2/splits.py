# Find cut points for touching frames: split the widest piece at its emptiest column until each row has its frame count.
import sys, json, numpy as np
sys.path.insert(0, '..')
from scipy import ndimage as nd
import config as C
from dogsheet import load
from stdsheet import foreground_auto, find_frames
out = {}
for name, lay in C.IMAGES:
    img, A = load(getattr(C, 'SRC', {}).get(name, C.D + name + '.png')); FG = nd.binary_opening(foreground_auto(A), iterations=1)
    bands, rows = find_frames(A, 6, {}, rowgap=20, rowcuts=C.ROWCUTS.get(name, ()))
    exp = C.EXPECT.get(name, [sum(n for _, n in lay)])
    sp = {}
    for r, (band, segs) in enumerate(zip(bands, rows)):
        segs = list(segs); col = FG[band[0]:band[1]].sum(0)
        while len(segs) < exp[r]:
            i = max(range(len(segs)), key=lambda k: segs[k][1] - segs[k][0]); a, b = segs[i]
            lo, hi = a + int((b - a) * 0.2), b - int((b - a) * 0.2)
            x = lo + int(np.argmin(col[lo:hi])); segs[i:i + 1] = [(a, x), (x, b)]; sp.setdefault(r, []).append(x)
        assert len(segs) == exp[r], (name, r, segs)
    out[name] = getattr(C, 'MANUAL', {}).get(name) or {str(k): sorted(v) for k, v in sp.items()}
    print(name, out[name])
json.dump(out, open('splits.json', 'w'))
