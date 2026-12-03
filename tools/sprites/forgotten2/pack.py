# Pack the Forgotten One's high-detail frames (frames.pkl from build.py) -> forgotten.json; then update_data.py. Run with the same HD as build.py.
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




def front(item):   # orbs with a trail: anchor on the ball at the front
    n, im, _, _, dv = item; h, w = im.shape[:2]; return (n, im, w - h / 2, h / 2, dv)


it = [(f'{k}{j}', f['img'], f['ax'], f['ay'], 2) for k, lst in main.items() for j, f in enumerate(lst)]
it += [front(prop(f'orb{j}', f'orb{j}', w)) for j, w in enumerate((44, 62, 80))]       # Void Orb in flight (flame trail behind)
it += [prop(f'oburst{j}', f'oburst{j}', w, anchor='b') for j, w in enumerate((96, 130))]   # small hit burst, big burst
src, pos, n = atlas_hd(it); print('main atlas', n // 1024, 'KB', len(pos), 'frames')
spr = {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5]))] for k, v in pos.items()}
for a_, b_ in {'lpunch1': 'throw0', 'hpunch3': 'throw1', 'hpunch4': 'throw2', 'hpunch5': 'throw2'}.items(): spr[a_] = spr[b_]
# where the orb leaves: the white-hot core of the orb held at his tentacle tip in special frame 3, above his feet
f3 = main['special'][3]; im3 = f3['img'].astype(int)
core = (im3[..., 3] > 200) & (im3[..., 0] > 230) & (im3[..., 1] > 200) & (im3[..., 2] > 230)
ys, xs = np.where(core); keep = xs > np.percentile(xs, 70); hx, hy = xs[keep].mean(), ys[keep].mean()
hand = [round((hx - f3['ax']) / HD / 2, 1), round((f3['ay'] - hy) / HD / 2, 1)]; print('hand', hand)
mainj = {'src': src, 'spr': spr, 'hand': hand}

# Super sheet: frames 0-7 (0 stance, 1-2 tentacles spread, 3 energy rises around him = the close-up, 4-5 the eye blazes in a
# burst of light, 6 the energy fades, 7 stance); 'hole0-2' the black hole (small swirl, growing, full with rings and debris),
# 'burst0-2' its explosion (flash, blast, smoke).
P = C.POSE
it = [(str(j), f['img'], f['ax'], f['ay'], 2) for j, f in enumerate(sup)]
hd = despill(trim(down(raw_pose, sup[P]['img'].shape[0] * 2 / raw_pose.shape[0])), BG)
it.append(('hd', hd, sup[P]['ax'] * 2, hd.shape[0], 4))
it += [prop(f'hole{j}', f'hole{j}', w) for j, w in enumerate((70, 100, 130))]
it += [prop(f'burst{j}', f'boom{j}', w, anchor='b') for j, w in enumerate((200, 230, 240))]
src, pos, n = atlas_hd(it); print('super atlas', n // 1024, 'KB')
supj = {'src': src, 'spr': {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5])), v[6]] for k, v in pos.items()}, 'meta': {}}
json.dump({'main': shrink(mainj), 'super': shrink(supj)}, open('forgotten.json', 'w'))
