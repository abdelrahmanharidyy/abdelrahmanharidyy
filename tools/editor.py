"""Experience as a git log, skills as import lines. Both in the same editor window."""
from kit import *
import json, pathlib
LOGO = json.loads((pathlib.Path(__file__).parent / 'logos.json').read_text())
BG, BAR, EDGE, FG, DIM, GUT = '#141A24', '#1D2532', '#2C3646', '#EEF2F6', '#93A1B1', '#56637A'
RED, YEL, TEA, BLU, GRN = '#FF8566', '#F7C65B', '#4CC5C2', '#7DB2FF', '#8BE0A4'
MB, MM = 'Ubuntu Sans Mono Bold', 'Ubuntu Sans Mono Medium'
CSS = '''
.run{offset-rotate:0deg;animation:run 7s ease-in-out infinite}@keyframes run{0%{offset-distance:0%}78%,100%{offset-distance:100%}}
.ring{animation:ring 2.4s ease-out infinite;transform-box:fill-box;transform-origin:50% 50%}@keyframes ring{0%{transform:scale(.7);opacity:.9}100%{transform:scale(1.9);opacity:0}}
.cur{animation:cur 1.1s steps(1) infinite}@keyframes cur{50%{opacity:0}}
.hop{animation:hop 6s ease-in-out infinite}@keyframes hop{0%,9%,100%{transform:none}4%{transform:translateY(-5px)}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}.run,.ring{opacity:0}}
'''
def window(W, H, title, tab, body, status):
    o = rect(.75, .75, W-1.5, H-1.5, BG, 13, f'stroke="{EDGE}" stroke-width="1.5"') + path(f'M1.5 40V14Q1.5 1.500 14 1.500H{W-14}Q{W-1.5} 1.500 {W-1.5} 14V40Z', BAR)
    o += ''.join(circ(21+i*18, 21, 5.5, c) for i, c in enumerate(('#FF5F57', '#FEBC2E', '#28C840')))
    tw = width(tab, 14, MM) + 28; o += path(f'M78 40V18Q78 10 86 10H{78+tw-8:.0f}Q{78+tw:.0f} 10 {78+tw:.0f} 18V40Z', BG) + text(92, 30, tab, 14, FG, MM)
    o += path(f'M1.5 {H-26}H{W-1.5}V{H-14}Q{W-1.5} {H-1.5} {W-14} {H-1.5}H14Q1.5 {H-1.5} 1.5 {H-14}Z', '#2F63B3') + text(16, H-8.5, status[0], 12.5, '#fff', MM) + text(W-16, H-8.5, status[1], 12.5, '#fff', MM, 'end')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><title>{title}</title><style>{CSS}</style>{o}{body}</svg>'

LOG = [  # lane, type, title, message (wide), message lines (phone), when
 (0, 'feat', 'Full-stack engineer, Milango', 'build ElAbd Marketplace end to end', ['build ElAbd Marketplace', 'end to end'], 'Jul 2026 – now', RED),
 (0, 'perf', 'Backend intern, Milango', 'cut form overhead by 40% on a platform for 29+ enterprise clients', ['cut form overhead by 40%', '(29+ enterprise clients)'], 'Sep 2025 – Jan 2026', RED),
 (0, 'feat', 'Software engineer intern, e-finance', 'work on government payment systems', ['work on government', 'payment systems'], 'Jul – Aug 2025', RED),
 (1, 'test', 'Instructor, VuKids Academy', 'write 50+ contest problems, teach C++ every week', ['write 50+ contest problems,', 'teach C++ every week'], '2024 – 2026', YEL),
 (1, 'fix', 'ECPC finalist and judge', 'check 450+ solutions from other teams', ['check 450+ solutions', 'from other teams'], '2024', YEL),
 (1, 'docs', 'Founder, ICPC BNU community', 'teach 1,000+ students, put a 20-hour C++ course on YouTube', ['teach 1,000+ students, put a', '20-hour C++ course online'], 'Dec 2022 – Jul 2026', YEL),
 (0, 'init', 'B.Sc. Computer Science, Benha National University', 'git init', ['git init'], '', RED)]
