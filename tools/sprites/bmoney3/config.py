# B-Money in high detail (Nov 30 2026): Alex's 14 pictures made with art/specs/sprite-sheet-prompt-hd.md (green screens),
# in art/originals/bmoney-hd/. New look (purple tee, black pants, no sword on foot), new special (a purple energy ball)
# and the Ferrari super redrawn (B-Money on Ferrari in every super frame).
D = '../../../art/originals/bmoney-hd/'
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
    ('10-getup-win', [('getup', 4), ('win', 3)]),
    ('11-special', [('special', 6)]),
    ('13-super', [('super', 8)]),                   # 2 rows of 4, all on horseback
]
FX = {'12-special-fx': [('orb', 3), ('oboom', 2)], '14-super-fx': [('arc', 3), ('boom', 3)]}
ROWCUTS = {}
EXPECT = {'02-walk': [4, 4], '09-down': [2, 2], '10-getup-win': [4, 3], '13-super': [4, 4]}
POSE = 2          # super frame 2: on Ferrari, sword raised, shouting (the close-up)
IDLE_H = 101      # game atlas idle height at the usual 2x detail (unchanged)
# Hand-picked cuts where the emptiest-column rule picks wrong: special frames 3-5 touch (the orb in frame 3 meets frame 4's
# arm swirl at ~1428; frame 4's ball meets frame 5 at ~1856).
MANUAL = {'11-special': {'0': [1428, 1856]}}
# How much bigger each picture must be drawn to match the idle picture: from matching his face (headscale.py) where it's
# clear; roll from its last (standing) frame vs idle; knocked down from the lying frame vs the get-up picture's; the super
# (horse and rider) so Ferrari stays about the size it was in the game (~130 atlas px tall vs idle 101).
KPIC = {'02-walk': 1.57, '03-jump': 1.20, '04-duck-low': 1.08, '05-block-punch': 1.16, '06-roll': 1.25,
        '07-kick-jkick': 1.52, '08-throw-hit': 1.26, '09-down': 1.0, '10-getup-win': 1.58,
        '11-special': 1.52, '13-super': 2.35}
