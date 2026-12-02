# Copy Imp v3 (im2.json from pack.py) into fighters/imp/; then run tools/build.py from the repo root.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
from artfiles import save_fighter   # writes fighters/<key>/ (see tools/artfiles.py)
D = json.load(open('im2.json'))
save_fighter('imp', sheet=D['main'], super_=D['super'])
print('ok')
