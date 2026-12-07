"""Build dist/: the shared-artifact copy of Onsite, locked to its phone layout on every screen.

index.html stays responsive. This copy evaluates every width media query as if the screen
were PHONE px wide, then centres that phone-width column on laptops.
Run: python3 -I build-artifact.py
"""
import re, shutil, pathlib

PHONE = 430
ROOT = pathlib.Path(__file__).resolve().parent
DIST = ROOT / 'dist'
TRUE_Q, FALSE_Q = '(min-width:0px)', '(max-width:0px)'

def width_query(m):
    kind, px = m.group(1), int(m.group(2))
    ok = px <= PHONE if kind == 'min' else px >= PHONE
    return TRUE_Q if ok else FALSE_Q

def lock_media(css):
    # Only rewrite inside @media preludes, so the frame rule added below stays real.
    return re.sub(r'@media[^{]*', lambda m: re.sub(r'\(\s*(min|max)-width\s*:\s*(\d+)px\s*\)', width_query, m.group(0)), css)

FRAME = f"""
/* laptop: show the phone layout in a centred {PHONE}px column */
@media (min-width:{PHONE + 120}px){{
  html{{background:#0b0b0b}}
  body{{max-width:{PHONE}px;margin:0 auto;min-height:100vh;box-shadow:0 0 0 1px rgba(255,255,255,.09),0 30px 120px rgba(0,0,0,.6)}}
  .bottombar,#demobar,.buybar,.doorfs,body::before{{left:calc(50% - {PHONE // 2}px);right:calc(50% - {PHONE // 2}px)}}
  #modal .dlg{{max-width:{PHONE}px}}
  #toast{{max-width:{PHONE - 32}px}}
}}
"""

def build():
    s = (ROOT / 'index.html').read_text(encoding='utf-8')
    head_end = s.index('</head>')
    s = lock_media(s[:head_end]) + s[head_end:]
    s = s.replace('(100vw - 44px)', f'(min(100vw, {PHONE}px) - 44px)')  # grid tag offset assumed the screen was the phone
    for old, new in [('innerWidth < 1000', 'true'), ('innerWidth >= 1000', 'false'), ('var on = innerWidth < 760 &&', 'var on = true &&')]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    marker = '/* ---- app feel ---- */'
    assert s.count(marker) == 1
    s = s.replace(marker, FRAME + marker)
    # self-check: no width query left that depends on the real screen, apart from the frame
    left = [q for q in re.findall(r'@media[^{]*', s) if re.search(r'-width\s*:\s*(?!0px)\d+px', q)]
    assert left == [f'@media (min-width:{PHONE + 120}px)'], left

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    (DIST / 'index.html').write_text(s, encoding='utf-8')
    for name in ['manifest.webmanifest', 'sw.js', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png', 'apple-touch-icon.png']:
        shutil.copy(ROOT / name, DIST / name)
    shutil.copytree(ROOT / 'img', DIST / 'img')
    print('built', DIST)

if __name__ == '__main__':
    build()
