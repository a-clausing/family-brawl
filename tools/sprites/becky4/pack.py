# Pack Becky's high-detail frames (frames.pkl from build.py) -> becky.json; then update_data.py. Run with the same HD as build.py.
# Effects: 12-special-fx.png (three lightning bolts, two impacts) and 14-super-fx.png (the dragon three times, fire growing;
# three explosions).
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
    bands, rows = find_frames(A, 30, {}, rowgap=20)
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


# lightning bolt: drawn with its far (right) end at the projectile's front, so anchor on the right edge
it = [(f'{k}{j}', f['img'], f['ax'], f['ay'], 2) for k, lst in main.items() if not k.startswith('x') for j, f in enumerate(lst)]
it += [prop(f'bolt{j}', f'bolt{j}', 84, anchor='r') for j in range(3)]
it += [prop(f'zap{j}', f'zap{j}', w) for j, w in enumerate((56, 72))]
src, pos, n = atlas_hd(it); print('main atlas', n // 1024, 'KB', len(pos), 'frames')
spr = {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5]))] for k, v in pos.items()}
for a, b in {'lpunch1': 'throw0', 'hpunch3': 'throw1', 'hpunch4': 'throw2', 'hpunch5': 'idle0'}.items(): spr[a] = spr[b]
# where the lightning leaves her hand: the front tip of special frame 3 (arm out, hand glowing), above her feet
f3 = main['special'][3]; al = f3['img'][..., 3] > 40; ys, xs = np.where(al[:int(al.shape[0] * 0.6)])
hx = xs.max(); hy = int(np.median(ys[xs > hx - 6]))
hand = [round((hx - f3['ax']) / HD / 2, 1), round((f3['ay'] - hy) / HD / 2, 1)]; print('hand', hand)
mainj = {'src': src, 'spr': spr, 'hand': hand}

P = C.POSE
it = [(str(j), f['img'], f['ax'], f['ay'], 2) for j, f in enumerate(sup)]
hd = despill(trim(down(raw_pose, sup[P]['img'].shape[0] * 2 / raw_pose.shape[0])), BG)
it.append(('hd', hd, sup[P]['ax'] * 2, hd.shape[0], 4))
DK = 230 * HD / FX['dragon0'].shape[1]          # one size for all three dragons (the fire grows, the dragon doesn't)
dr = [prop(f'dragon{j}', f'dragon{j}', k=DK, anchor='l') for j in range(3)]
# anchor every dragon on dragon0's head (jaw tip): the tail and wing tips are the top-left corner in all three
HX, HY = dr[0][1].shape[1] * 0.97, dr[0][1].shape[0] * 0.80
it += [(n, im, HX, HY, dv) for n, im, _, _, dv in dr]
it += [prop(f'boom{j}', f'boom{j}', w, anchor='b') for j, w in enumerate((70, 90, 110))]
src, pos, n = atlas_hd(it); print('super atlas', n // 1024, 'KB')
supj = {'src': src, 'spr': {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5])), v[6]] for k, v in pos.items()},
        'meta': {'rel': [10, 34], 'shelf': 0}}
json.dump({'main': shrink(mainj), 'super': shrink(supj)}, open('becky.json', 'w'))
