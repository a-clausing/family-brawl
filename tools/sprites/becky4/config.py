# Becky in high detail (Nov 30 2026): Alex's 14 pictures made with art/specs/sprite-sheet-prompt-hd.md (magenta screens),
# in art/originals/becky-hd/. New look (green top, Celtic satchel/spellbook), new special (lightning spell) and super (Dragon Spirit).
# Each picture: file, its frames in reading order with names. 'x' names are cut but not used.
D = '../../../art/originals/becky-hd/'
IMAGES = [
    ('01-idle', [('idle', 6)]),
    ('02-walk', [('walk', 8)]),                     # 2 rows of 4
    ('03-jump', [('jump', 7)]),
    ('04-duck-low', [('duck', 3), ('low', 3)]),
    ('05-block-punch', [('block', 2), ('punch', 4)]),
    ('06-roll', [('roll', 6)]),
    ('07-kick-jkick', [('xkick', 1), ('kick', 4), ('jkick', 3)]),   # her kick has an extra stance frame first
    ('08-throw-hit', [('throw', 3), ('hit', 3)]),
    ('09-down', [('down', 4)]),                     # 2 rows of 2
    ('10-getup-win', [('getup', 4), ('win', 3)]),
    ('11-special', [('special', 6)]),
    ('13-super', [('super', 8)]),                   # 2 rows of 4
]
FX = {'12-special-fx': [('bolt', 3), ('zap', 2)], '14-super-fx': [('dragon', 3), ('boom', 3)]}
ROWCUTS = {}
EXPECT = {'02-walk': [4, 4], '09-down': [2, 2], '10-getup-win': [4, 3], '13-super': [4, 4]}
POSE = 4          # super frame 4: the green dragon spirit rising behind her as she reads (the close-up)
IDLE_H = 102      # game atlas idle height at the usual 2x detail (her v3 was 100; FIGHTER_H keeps her 51 px in the game)
# How much bigger each picture must be drawn to match the idle picture: from matching her face (headscale.py) and her
# satchel (same size in every drawing), averaged; roll from its crouch vs the jump's, knocked down from the lying frame
# vs the get-up picture's.
KPIC = {'02-walk': 1.65, '03-jump': 1.28, '04-duck-low': 1.0, '05-block-punch': 1.08, '06-roll': 1.2,
        '07-kick-jkick': 1.42, '08-throw-hit': 1.30, '09-down': 1.07, '10-getup-win': 1.62,
        '11-special': 1.57, '13-super': 1.65}
