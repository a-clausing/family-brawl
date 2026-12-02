# Copy the Demon Lord (demon.json from pack.py) into fighters/demon/; then run tools/build.py from the repo root.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
from artfiles import save_fighter   # writes fighters/<key>/ (see tools/artfiles.py)
D = json.load(open('demon.json'))
save_fighter('demon', sheet=D['main'], super_=D['super'])
print('ok')
