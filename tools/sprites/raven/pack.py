# Pack Raven Boy & Shadow Pup (frames.pkl from build.py) -> raven.json; then run update_data.py.
# Card: python3 tools/make_card.py raven art/originals/raven-pup-card.png
import numpy as np, pickle, json, sys, io, base64
from PIL import Image
sys.path.insert(0, '..')
from dogsheet import down, trim
from stdsheet import despill, bg_color
from sep import keep_left
import config as C
BG = bg_color(np.asarray(Image.open(C.SHEET).convert('RGB')).astype(int))
main, sup, fx, raw_pose, SCALE, raw = pickle.load(open('frames.pkl', 'rb'))
src_pack = open('../goblin/pack.py').read()
exec(src_pack[src_pack.index('def atlas'):src_pack.index('def fxitem')])   # reuse the goblin v1 atlas packer


def prop(name, key, k=1.0, how='center', dv=2):   # props at the frames' own scale (times k)
    r = raw[key]; im = despill(trim(down(r, SCALE * k)), BG)
    h, w = im.shape[:2]
    ax, ay = {'center': (w / 2, h / 2), 'floor': (w / 2, h)}[how]
    return (name, im, ax, ay, dv)


# Main sheet. Special frames 3-5 show the pup leaving / running alone; in the game the pup runs as its own sprite, so those
# frames are left out and Raven points alone ('rpoint', special frame 4 with the pup cut away).
it = [(f'{k}{j}', f['img'], f['ax'], f['ay'], 2) for k, lst in main.items() for j, f in enumerate(lst) if not (k == 'special' and j in (3, 4, 5))]
sp4 = main['special'][4]; it.append(('rpoint', keep_left(sp4['img'], 0.52), sp4['ax'], sp4['ay'], 2))
it += [prop(f'pup{j}', f'sobj{j}', 1.0, 'floor') for j in range(3)]   # Shadow Rush: the pup sprinting with purple/blue trails
it += [prop(f'bite{j}', f'simp{j}', 0.9, 'center') for j in range(2)]   # bite bursts
src, pos, n = atlas(it); print('main atlas', n // 1024, 'KB', len(pos), 'frames')
spr = {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5]))] + ([v[6]] if v[6] != 2 else []) for k, v in pos.items()}
for a, b in {'lpunch1': 'throw0', 'hpunch3': 'throw1', 'hpunch4': 'throw2', 'hpunch5': 'throw3'}.items(): spr[a] = spr[b]   # shared throw code
mainj = {'src': src, 'spr': spr}

# Super sheet: frames 0-8 (0-1 crouch, 2 charging, 3 power pose = close-up, 4-5 launch, 6-7 flying together, 8 landed),
# 'rfly' = Raven alone from the launch (fist up; the game turns him toward his target), the pup torpedo and the explosions.
P = C.POSE
it = [(str(j), f['img'], f['ax'], f['ay'], 2) for j, f in enumerate(sup)]
hd = despill(trim(down(raw_pose, sup[P]['img'].shape[0] * 2 / raw_pose.shape[0])), BG)
it.append(('hd', hd, sup[P]['ax'] * 2, hd.shape[0], 4))
s4 = sup[4]; rf = trim(keep_left(s4['img'], 0.6, 0.12, top=0.36)); it.append(('rfly', rf, rf.shape[1] / 2, rf.shape[0] * 0.45, 2))
it += [prop(f'tpup{j}', f'pobj{j}', 1.0, 'center') for j in range(3)]   # the pup flying like a torpedo in purple energy
it += [prop(f'boom{j}', f'pimp{j}', 1.15, 'center') for j in range(3)]  # energy explosions
src, pos, n = atlas(it); print('super atlas', n // 1024, 'KB')
supj = {'src': src, 'spr': {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5])), v[6]] for k, v in pos.items()}, 'meta': {}}
json.dump({'main': mainj, 'super': supj}, open('raven.json', 'w'))
print({k: spr[k] for k in ('idle0', 'rpoint', 'pup0', 'bite1')}, {k: supj['spr'][k] for k in ('3', 'hd', 'rfly', 'tpup0', 'boom2')})
