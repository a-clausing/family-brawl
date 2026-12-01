# Pack Reaper (frames.pkl from build.py) -> reaper.json; then run update_data.py.
# Card: python3 tools/make_card.py reaper art/originals/reaper-card.png
import numpy as np, pickle, json, sys, io, base64
from PIL import Image
sys.path.insert(0, '..')
from dogsheet import down, trim
from stdsheet import despill, bg_color
import config as C
BG = bg_color(np.asarray(Image.open(C.SHEET).convert('RGB')).astype(int))
main, sup, fx, raw_pose, SCALE, raw = pickle.load(open('frames.pkl', 'rb'))
src_pack = open('../goblin/pack.py').read()
exec(src_pack[src_pack.index('def atlas'):src_pack.index('def fxitem')])   # reuse the goblin v1 atlas packer
from hd import HD, atlas_hd, shrink
if HD > 1: atlas = atlas_hd


def prop(name, key, k=1.0, how='center', dv=2, front=False):   # props at the frames' own scale (times k)
    im = despill(trim(down(raw[key], SCALE * k)), BG)
    h, w = im.shape[:2]
    ax, ay = {'center': (w / 2, h / 2), 'floor': (w / 2, h)}[how]
    if front: ax = w - h / 2   # orbs with a trail: anchor on the ball at the front
    return (name, im, ax, ay, dv)


# Main sheet: the standard frames, the Dark Orb (small, then streaking with its trail) and its two impact bursts.
it = [(f'{k}{j}', f['img'], f['ax'], f['ay'], 2) for k, lst in main.items() for j, f in enumerate(lst)]
it += [prop(f'orb{j}', f'sobj{j}', 1.0, front=j > 0) for j in range(3)]
it += [prop(f'oburst{j}', f'simp{j}', 1.0, 'floor') for j in range(2)]
src, pos, n = atlas(it); print('main atlas', n // 1024, 'KB', len(pos), 'frames')
spr = {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5]))] + ([v[6]] if v[6] != 2 else []) for k, v in pos.items()}
for a, b in {'lpunch1': 'throw0', 'hpunch3': 'throw1', 'hpunch4': 'throw2', 'hpunch5': 'throw2', 'roll5': 'roll4'}.items(): spr[a] = spr[b]   # shared throw code; his roll has 5 frames (the game asks for 6)
mainj = {'src': src, 'spr': spr}

# Super sheet: frames 0-6 (0 orb in hand, 1-3 arms up in swirling energy (3 = close-up), 4 throwing an orb, 5 follow-through,
# 6 stance), the two orbs ('morb0', 'morb1'), the two merging ('merge') and the big explosions ('mboom0', 'mboom1').
P = C.POSE
it = [(str(j), f['img'], f['ax'], f['ay'], 2) for j, f in enumerate(sup)]
hd = despill(trim(down(raw_pose, sup[P]['img'].shape[0] * 2 / raw_pose.shape[0])), BG)
it.append(('hd', hd, sup[P]['ax'] * 2, hd.shape[0], 4))
it += [prop('morb0', 'pobj0', 1.0), prop('morb1', 'pobj1', 1.0), prop('merge', 'pobj2', 1.0)]
it += [prop(f'mboom{j}', f'pimp{j}', 1.0, 'floor') for j in range(2)]
src, pos, n = atlas(it); print('super atlas', n // 1024, 'KB')
supj = {'src': src, 'spr': {k: [v[0], v[1], v[2], v[3], int(round(v[4])), int(round(v[5])), v[6]] for k, v in pos.items()}, 'meta': {}}
json.dump({'main': shrink(mainj), 'super': shrink(supj)}, open('reaper.json', 'w'))
print({k: spr[k] for k in ('idle0', 'orb0', 'orb2', 'oburst1', 'special4')}, {k: supj['spr'][k] for k in ('3', 'hd', 'merge', 'mboom1')})
