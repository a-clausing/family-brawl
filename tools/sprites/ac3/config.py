# AC in high detail (Nov 29 2026): Alex's 13 pictures made with art/specs/sprite-sheet-prompt-hd.md (magenta screens),
# in art/originals/ac-hd/. Each picture: file, its rows (frames per row, in reading order), and names for those frames.
# SPLITS cut frames that touch (row index -> x), found by splits.py as the emptiest column between them.
D = '../../../art/originals/ac-hd/'
IMAGES = [
    ('01-idle', [('idle', 6)]),
    ('02-walk', [('walk', 8)]),                     # 2 rows of 4
    ('03-jump', [('jump', 7)]),
    ('04-duck-low', [('duck', 3), ('low', 3)]),
    ('05-block-punch', [('block', 2), ('punch', 4)]),
    ('06-roll', [('roll', 6)]),
    ('07-kick-jkick', [('kick', 4), ('jkick', 3)]),
    ('08-throw-hit', [('throw', 3), ('hit', 3)]),
    ('09-down', [('down', 4)]),                     # 2 rows of 2
    ('11-getup-win-sword', [('getup', 4), ('win', 3)]),   # Alex sent two victories; this one raises the sword (10-getup-win has fists)
    ('12-special', [('special', 6)]),
    ('13-super', [('super', 8)]),                   # 2 rows of 4
]
ROWCUTS = {'11-getup-win-sword': (406,)}   # the raised sword reaches up to the top row
EXPECT = {'02-walk': [4, 4], '09-down': [2, 2], '11-getup-win-sword': [4, 3], '13-super': [4, 4]}
POSE = 2          # super frame 2: sword overhead in blue energy (the close-up)
IDLE_H = 106      # game atlas idle height at the usual 2x detail (unchanged size in the game)
# How much bigger each picture must be drawn to match the idle picture's size. Measured with headscale.py (his face
# matched against idle0's) where the face is clear (walk, jump, kick, throw/hit, victory, special, super); the rest from
# matching poses: block/punch guard = the kick picture's guard stance, duck = the jump's crouch, roll's last frame = idle,
# knocked down = the get-up picture's lying frame.
KPIC = {'02-walk': 1.60, '03-jump': 1.30, '04-duck-low': 1.03, '05-block-punch': 1.25, '06-roll': 1.30,
        '07-kick-jkick': 1.48, '08-throw-hit': 1.23, '09-down': 0.84, '11-getup-win-sword': 1.52,
        '12-special': 1.55, '13-super': 1.85}
