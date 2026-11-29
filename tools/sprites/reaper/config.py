# Reaper (Alex, Nov 28 2026): standard layout on a green screen, art/originals/reaper-sheet.png.
SHEET = '../../../art/originals/reaper-sheet.png'
GAP = 3
SPLITS = {3: [683], 6: [628]}   # touching frames: the flying kick, and the super's two orb throws
JOIN = {}
IDLE_H = 106         # Alex: same height as AC (atlas px, head to feet)
MATCH = ()
MAXK = 1.0
POSE = 3             # super frame 3: arms raised in swirling energy (the close-up)
import sys; sys.path.insert(0, '..')
LAYOUT = [
    [('idle', 6), ('walk', 9)],
    [('jump', 7), ('duck', 3), ('block', 2)],
    [('roll', 5), ('punch', 4), ('low', 3)],
    [('kick', 4), ('jkick', 3), ('throw', 3), ('hit', 3)],
    [('down', 5), ('getup', 3), ('win', 3)],
    [('special', 6), ('sobj', 3), ('simp', 2)],   # Dark Orb: 6 frames, 3 orb props, 2 bursts
    [('super', 7), ('pobj', 3), ('pimp', 2)],     # Monster Merge: 7 frames, 3 orbs (the last = two merging), 2 explosions
]
DROP_GREEN = True   # no green on him
DESPECK = ('down', 'getup', 'hit', 'throw')
