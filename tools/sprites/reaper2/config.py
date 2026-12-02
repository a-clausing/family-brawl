# The Reaper in high detail (Dec 2026): Alex's 14 pictures made with art/specs/sprite-sheet-prompt-hd.md (green screens),
# in art/originals/reaper-hd/. Same look (purple hooded cloak, skull belt), new art for every move; the super's effects
# picture is two orbs, the orbs merging, one big orb, then three explosion stages (no Forgotten One any more).
D = '../../../art/originals/reaper-hd/'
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
    ('13-super', [('super', 8)]),                   # 2 rows of 4
]
FX = {'12-special-fx': [('orb', 3), ('oburst', 2)], '14-super-fx': [('merge', 3), ('mboom', 3)]}
ROWCUTS = {}
EXPECT = {'02-walk': [4, 4], '09-down': [2, 2], '10-getup-win': [4, 3], '13-super': [4, 4]}
POSE = 3          # super frame 3: both orbs raised, roaring (the close-up)
IDLE_H = 106      # game atlas idle height at the usual 2x detail (AC's, unchanged)
# Cuts for touching frames, checked by eye (the emptiest-column rule cut through a fist, a foot and the special's orb).
MANUAL = {'03-jump': {'0': [1232, 1541]}, '04-duck-low': {'0': [1370, 1825]}, '05-block-punch': {'0': [1835]},
          '07-kick-jkick': {'0': [921, 1860]}, '08-throw-hit': {'0': [362]}, '11-special': {'0': [1305, 1795]},
          '13-super': {'1': [486, 952]}}
# How much bigger each picture must be drawn to match the idle picture: from matching his skull (headscale.py) where it's
# clear; knocked down from the lying frame vs the get-up picture's lying frame; the victory poses (drawn bigger than the
# get-ups in the same picture) from their height vs the same orb pose in the super picture (KFRAME overrides per frame).
KPIC = {'02-walk': 1.35, '03-jump': 1.16, '04-duck-low': 1.06, '05-block-punch': 1.0, '06-roll': 1.06,
        '07-kick-jkick': 1.26, '08-throw-hit': 1.18, '09-down': 0.83, '10-getup-win': 1.36,
        '11-special': 1.36, '13-super': 1.41}
KFRAME = {'win': 1.17}
