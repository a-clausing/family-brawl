"""The game's art, one folder per fighter and per arena (Dec 2026).

    fighters/<key>/frames.json     which window variable the sheet goes in, plus every frame's rectangle
    fighters/<key>/sheet.webp      the fighter's sprite sheet (.png for older sheets)
    fighters/<key>/super.webp      the super move sheet (close-up, props)
    fighters/<key>/card.jpg        fighter-select card       (card-mirror.jpg: mirror-match colours)
    fighters/<key>/face.jpg        face for the super banner (face-mirror.jpg)

    arenas/<key>/arena.json        how the arena is drawn (layers, a single picture, or a plain backdrop)
    arenas/<key>/<layer>.webp      the pictures

The live site serves these files next to index.html and the game loads a fighter's art only when that fighter is
picked (loadArt in src/game.html). index.html only carries the small frame lists. tools/build.py calls art_script().

Sprite pipelines hand their output to save_fighter() / save_arena() in the same shape the game used to embed
(dicts with a "src" data URI), so a pipeline's pack.py output goes straight in:

    import sys; sys.path.insert(0, '../..'); from artfiles import save_fighter
    save_fighter('becky', sheet=D['main'], super_=D['super'])
"""
import base64, hashlib, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIGHTERS = os.path.join(ROOT, 'fighters')
ARENAS = os.path.join(ROOT, 'arenas')

EXT = {'image/webp': 'webp', 'image/png': 'png', 'image/jpeg': 'jpg'}
MIME = {v: k for k, v in EXT.items()}
# The fighters' sheet variable names, kept from the single-file days (the game reads window.AC_SHEET etc.)
SHEET_VAR = {'ac': 'AC_SHEET', 'becky': 'BK_SHEET', 'bmoney': 'BM_SHEET', 'winston': 'WN_SHEET', 'haddie': 'HD_SHEET',
             'harper': 'HP_SHEET', 'slime': 'SL_SHEET', 'imp': 'IM_SHEET', 'goblin': 'GB_SHEET', 'skeleton': 'SK_SHEET',
             'orc': 'OR_SHEET', 'troll': 'TR_SHEET', 'ogre': 'OG_SHEET', 'golem': 'GM_SHEET', 'demon': 'DL_SHEET',
             'dragon': 'DR_SHEET', 'forgotten': 'FO_SHEET', 'raven': 'RV_SHEET', 'reaper': 'RP_SHEET'}
LAYERS = ['bg', 'm3', 'm2', 'm1', 'fg']


# ---------------------------------------------------------------- data URIs <-> files
def _write_uri(folder, stem, uri):
    head, b64 = uri.split(',', 1)
    ext = EXT[head[5:].split(';')[0]]
    for old in os.listdir(folder):   # a sheet that changed format (png -> webp) must not leave the old file behind
        if os.path.splitext(old)[0] == stem and old.endswith(tuple('.' + e for e in MIME)):
            os.remove(os.path.join(folder, old))
    with open(os.path.join(folder, f'{stem}.{ext}'), 'wb') as f:
        f.write(base64.b64decode(b64))


def _find(folder, stem):
    for e in ('webp', 'png', 'jpg'):
        p = os.path.join(folder, f'{stem}.{e}')
        if os.path.exists(p):
            return p
    return None


def _uri(path):
    with open(path, 'rb') as f:
        return f'data:{MIME[path.rsplit(".", 1)[1]]};base64,' + base64.b64encode(f.read()).decode()


def _url(path):
    """Address of a file relative to index.html, with a content hash so phones never keep a stale copy."""
    with open(path, 'rb') as f:
        h = hashlib.sha1(f.read()).hexdigest()[:10]
    return os.path.relpath(path, ROOT).replace(os.sep, '/') + '?v=' + h


def _meta(d):
    return {k: v for k, v in d.items() if k != 'src'}


def _rd(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def _wr(p, d):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, separators=(',', ':'))
        f.write('\n')


# ---------------------------------------------------------------- writing (pipelines)
def save_fighter(key, sheet=None, super_=None, card=None, card_mirror=None, face=None, face_mirror=None, var=None):
    """Write (or replace parts of) a fighter's folder. sheet/super_ are dicts with a data-URI "src"; the others data URIs."""
    folder = os.path.join(FIGHTERS, key)
    os.makedirs(folder, exist_ok=True)
    fp = os.path.join(folder, 'frames.json')
    fr = _rd(fp) if os.path.exists(fp) else {}
    fr['var'] = var or fr.get('var') or SHEET_VAR.get(key) or key.upper() + '_SHEET'
    if sheet is not None:
        _write_uri(folder, 'sheet', sheet['src']); fr['sheet'] = _meta(sheet)
    if super_ is not None:
        _write_uri(folder, 'super', super_['src']); fr['super'] = _meta(super_)
    for stem, uri in (('card', card), ('card-mirror', card_mirror), ('face', face), ('face-mirror', face_mirror)):
        if uri is not None:
            _write_uri(folder, stem, uri)
    _wr(fp, {k: fr[k] for k in ('var', 'sheet', 'super') if k in fr})


