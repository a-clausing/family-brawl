# The Forgotten One in high detail (Dec 2026): Alex's 14 pictures made with art/specs/sprite-sheet-prompt-hd.md (green
# screens), in art/originals/forgotten-hd/. Same look (purple tentacled creature with a blazing eye). The special picture
# now throws a void orb (12-special-fx: three orbs with flame trails, a small and a big burst); the super's effects picture
# is the black hole growing (3) and its explosion (3).
D = '../../../art/originals/forgotten-hd/'
IMAGES = [
    ('01-idle', [('idle', 6)]),
    ('02-walk', [('walk', 8)]),                     # 2 rows of 4
    ('03-jump', [('jump', 6)]),
    ('04-duck-low', [('duck', 3), ('low', 3)]),
    ('05-block-punch', [('block', 2), ('punch', 4)]),
    ('06-roll', [('roll', 6)]),
    ('07-kick-jkick', [('kick', 4), ('jkick', 3)]),
    ('08-throw-hit', [('throw', 3), ('hit', 3)]),
    ('09-down', [('down', 4)]),                     # 2 rows of 2
    ('10-getup-win', [('getup', 4), ('win', 3)]),
    ('11-special', [('special', 6)]),
    ('13-super', [('super', 8)]),                   # 2 rows of 4
]
FX = {'12-special-fx': [('orb', 3), ('oburst', 2)], '14-super-fx': [('hole', 3), ('boom', 3)]}
ROWCUTS = {}
EXPECT = {'02-walk': [4, 4], '09-down': [2, 2], '10-getup-win': [4, 3], '13-super': [4, 4]}
POSE = 3          # super frame 3: tentacles spread, energy rising around him (the close-up)
IDLE_H = 123      # game atlas idle height at the usual 2x detail (unchanged from his previous art)
MANUAL = {}
# How much bigger each picture must be drawn to match the idle picture: from matching his eye (headscale.py) and the body
# area of each picture's calm stance frame vs idle (both agree within ~5%); knocked down from its lying frame vs the get-up
# picture's lying frame; the victory poses are drawn at idle size in the get-up picture (KFRAME overrides per frame).
KPIC = {'02-walk': 1.0, '03-jump': 1.06, '04-duck-low': 1.18, '05-block-punch': 1.16, '06-roll': 0.98,
        '07-kick-jkick': 1.34, '08-throw-hit': 1.22, '09-down': 0.75, '10-getup-win': 1.17,
        '11-special': 1.25, '13-super': 1.18}
KFRAME = {'win': 1.0}
FXGAP = {'14-super-fx': 8}   # the hole's rings come within ~12 px of the explosions below
