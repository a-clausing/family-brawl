# Copy Slime v2 (sl2.json from pack.py) into fighters/slime/; then run tools/build.py from the repo root.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
from artfiles import save_fighter   # writes fighters/<key>/ (see tools/artfiles.py)
D = json.load(open('sl2.json'))
save_fighter('slime', sheet=D['main'], super_=D['super'])
print('ok')
