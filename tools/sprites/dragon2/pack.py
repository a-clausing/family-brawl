# Pack the Ancient Dragon's high-detail frames (frames.pkl from build.py) -> forgotten.json; then update_data.py. Run with the same HD as build.py.
# Effects: 12-special-fx.png (three void orbs with flame trails; a small burst and a big one) and 14-super-fx.png (the black
# hole growing in three steps; its explosion in three steps).
import numpy as np, pickle, json, sys
from PIL import Image
from scipy import ndimage as nd
sys.path.insert(0, '..')
from dogsheet import down, trim, load
from stdsheet import despill, bg_color, foreground_auto, find_frames, cut
from hd import HD, atlas_hd, shrink
import config as C
main, sup, _, raw_pose, SUPK, _ = pickle.load(open('frames.pkl', 'rb'))
BG = bg_color(np.asarray(Image.open(C.D + '01-idle.png').convert('RGB')).astype(int))
FX = {}
for pic, lay in C.FX.items():
    img, A = load(C.D + pic + '.png'); A = A.astype(int); FG = nd.binary_opening(foreground_auto(A), iterations=1)
    bands, rows = find_frames(A, 30, {}, rowgap=getattr(C, 'FXGAP', {}).get(pic, 20))
    for (name, n), band, segs in zip(lay, bands, rows):
        segs = list(segs); col = FG[band[0]:band[1]].sum(0)
        while len(segs) < n:   # pieces that touch (the second dragon's fire reaches the third one's tail): cut at the emptiest column
            i = max(range(len(segs)), key=lambda q: segs[q][1] - segs[q][0]); a, b = segs[i]
            lo, hi = a + int((b - a) * 0.2), b - int((b - a) * 0.2); x = lo + int(np.argmin(col[lo:hi])); segs[i:i + 1] = [(a, x), (x, b)]
            print('split', pic, name, x)
        assert len(segs) == n, (pic, name, segs)
        for j, (x0, x1) in enumerate(segs): FX[f'{name}{j}'] = trim(cut(A, img, FG, band, x0, x1))


def prop(name, key, width=None, k=None, dv=2, anchor='c'):
    r = FX[key]; s = k if k else width * HD / r.shape[1]
    im = despill(trim(down(r, s)), BG); h, w = im.shape[:2]
    return (name, im, w / 2 if anchor == 'c' else (w if anchor == 'r' else 0), h / 2 if anchor != 'b' else h, dv)




def front(item):   # fireballs with a trail: anchor on the ball at the front
    n, im, _, _, dv = item; h, w = im.shape[:2]; return (n, im, w - h / 2, h / 2, dv)


it = [(f'{k}{j}', f['img'], f['ax'], f['ay'], 2) for k, lst in main.items() for j, f in enumerate(lst)]
it += [front(prop(f'fball{j}', f'fball{j}', w)) for j, w in enumerate((70, 90, 110))]       # Fireball in flight (flame trail behind)
it += [prop(f'fburst{j}', f'fburst{j}', w, anchor='b') for j, w in enumerate((100, 140))]   # small hit burst, big burst
src, pos, n = atlas_hd(it); print('main atlas', n // 1024, 'KB', len(pos), 'frames')
spr = {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5]))] for k, v in pos.items()}
# no kick picture was sent: the kick is the throw row's claw swipe (guard, wind-up, full reach, back); the jump kick is his jump's
# claws-forward frames; grabs use the throw row as usual
for a_, b_ in {'kick0': 'punch0', 'kick1': 'throw1', 'kick2': 'throw2', 'kick3': 'throw0', 'jkick0': 'jump2', 'jkick1': 'jump3', 'jkick2': 'jump3',
               'lpunch1': 'throw0', 'hpunch3': 'throw1', 'hpunch4': 'throw2', 'hpunch5': 'throw2'}.items(): spr[a_] = spr[b_]
# where the fireball leaves: the fire glowing in his mouth in special frame 3, above his feet
f3 = main['special'][3]; im3 = f3['img'].astype(int)
core = (im3[..., 3] > 200) & (im3[..., 0] > 230) & (im3[..., 1] > 170) & (im3[..., 2] < 140)
ys, xs = np.where(core); keep = xs > np.percentile(xs, 80); hx, hy = xs[keep].mean(), ys[keep].mean()
hand = [round((hx - f3['ax']) / HD / 2, 1), round((f3['ay'] - hy) / HD / 2, 1)]; print('mouth', hand)
mainj = {'src': src, 'spr': spr, 'hand': hand}

# Super sheet: frames 0-11 (0 crouch, 1 rearing with wings spread, roaring = the close-up, 2 launch, 3 rising, 4 flying, 5 starts
# breathing fire down, 6-7 breathing fire down onto the ground, 8 the fire dies down, 9 dropping, 10 landing in a cloud of dust,
# 11 stance). The flying frames 3-9 are anchored at the top middle of his body (the game draws them at his flying height);
# 'gy' = how far below that point the ground fire of frames 6-7 is, 'fx' = how far ahead of it the fire hits the ground.
# 'boom0-2' the fire's ground explosion.
P = C.POSE
it = []; meta = {}
for j, f in enumerate(sup):
    if 3 <= j <= 9:
        al = f['img'][..., 3] > 0; ys, xs = np.where(al); top = ys.min(); h = ys.max() - top
        band = al[top:top + int(h * 0.35)] if j in (5, 6, 7, 8) else al[top:]
        cx = (np.where(band.any(0))[0].min() + np.where(band.any(0))[0].max()) / 2
        it.append((str(j), f['img'], cx, top, 2))
        if j in (6, 7):
            g = al[ys.max() - int(h * 0.08):ys.max() + 1]; gx = np.where(g.any(0))[0]
            meta.setdefault('gy', []).append(round((ys.max() - top) / HD / 2, 1)); meta.setdefault('fx', []).append(round(((gx.min() + gx.max()) / 2 - cx) / HD / 2, 1))
    else: it.append((str(j), f['img'], f['ax'], f['ay'], 2))
meta = {k: round(sum(v) / len(v), 1) for k, v in meta.items()}; print('fire', meta)
hd = despill(trim(down(raw_pose, sup[P]['img'].shape[0] * 2 / raw_pose.shape[0])), BG)
it.append(('hd', hd, sup[P]['ax'] * 2, hd.shape[0], 4))
it += [prop(f'boom{j}', f'boom{j}', w, anchor='b') for j, w in enumerate((150, 190, 220))]
src, pos, n = atlas_hd(it); print('super atlas', n // 1024, 'KB')
supj = {'src': src, 'spr': {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5])), v[6]] for k, v in pos.items()}, 'meta': meta}
json.dump({'main': shrink(mainj), 'super': shrink(supj)}, open('dragon.json', 'w'))
