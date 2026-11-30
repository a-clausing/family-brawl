# Pack AC's high-detail frames (frames.pkl from build.py) -> ac.json; then update_data.py. Run with the same HD as build.py.
# His special's slash crescents/bursts and the super's arcs, blade and bursts weren't in Alex's new pictures yet,
# so they still come from his v2 sheet (tools/sprites/ac2/frames.pkl, raw props at sheet size).
import numpy as np, pickle, json, sys
from PIL import Image
sys.path.insert(0, '..')
from dogsheet import down, trim
from stdsheet import despill, bg_color
from hd import HD, atlas_hd, shrink
import config as C
main, sup, _, raw_pose, SUPK, _ = pickle.load(open('frames.pkl', 'rb'))
OLD = pickle.load(open('../ac2/frames.pkl', 'rb'))[5]
OLDBG = bg_color(np.asarray(Image.open('../../../art/derived/ac-sheet-v2-cut.png').convert('RGB')).astype(int))
BG = bg_color(np.asarray(Image.open(C.D + '01-idle.png').convert('RGB')).astype(int))


def prop(name, key, width, dv=2):
    r = OLD[key]; im = despill(trim(down(r, width * HD / r.shape[1])), OLDBG); h, w = im.shape[:2]
    return (name, im, w / 2, h / 2, dv)


it = [(f'{k}{j}', f['img'], f['ax'], f['ay'], 2) for k, lst in main.items() for j, f in enumerate(lst)]
it += [prop(f'slash{j}', f'sobj{j}', w) for j, w in enumerate((60, 76))]
it += [prop(f'sburst{j}', f'simp{j}', w) for j, w in enumerate((40, 60))]
src, pos, n = atlas_hd(it); print('main atlas', n // 1024, 'KB', len(pos), 'frames')
spr = {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5]))] for k, v in pos.items()}
for a, b in {'lpunch1': 'throw0', 'hpunch3': 'throw1', 'hpunch4': 'throw2', 'hpunch5': 'idle0',
             'special6': 'special5'}.items(): spr[a] = spr[b]   # shared throw code; the new special has 6 frames (the game asks for 7)
mainj = {'src': src, 'spr': spr}

P = C.POSE
it = [(str(j), f['img'], f['ax'], f['ay'], 2) for j, f in enumerate(sup)]
hd = despill(trim(down(raw_pose, sup[P]['img'].shape[0] * 2 / raw_pose.shape[0])), BG)
it.append(('hd', hd, sup[P]['ax'] * 2, hd.shape[0], 4))
it += [prop(f'arc{j}', f'pobj{j}', w) for j, w in enumerate((80, 80, 50))]
it.append(prop('blade', 'pobj0', 150))
it += [prop(f'boom{j}', f'pobj{j + 3}', w) for j, w in enumerate((50, 76, 110))]
src, pos, n = atlas_hd(it); print('super atlas', n // 1024, 'KB')
supj = {'src': src, 'spr': {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5])), v[6]] for k, v in pos.items()}, 'meta': {}}
for a, b in {'blast': 'boom2', 'bar_fly': 'blade'}.items(): supj['spr'][a] = supj['spr'][b]
json.dump({'main': shrink(mainj), 'super': shrink(supj)}, open('ac.json', 'w'))
