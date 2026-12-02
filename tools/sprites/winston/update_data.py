# Copy Winston's packed sprites (wn.json, written by pack.py) into fighters/winston/.
# Run from this folder after pack.py, then run tools/build.py from the repo root.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
from artfiles import save_fighter   # writes fighters/<key>/ (see tools/artfiles.py)
D = json.load(open('wn.json'))
save_fighter('winston', sheet=D['main'], super_=D['super'])
print('ok')