def career(wide):
    W = 846 if wide else 360; rh = 58 if wide else 82; top = 98; H = top + rh*6 + (62 if wide else 90); x0, x1 = (38, 70) if wide else (22, 44); tx = 100 if wide else 64
    ys = [top + i*rh for i in range(7)]; o = text(20 if wide else 14, 65, '$', 14.5, GRN, MB) + text(36 if wide else 30, 65, 'git log --graph career', 14.5, FG, MM)
    ys = [v-5 for v in ys] if wide else ys  # dots sit on the middle of each title
    main = f'M{x0} {ys[6]}V{ys[0]}'; k = rh*.5
    side = f'M{x0} {ys[6]}C{x0} {ys[6]-k:.0f} {x1} {ys[6]-k*.7:.0f} {x1} {ys[5]}V{ys[1]}C{x1} {ys[1]-k*1.1:.0f} {x0} {ys[0]+k:.0f} {x0} {ys[0]}'
    o += line(side, YEL, 3.5) + line(main, RED, 3.5)
    o += f'<g class="run" style="offset-path:path(\'{side}\')">{circ(0, 0, 4.5, "#fff")}</g><g class="run" style="offset-path:path(\'{main}\');animation-delay:-3.500s">{circ(0, 0, 4.5, "#fff")}</g>'
    for i, (l, ty, title, msg, small, when, c) in enumerate(LOG):
        y = ys[i]; x = x1 if l else x0
        if i == 0: o += circ(x, y, 9, 'none', f'stroke="{c}" stroke-width="3" class="ring"')
        o += circ(x, y, 9 if i == 0 else 7.5, BG) + circ(x, y, 8 if i == 0 else 6, c)
        if wide:
            y += 5
            o += text(tx, y+1, title, 18, FG); w = width(title, 18)
            if i == 0: o += rect(tx+w+12, y-14, 58, 20, RED, 5) + text(tx+w+41, y+.5, 'HEAD', 13, BG, MB, 'middle')
            o += text(W-22, y, when, 14, DIM, MM, 'end') + text(tx, y+22, ty+':' if i < 6 else '$', 14.5, {'feat': GRN, 'perf': BLU, 'test': YEL, 'fix': RED, 'docs': TEA, 'init': GRN}[ty], MB) + text(tx+width((ty+':' if i < 6 else '$')+' ', 14.5, MB), y+22, msg, 14.5, '#C6D0DB', MM)
        else:
            tl = ['B.Sc. Computer Science,', 'Benha National University'] if i == 6 else ['Software engineer intern,', 'e-finance'] if i == 2 else [title]
            for j, s in enumerate(tl): o += text(tx, y+5+j*19, s, 16.5, FG)
            yy = y + 5 + 19*len(tl)
            if i == 0: o += rect(W-60, y+11, 46, 18, RED, 5) + text(W-37, y+24, 'HEAD', 12, BG, MB, 'middle')
            if when: o += text(tx, yy, when, 13, DIM, MM); yy += 18
            p = ty+':' if i < 6 else '$'; o += text(tx, yy, p, 13.5, {'feat': GRN, 'perf': BLU, 'test': YEL, 'fix': RED, 'docs': TEA, 'init': GRN}[ty], MB)
            first = small if len(tl) == 1 else [' '.join(small)] if i == 6 else ['government payments']
            for j, s in enumerate(first): o += text(tx + (width(p+' ', 13.5, MB) if j == 0 else 0), yy+j*17, s, 13.5, '#C6D0DB', MM)
    return window(W, H, 'Experience', 'career.log', o, ('main', '0 conflicts' if wide else '0 conflicts'))

IMP = [('app', RED, ['React Native'], ['React', 'Expo', 'JavaScript']), ('api', YEL, ['Laravel'], ['PHP', 'Filament', 'Queues', 'WebSockets']), ('database', TEA, ['MySQL', 'Redis'], []),
       ('servers', BLU, ['Docker'], ['Nginx', 'Linux', 'S3', 'Firebase', 'Git']), ('contests', '#C9A3E8', [], ['C++'])]
def chip(x, y, n, c, big, k):
    fs = 15 if big else 14.5; f = 'Ubuntu Bold' if big else 'Ubuntu Medium'; has = n in LOGO; w = width(n, fs, f) + 20 + (23 if has else 0); h = 32
    ink = '#14181F' if big else FG
    o = rect(x, y, w, h, c if big else '#1F2836', 8, '' if big else f'stroke="{EDGE}" stroke-width="1.5"')
    if has:
        o += (rect(x+5, y+5, 22, 22, '#14181F', 5) if big else '') + g(LOGO[n], f'translate({x+8:.1f} {y+8}) scale(.667)')
    o += text(x+w-10, y+21, n, fs, ink, f, 'end')
    return (g(o, cls='hop', style=f'animation-delay:{k*.5-6:.1f}s') if big else o), w
def stack(wide):
    W = 846 if wide else 360; o = ''; y = 58; ln = 1; k = 0; gx = 50 if wide else 16; fs = 15
    def num(y):
        nonlocal ln
        r = text(32, y, str(ln), 13, GUT, MM, 'end') if wide else ''; ln += 1; return r
    o += num(y+12) + text(gx, y+12, '// solid = my main stack,  outline = also in the toolbox' if wide else '// solid = my main stack', fs-1, DIM, MM); y += 32
    if not wide: o += text(gx, y-3, '// outline = also in the toolbox', fs-1, DIM, MM); y += 18
    for src, c, big, small in IMP:
        o += num(y+22) + text(gx, y+22, 'import {', fs, '#D7A8F0', MM); x = gx + width('import { ', fs, MM)
        if not wide: x = gx + 14; y += 34
        for n in big + small:
            isb = n in big; s, w = chip(x, y, n, c, isb, k)
            if not wide and x + w > W - 14: x = gx + 14; y += 39; s, w = chip(x, y, n, c, isb, k)
            o += s; x += w + 7; k += isb
        if not wide: x = gx; y += 38
        o += text(x+3 if wide else x, y+22 if wide else y+14, '} from', fs, '#D7A8F0', MM); x += width('} from ', fs, MM) + (3 if wide else 0); o += text(x, y+22 if wide else y+14, f"'{src}'", fs, c, MB); x += width(f"'{src}' ", fs, MB)
        if src == 'contests': o += text(x+4, y+22 if wide else y+14, '// 1,000+ solved' if not wide else '// 1,000+ problems solved', fs-1, DIM, MM)
        y += 44 if wide else 34
    y += 6 if wide else 4
    o += num(y+16) + text(gx, y+16, 'export default', fs, '#D7A8F0', MM); x = gx + width('export default ', fs, MM); s = 'oneEngineer'; o += text(x, y+16, s, fs, FG, MB) + rect(x+width(s, fs, MB)+4, y+3, 8, 17, FG, 1, 'class="cur"')
    return window(W, y+58, 'Skills', 'stack.js', o, ('main', '0 errors, 3 teas'))
