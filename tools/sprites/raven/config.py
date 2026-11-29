# Raven Boy & Shadow Pup (Alex, Nov 28 2026): standard layout on a green screen, art/originals/raven-pup-sheet.png.
# Spec: art/specs/raven-pup-spec.txt. They're a duo drawn together in every standard frame.
SHEET = '../../../art/originals/raven-pup-sheet.png'
GAP = 3
ROWGAP = 3
ROWCUTS = (577, 805)   # the victory pose's raised fists and the super's energy reach into the rows above
SPLITS = {0: [248], 1: [237, 343], 2: [229, 316], 6: [321, 733]}
JOIN = {}
IDLE_H = 104         # Raven Boy's height (atlas px, head to feet): between Becky (100) and AC (106)
MATCH = ()
MAXK = 1.0
POSE = 3             # super frame 3: the power pose (the close-up)
import sys; sys.path.insert(0, '..')
LAYOUT = [
    [('idle', 6), ('walk', 8)],
    [('jump', 6), ('duck', 3), ('block', 2)],
    [('roll', 6), ('punch', 4), ('low', 3)],
    [('kick', 4), ('jkick', 2), ('throw', 4), ('hit', 3)],
    [('down', 4), ('getup', 4), ('win', 4)],
    [('special', 7), ('sobj', 3), ('simp', 2)],   # Shadow Rush: 7 frames, 3 pup-running props, 2 bite bursts
    [('super', 9), ('pobj', 3), ('pimp', 3)],     # From Above: 9 frames, 3 pup-torpedo props, 3 explosions
]
DROP_GREEN = True   # no green on either of them
DESPECK = ('down', 'getup', 'hit', 'throw')
