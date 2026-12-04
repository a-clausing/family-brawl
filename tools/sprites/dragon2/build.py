# Cut the Forgotten One's high-detail pictures into frames. Run: HD=3 python3 build.py  -> frames.pkl, lineup.png
# Each picture can draw him at its own size, so KPIC scales each picture to match the idle picture (checked with heads.png).
import pickle, sys, os, json, numpy as np
from scipy import ndimage as nd
sys.path.insert(0, '..')
import config as C
from dogsheet import load, down, trim
from stdsheet import foreground_auto, find_frames, cut, despill, bg_color
from PIL import Image
HD = float(os.environ.get('HD', '1')); HD = int(HD) if HD.is_integer() else HD   # a fraction is fine too (the Dragon uses 1.75)
SP = json.load(open('splits.json'))
KPIC = getattr(C, 'KPIC', {}); KFRAME = getattr(C, 'KFRAME', {})

R = {}; BG = None
for name, lay in C.IMAGES:
    img, A = load(getattr(C, 'SRC', {}).get(name, C.D + name + '.png')); A = A.astype(int); BG = bg_color(A)
    FG = nd.binary_opening(foreground_auto(A), iterations=1)
    bands, rows = find_frames(A, 6, {int(k): v for k, v in SP[name].items()}, rowgap=20, rowcuts=C.ROWCUTS.get(name, ()))
    raws = [cut(A, img, FG, bands[r], a, b) for r, segs in enumerate(rows) for a, b in segs]
    names = [f'{k}{j}' for k, n in lay for j in range(n)]
    assert len(raws) == len(names), (name, len(raws), len(names))
    for n, r in zip(names, raws): R[n] = (trim(r), name)

ih = np.median([R[f'idle{j}'][0].shape[0] for j in range(6)])
SCALE = C.IDLE_H * HD / ih
print('idle height on the pictures', ih, 'scale', round(SCALE, 4))


def anchor(d, mode='body'):
    al = d[..., 3] > 0; ys, xs = np.where(al); feet = int(ys.max()) + 1; top = int(ys.min()); h = feet - top
    if mode == 'center': ax = d.shape[1] * 0.5
    else:
        band = np.zeros_like(al); band[top + int(h * 0.5):feet] = True
        cols = np.where((al & band).sum(0) > max(2, h * 0.3))[0]
        ax = float((cols.min() + cols.max()) / 2) if len(cols) else d.shape[1] * 0.5
    return dict(img=d, ax=ax, ay=feet, h=h, w=d.shape[1])


def nogreen(d):   # green screen trapped between limbs, and a teal smudge on one idle wing: the dragon has no green or teal
    c = d[..., :3].astype(int); g = ((c[..., 1] > c[..., 0] + 25) & (c[..., 1] > c[..., 2] + 25)) | ((c[..., 1] > c[..., 0] + 40) & (c[..., 2] > c[..., 0] + 40)) | (c[..., 1] > c[..., 0] + 12)
    d = d.copy(); d[g, 3] = 0; return d


def unlime(d):   # the idle picture has a lime-yellow smudge where his wing meets his leg: paint it the wing's orange
    c = d[..., :3].astype(int); m = (c[..., 1] > c[..., 0] * 0.84) & (c[..., 1] > 140) & (c[..., 2] < 200) & (d[..., 3] > 0)
    d = d.copy(); r = np.maximum(c[..., 0], c[..., 1]); d[m, 0] = r[m]; d[m, 1] = (r[m] * 0.6).astype(np.uint8); d[m, 2] = (c[m, 2] * 0.3).astype(np.uint8)
    return d


def keepbig(d):   # drop loose bits of a neighbouring frame (a wing tip or claw that crossed a cut)
    lab, n = nd.label(d[..., 3] > 0)
    if n < 2: return d
    sz = nd.sum(np.ones(lab.shape), lab, range(1, n + 1)); big = sz.max(); d = d.copy()
    for i, z in enumerate(sz):
        if z < big * 0.04: d[lab == i + 1, 3] = 0
    return trim(d)


def frame(n):
    raw, pic = R[n]; s = SCALE * KFRAME.get(n.rstrip('0123456789'), KPIC.get(pic, 1.0))
    mode = 'center' if n in ('roll1', 'roll2', 'roll3') else 'body'
    d = keepbig(nogreen(despill(trim(down(raw, s)), BG)))
    if n.startswith('idle'): d = unlime(d)
    return anchor(d, mode)


def torso_x(f):   # middle of his torso (rows 22-45% down, columns at least 60% solid)
    a = f['img'][..., 3] > 0; top = int(np.where(a.any(1))[0].min()); h = f['ay'] - top
    b = a[top + int(h * .22):top + int(h * .45)]; c = np.where(b.sum(0) > b.shape[0] * 0.6)[0]
    return (c.min() + c.max()) / 2 if len(c) else None


main = {}
for n in R:
    if n.startswith('super'): continue
    k = n.rstrip('0123456789'); main.setdefault(k, []).append(frame(n))
# Walk: line every frame up by his torso, not his legs (a long stride moved the leg-based anchor ~10 game px and his
# body lurched back and forth; Alex: "a little glitchy especially in his walk"). Same torso spot as in idle.
IT = float(np.mean([torso_x(f) - f['ax'] for f in main['idle']]))
for f in main['walk']:
    t = torso_x(f)
    if t is not None: f['ax'] = t - IT
sup = [frame(f'super{j}') for j in range(12)]
raw_pose = R[f'super{C.POSE}'][0]
pickle.dump(R, open("/tmp/drraw.pkl", "wb"))   # for headscale.py
pickle.dump((main, sup, {}, raw_pose, SCALE * KPIC.get('13-super', 1.0), {}), open('frames.pkl', 'wb'))
for k, v in main.items(): print(f'{k:8}', len(v), [f['img'].shape[:2] for f in v][:3])

items = [(k + str(j), f) for k, v in main.items() for j, f in enumerate(v)] + [('S' + str(j), f) for j, f in enumerate(sup)]
cw = int(max(f['w'] for _, f in items)) + 10; chh = int(max(f['img'].shape[0] for _, f in items)) + 20; per = 10
L = Image.new('RGBA', (cw * per, chh * ((len(items) + per - 1) // per)), (70, 70, 80, 255))
for i, (nm, f) in enumerate(items):
    x, y = (i % per) * cw, (i // per) * chh; im = Image.fromarray(f['img'], 'RGBA')
    L.paste(im, (int(x + cw / 2 - f['ax']), int(y + chh - 8 - f['ay'])), im)
L.save('lineup.png'); print('lineup', L.size)
