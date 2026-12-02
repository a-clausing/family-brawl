# Copy AC high-detail (ac.json from pack.py) into fighters/ac/; then run tools/build.py from the repo root.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
from artfiles import save_fighter   # writes fighters/<key>/ (see tools/artfiles.py)
D = json.load(open('ac.json'))
save_fighter('ac', sheet=D['main'], super_=D['super'])
print('ok')
