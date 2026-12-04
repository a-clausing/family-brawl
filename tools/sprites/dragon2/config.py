# The Ancient Dragon in high detail (Dec 2026): Alex's 14 pictures made with art/specs/sprite-sheet-prompt-hd.md (green
# screens), in art/originals/dragon-hd/. Same look (dark red-brown dragon with orange wings and belly), now standing upright.
# No kick picture was sent (two get-up/victory pictures came instead): kicks use the throw row's claw swipe. Victory: the
# fire-breathing one (10-getup-win.png); the fists one is kept as 10-getup-win-fists-unused.png.
# Special: a fireball breathed from his mouth (12-special-fx: three fireballs growing, a small and a big burst).
# Super: launches, flies breathing fire straight down, lands (13-super, 2 rows of 6); 14-super-fx: the flame stream (3) and
# its ground explosion (3).
D = '../../../art/originals/dragon-hd/'
IMAGES = [
    ('01-idle', [('idle', 6)]),
    ('02-walk', [('walk', 8)]),                     # 2 rows of 4
    ('03-jump', [('jump', 6)]),
    ('04-duck-low', [('duck', 3), ('low', 3)]),
    ('05-block-punch', [('block', 2), ('punch', 4)]),
    ('06-roll', [('roll', 6)]),
    ('08-throw-hit', [('throw', 3), ('hit', 3)]),
    ('09-down', [('down', 4)]),                     # 2 rows of 2
    ('10-getup-win', [('getup', 4), ('win', 3)]),
    ('11-special', [('special', 6)]),
    ('13-super', [('super', 12)]),                  # 2 rows of 6
]
FX = {'12-special-fx': [('fball', 3), ('fburst', 2)], '14-super-fx': [('flame', 3), ('boom', 3)]}
ROWCUTS = {}
EXPECT = {'02-walk': [4, 4], '09-down': [2, 2], '10-getup-win': [4, 3], '13-super': [6, 6]}
POSE = 1          # super frame 1: rearing up with wings spread, roaring (the close-up)
IDLE_H = 129      # game atlas idle height at the usual 2x detail (unchanged from his previous art)
MANUAL = {'05-block-punch': {'0': [1822]}}
# the full-reach fist touches the next frame's wing: a copy with a green line painted along the seam
SRC = {'05-block-punch': '../../../art/derived/dragon-05-cut.png'}
# How much bigger each picture must be drawn to match the idle picture (judged from head size side by side): the walk picture
# draws him bigger, the super picture smaller; knocked down from its lying frame vs the get-up picture's lying frame.
KPIC = {'02-walk': 0.82, '09-down': 0.65, '13-super': 1.22}
KFRAME = {}
FXGAP = {}