def save_arena(key, kind, data, var=None):
    """kind 'layers': data = {layer: {src, w, h, base}}; 'picture': data = {src, row}; 'plain': data = a data URI."""
    folder = os.path.join(ARENAS, key)
    os.makedirs(folder, exist_ok=True)
    for old in os.listdir(folder):   # e.g. a placeholder picture replaced by layers
        if old.rsplit('.', 1)[-1] in MIME:
            os.remove(os.path.join(folder, old))
    a = {'kind': kind}
    if var:
        a['var'] = var
    if kind == 'layers':
        for k, v in data.items():
            _write_uri(folder, k, v['src'])
        a['layers'] = {k: _meta(v) for k, v in data.items()}
    elif kind == 'picture':
        _write_uri(folder, 'picture', data['src']); a.update(_meta(data))
    else:
        _write_uri(folder, 'picture', data)
    _wr(os.path.join(folder, 'arena.json'), a)


# ---------------------------------------------------------------- reading (pipelines that patch existing art)
def load_fighter(key):
    """The fighter's art as the game sees it, with data URIs: {'sheet':…, 'super':…, 'card':…, …}."""
    folder = os.path.join(FIGHTERS, key)
    fr = _rd(os.path.join(folder, 'frames.json'))
    out = {'var': fr['var']}
    for part in ('sheet', 'super'):
        p = _find(folder, part)
        if part in fr and p:
            out[part] = {'src': _uri(p), **fr[part]}
    for stem in ('card', 'card-mirror', 'face', 'face-mirror'):
        p = _find(folder, stem)
        if p:
            out[stem] = _uri(p)
    return out


# ---------------------------------------------------------------- the page (tools/build.py)
def fighter_keys():
    return sorted(k for k in os.listdir(FIGHTERS) if os.path.exists(os.path.join(FIGHTERS, k, 'frames.json')))


def arena_keys():
    return sorted(k for k in os.listdir(ARENAS) if os.path.exists(os.path.join(ARENAS, k, 'arena.json')))


def art_files():
    """Every file the live site has to serve next to index.html."""
    out = []
    for base, keys in ((FIGHTERS, fighter_keys()), (ARENAS, arena_keys())):
        for k in keys:
            for n in sorted(os.listdir(os.path.join(base, k))):
                if n.rsplit('.', 1)[-1] in MIME:
                    out.append(os.path.relpath(os.path.join(base, k, n), ROOT))
    return out


def art_script(inline=False):
    """JavaScript that sets up window.AC_SHEET…, SUPERS, CARDS, PORTRAITS, ARENA_PICS and the arena variables.
    inline=True puts every picture in the page as a data URI (tests, the claude.ai copy); otherwise each "src" is
    the file's address and the game fetches it when needed."""
    urls = []
    def ref(p):
        if inline:
            return _uri(p)
        urls.append(_url(p)); return urls[-1]
    js = lambda v: json.dumps(v, separators=(',', ':'))
    L = ['window.SUPERS={};window.CARDS={};window.PORTRAITS={};window.ARENA_PICS={};']
    for k in fighter_keys():
        folder = os.path.join(FIGHTERS, k)
        fr = _rd(os.path.join(folder, 'frames.json'))
        if 'sheet' in fr:
            L.append(f'window.{fr["var"]}={js({"src": ref(_find(folder, "sheet")), **fr["sheet"]})};')
        if 'super' in fr:
            L.append(f'SUPERS[{js(k)}]={js({"src": ref(_find(folder, "super")), **fr["super"]})};')
        for stem, table, key in (('card', 'CARDS', k), ('card-mirror', 'CARDS', k + '_alt'),
                                 ('face', 'PORTRAITS', k), ('face-mirror', 'PORTRAITS', k + '_alt')):
            p = _find(folder, stem)
            if p:
                L.append(f'{table}[{js(key)}]={js(ref(p))};')
    for k in arena_keys():
        folder = os.path.join(ARENAS, k)
        a = _rd(os.path.join(folder, 'arena.json'))
        if a['kind'] == 'layers':
            v = {n: {'src': ref(_find(folder, n)), **m} for n, m in a['layers'].items()}
            L.append(f'window.{a["var"]}={js(v)};')
        elif a['kind'] == 'picture':
            v = {'src': ref(_find(folder, 'picture')), **{x: y for x, y in a.items() if x != 'kind'}}
            L.append(f'ARENA_PICS[{js(k)}]={js(v)};')
        else:
            L.append(f'window.{a["var"]}={js(ref(_find(folder, "picture")))};')
    # every picture's address, so the game can keep them all on the phone (its art cache, sw.js); none when inline
    L.append(f'window.ART_URLS={js(urls)};')
    return '\n'.join(L)
