"""Top picture: an app taken apart into its four layers. The layers snap into one phone and come apart again."""
from kit import *
UB, UM, UU, MB = 'Ubuntu Bold', 'Ubuntu Medium', 'Ubuntu Ultra-Bold', 'Ubuntu Sans Mono Bold'
BIG = ('Works on my machine.', 'Also works in production.')
GROUND = {'day': ('#1D4C93', '#D5E3F7'), 'night': ('#12294F', '#C3D3EC')}

def build(mode, wide):
    W, H = (846, 470) if wide else (360, 590); w, h, gap = 118, 196, 84; cx, top = (560, 40) if wide else (0, 0)
    ground, soft = GROUND[mode]
    iso = 'matrix(.866 .5 -.866 .5 0 0)'
    pt = lambda x, y: ((x-y)*.866, (x+y)*.5)
    rows = [('#F4FAFC', '#A9BDC9'), ('#F7BE45', '#B47E12'), ('#2FA3A0', '#14605F'), ('#F07A5C', '#A03C24')]
    def slab(c, c2, face, stand=''):
        o = ''.join(g(rect(0, 0, w, h, c2, 15), f'translate(0 {k}) {iso}') for k in range(11, 0, -1))
        return o + g(rect(0, 0, w, h, c, 15) + face, iso) + stand
    app = (rect(6, 6, w-12, h-12, '#fff', 11) + '<clipPath id="scr"><rect x="6" y="6" width="106" height="184" rx="11"/></clipPath><g clip-path="url(#scr)">' + rect(6, 6, 106, 78, '#63C0E2') + circ(88, 28, 9, '#FFD75E') + path('M6 62q14 -7 27 0t27 0t27 0t27 0v24H6Z', '#2288BA') + rect(28, 42, 40, 34, '#fff') + rect(56, 34, 22, 42, '#EADCC2') + rect(44, 54, 10, 22, '#DE6246') + '</g>'
           + text(16, 106, 'Sea-view chalet', 11.5, '#1B1E26') + rect(16, 116, 70, 6, '#D3DEE4', 3) + rect(16, 128, 50, 6, '#E3EAEE', 3) + g(rect(16, 150, 86, 28, '#DE6246', 8) + text(59, 168.5, 'Book', 14, '#fff', anchor='middle'), cls='tap'))
    api = ''.join(rect(12, 16+i*44, w-24, 34, '#fff', 7, 'opacity=".32"') + text(w-22 if i < 3 else 22, 38.5+i*44, s, 15, '#3A2703', MB, 'end' if i < 3 else 'start') for i, s in enumerate(('/homes', '/book', '/pay', '200 OK')))
    def cyl(x, y, r=21, hh=24):
        a, b = pt(x, y); return g(path(f'M{-r} {-hh}V0A{r} {r*.5} 0 0 0 {r} 0V{-hh}Z', '#DDF3F1') + path(f'M{r*.3:.0f} {-hh+r*.45:.0f}V{r*.47:.0f}A{r} {r*.5} 0 0 0 {r} 0V{-hh}Z', '#A5D3D0') + f'<ellipse cx="0" cy="{-hh}" rx="{r}" ry="{r*.5}" fill="#fff"/>' + line(f'M{-r+1} {-hh*.45:.0f}A{r} {r*.5} 0 0 0 {r-1} {-hh*.45:.0f}', '#5FA8A5', 1.8), f'translate({a:.1f} {b:.1f})')
    def box(x, y, bw=34, bd=34, hh=34):
        p = lambda X, Y, Z: (lambda q: f'{q[0]:.1f} {q[1]-Z:.1f}')(pt(X, Y))
        o = path(f'M{p(x,y+bd,0)}L{p(x+bw,y+bd,0)}L{p(x+bw,y+bd,hh)}L{p(x,y+bd,hh)}Z', '#2B3345') + path(f'M{p(x+bw,y,0)}L{p(x+bw,y+bd,0)}L{p(x+bw,y+bd,hh)}L{p(x+bw,y,hh)}Z', '#1B2130') + path(f'M{p(x,y,hh)}L{p(x+bw,y,hh)}L{p(x+bw,y+bd,hh)}L{p(x,y+bd,hh)}Z', '#46506A')
        for k in range(3):
            a = pt(x+7, y+bd); o += circ(a[0], a[1]-9-k*9, 2.2, '#8BF0AC', f'class="led" style="animation-delay:-{(x+k*7)%13/9:.1f}s"') + line(f'M{pt(x+13,y+bd)[0]:.1f} {pt(x+13,y+bd)[1]-9-k*9:.1f}L{pt(x+28,y+bd)[0]:.1f} {pt(x+28,y+bd)[1]-9-k*9:.1f}', '#5B6785', 2)
        return o
    faces = [(app, ''), (api, ''), (''.join(line(f'M14 {y}H{w-14}', '#fff', 1.4, 'opacity=".35"') for y in range(24, 190, 22)), cyl(38, 50) + cyl(84, 98) + cyl(38, 146)), (''.join(line(f'M{x} 12V{h-12}', '#fff', 1.4, 'opacity=".3"') for x in range(20, 110, 20)), box(12, 14) + box(70, 58) + box(14, 104) + box(70, 148))]
    grid = ''.join(line(f'M{x} 0V{H}', '#fff', 1, 'opacity=".07"') for x in range(0, W, 26)) + ''.join(line(f'M0 {y}H{W}', '#fff', 1, 'opacity=".07"') for y in range(0, H, 26))
    o = rect(0, 0, W, H, ground) + grid
    # what the tap travels through
    ax, ay = pt(59, 164)
    L = ''
    for i in (3, 2, 1, 0):
        c, c2 = rows[i]; y = top + i*gap
        L += f'<g class="l{i}"><g transform="translate({cx} {y})">{slab(c, c2, *faces[i])}</g></g>'
        if i: L += f'<g class="l{i}">' + line(f'M{cx+ax:.0f} {y+ay-gap+12:.0f}V{y+ay:.0f}', '#fff', 2.4, 'stroke-dasharray="1 7" class="wire"') + '</g>'
    L += f'<circle cx="{cx+ax:.0f}" cy="{top+ay:.0f}" r="6.5" fill="#FFF3B0" stroke="#fff" stroke-width="2" class="drop"/>'
    sc, ox, oy = (1, 0, 0) if wide else (.78, 144, 244)  # phone: same drawing, smaller, under the words
    o += L if wide else g(L, f'translate({ox} {oy}) scale({sc})')
    if wide:
        o += text(34, 128, 'Abdelrahman', 52, '#fff', UU) + text(34, 180, 'Haridy', 52, '#fff', UU) + text(36, 220, 'Full-stack engineer at Milango, Cairo', 19.5, '#fff', UM)
        o += ''.join(text(36, 276+k*27, s, 21, '#FFE08A', UB) for k, s in enumerate(BIG)) + text(36, 344, 'Two apps live on the App Store', 17, soft, UM) + text(36, 366, 'and Google Play.', 17, soft, UM)
    else:
        o += text(17, 54, 'Abdelrahman', 45, '#fff', UU) + text(17, 98, 'Haridy', 45, '#fff', UU) + text(18, 128, 'Full-stack engineer at Milango, Cairo', 17.8, '#fff', UM)
        o += ''.join(text(18, 164+k*23, s, 18.5, '#FFE08A', UB) for k, s in enumerate(BIG)) + text(18, 213, 'Two apps live on both app stores.', 15.5, soft, UM)
    # resting state is the exploded one; the layers snap into a phone and come apart again
    mid = 1.5; k = [round((mid-i)*(gap-13)) for i in range(4)]
    css = ''.join(f'.l{i}{{animation:l{i} 9s cubic-bezier(.6,0,.2,1) infinite}}@keyframes l{i}{{0%,56%,100%{{transform:none}}66%,82%{{transform:translateY({k[i]}px)}}92%{{transform:none}}}}' for i in range(4))
    css += f'.drop{{opacity:0;animation:drop 9s ease-in-out infinite}}@keyframes drop{{0%,6%{{transform:none;opacity:0}}8%{{transform:none;opacity:1}}26%,30%{{transform:translateY({gap*3}px);opacity:1}}48%{{transform:none;opacity:1}}52%,100%{{transform:none;opacity:0}}}}'
    css += '.tap{animation:tap 9s ease-in-out infinite;transform-box:fill-box;transform-origin:50% 50%}@keyframes tap{0%,3%,9%,100%{transform:none}6%{transform:scale(.9)}}.led{animation:led 1.3s steps(1) infinite}@keyframes led{50%{opacity:.2}}'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><title>Abdelrahman Haridy, full-stack engineer</title><style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<defs><clipPath id="fr"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#fr)">{o}</g></svg>')
