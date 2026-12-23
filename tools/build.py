"""python3 tools/build.py  ->  rewrites assets/*.svg"""
import pathlib, sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import hero, cards, editor
out = pathlib.Path(__file__).parent.parent / 'assets'
def save(name, svg): (out / f'{name}.svg').write_text(svg); print(f'{name}.svg', len(svg))
for mode in ('day', 'night'):
    save(f'layers-{mode}', hero.build(mode, True)); save(f'layers-phone-{mode}', hero.build(mode, False))
save('elabd', cards.elabd()); save('kampi', cards.kampi())
for app, bg in (('ElAbd', '#1E6F9E'), ('Kampi', '#C9202F')):
    for where, k in (('App Store', 'appstore'), ('Google Play', 'play')):
        [save(f'{app.lower()}-{k}{s}', cards.store(app, where, bg, w)) for s, w in (('', 197), ('-mid', 270), ('-phone', 150))]
for fn, n in ((editor.career, 'gitlog'), (editor.stack, 'imports')): save(n, fn(True)); save(f'{n}-phone', fn(False))
