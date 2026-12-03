# Measure how big each picture draws the Forgotten One: match his skull face (idle0's) in every frame across sizes.
# Prints, per picture, the scale that makes its skull the idle skull's size (median of the best-matching frames).
# Needs build.py's raw dump (RAW below).
import pickle, numpy as np, cv2, collections, sys
RAW = sys.argv[1] if len(sys.argv) > 1 else '/tmp/foraw.pkl'
R = pickle.load(open(RAW, 'rb'))
def rgb(a):
    al = a[..., 3:4] / 255.0; return (a[..., :3] * al + 128 * (1 - al)).astype(np.uint8)
I = R['idle0'][0]; h = I.shape[0]
bone = (I[..., 3] > 0) & (I[..., 0] > 220) & (I[..., 1] > 120) & (I[..., 2] < 90)
bone[int(h * 0.55):] = False; ys, xs = np.where(bone)
y0, y1, x0, x1 = ys.min() - 40, ys.max() + 30, xs.min() - 40, xs.max() + 40
print('skull box', y0, y1, x0, x1)
T = I[y0:y1, x0:x1]; tpl = cv2.cvtColor(rgb(T), cv2.COLOR_RGB2GRAY)
res = collections.defaultdict(list)
for n, (a, pic) in R.items():
    g = cv2.cvtColor(rgb(a), cv2.COLOR_RGB2GRAY); best = (-1, 0)
    for f in np.arange(0.5, 2.6, 0.02):
        im = cv2.resize(g, None, fx=f, fy=f, interpolation=cv2.INTER_AREA if f < 1 else cv2.INTER_CUBIC)
        if im.shape[0] < tpl.shape[0] or im.shape[1] < tpl.shape[1]: continue
        sc = cv2.matchTemplate(im, tpl, cv2.TM_CCOEFF_NORMED).max()
        if sc > best[0]: best = (sc, f)
    res[pic].append((best[0], best[1], n))
for pic, v in sorted(res.items()):
    v.sort(reverse=True); top = [f for s, f, n in v[:max(2, len(v) // 2)]]
    print(f'{pic:22} scale {np.median(top):.3f}  ', ' '.join(f'{n}:{f:.2f}({s:.2f})' for s, f, n in v))
