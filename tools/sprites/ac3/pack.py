# Pack AC's high-detail frames (frames.pkl from build.py) -> ac.json; then update_data.py. Run with the same HD as build.py.
# Effects come from Alex's 14-effects.png: top row three slash crescents (small to big), bottom row three bursts.
import numpy as np, pickle, json, sys
from PIL import Image
sys.path.insert(0, '..')
from dogsheet import down, trim
from stdsheet import despill, bg_color
from hd import HD, atlas_hd, shrink
import config as C
main, sup, _, raw_pose, SUPK, _ = pickle.load(open('frames.pkl', 'rb'))
BG = bg_color(np.asarray(Image.open(C.D + '01-idle.png').convert('RGB')).astype(int))
from scipy import ndimage as nd
from dogsheet import load
from stdsheet import foreground_auto, find_frames, cut
_img, _A = load(C.D + '14-effects.png'); _A = _A.astype(int)
_FG = nd.binary_opening(foreground_auto(_A), iterations=1)
_b, _r = find_frames(_A, 30, {}, rowgap=20)
FX = {}
for row, pre in ((0, 'cres'), (1, 'burst')):
    for j, (x0, x1) in enumerate(_r[row]): FX[f'{pre}{j}'] = trim(cut(_A, _img, _FG, _b[row], x0, x1))
FXBG = bg_color(_A)


def prop(name, key, width, dv=2):
    r = FX[key]; im = despill(trim(down(r, width * HD / r.shape[1])), FXBG); h, w = im.shape[:2]
    return (name, im, w / 2, h / 2, dv)


it = [(f'{k}{j}', f['img'], f['ax'], f['ay'], 2) for k, lst in main.items() for j, f in enumerate(lst)]
it += [prop('slash0', 'cres1', 60), prop('slash1', 'cres2', 76)]
it += [prop('sburst0', 'burst0', 40), prop('sburst1', 'burst1', 60)]
src, pos, n = atlas_hd(it); print('main atlas', n // 1024, 'KB', len(pos), 'frames')
spr = {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5]))] for k, v in pos.items()}
for a, b in {'lpunch1': 'throw0', 'hpunch3': 'throw1', 'hpunch4': 'throw2', 'hpunch5': 'idle0',
             'special6': 'special5'}.items(): spr[a] = spr[b]   # shared throw code; the new special has 6 frames (the game asks for 7)
mainj = {'src': src, 'spr': spr}

P = C.POSE
it = [(str(j), f['img'], f['ax'], f['ay'], 2) for j, f in enumerate(sup)]
hd = despill(trim(down(raw_pose, sup[P]['img'].shape[0] * 2 / raw_pose.shape[0])), BG)
it.append(('hd', hd, sup[P]['ax'] * 2, hd.shape[0], 4))
it += [prop('arc0', 'cres1', 80), prop('arc1', 'cres2', 80), prop('arc2', 'cres0', 50)]
it.append(prop('blade', 'cres2', 150))
it += [prop(f'boom{j}', f'burst{j}', w) for j, w in enumerate((50, 76, 110))]
src, pos, n = atlas_hd(it); print('super atlas', n // 1024, 'KB')
supj = {'src': src, 'spr': {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5])), v[6]] for k, v in pos.items()}, 'meta': {}}
for a, b in {'blast': 'boom2', 'bar_fly': 'blade'}.items(): supj['spr'][a] = supj['spr'][b]
json.dump({'main': shrink(mainj), 'super': shrink(supj)}, open('ac.json', 'w'))
