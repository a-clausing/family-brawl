# Copy the Ancient Dragon in high detail (dragon.json from pack.py) into fighters/dragon/; then run tools/build.py from the repo root.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
from artfiles import save_fighter   # writes fighters/<key>/ (see tools/artfiles.py)
D = json.load(open('dragon.json'))
save_fighter('dragon', sheet=D['main'], super_=D['super'])
print('ok')
