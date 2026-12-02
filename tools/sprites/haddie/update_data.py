# Copy Haddie's packed sprites, card and face (hd.json, written by pack.py) into fighters/haddie/.
# Run from this folder after pack.py, then run tools/build.py from the repo root.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
from artfiles import save_fighter   # writes fighters/<key>/ (see tools/artfiles.py)
D = json.load(open('hd.json'))
save_fighter('haddie', sheet=D['main'], super_=D['super'], card=D['card'], card_mirror=D['card_alt'], face=D['face'], face_mirror=D['face_alt'])
print('ok')
