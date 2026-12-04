# High-detail test (Nov 29 2026): run a pipeline with HD=2 in the environment to cut a fighter at twice the detail.
# The atlas keeps full colour (no 255-colour palette), saved as WebP, and its frame rects are stored divided by HD
# with "hd": HD on the sheet, so the game's existing "/2" drawing code still works: the game multiplies the source
# rect back by HD when it draws (see the drawImage patch in src/game.html) and smooths the result.
import os, io, base64
from PIL import Image
HD = float(os.environ.get('HD', '1')); HD = int(HD) if HD.is_integer() else HD   # a fraction is fine too (the Dragon uses 1.75)


def atlas_hd(items, W=2048):
    x = y = sh = 0; pos = {}
    for name, im, ax, ay, dv in sorted(items, key=lambda t: -t[1].shape[0]):
        h, w = im.shape[:2]
        if x + w + 2 > W: x = 0; y += sh + 2; sh = 0
        pos[name] = (x, y, w, h, ax, ay, dv); x += w + 2; sh = max(sh, h)
    A = Image.new('RGBA', (W, y + sh), (0, 0, 0, 0))
    for name, im, ax, ay, dv in items: A.paste(Image.fromarray(im, 'RGBA'), pos[name][:2])
    buf = io.BytesIO(); A.save(buf, 'WEBP', quality=int(os.environ.get('Q', '92')), method=6, alpha_quality=100)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode(), pos, len(buf.getvalue())


def shrink(sheet):
    """Divide every frame rect by HD and mark the sheet, so the game sees the usual 2x coordinates."""
    if HD == 1: return sheet
    sheet['spr'] = {k: [round(c / HD, 3) for c in v[:6]] + list(v[6:]) for k, v in sheet['spr'].items()}
    sheet['hd'] = HD; return sheet
