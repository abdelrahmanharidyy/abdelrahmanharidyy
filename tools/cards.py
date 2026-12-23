"""The two product cards and their store buttons."""
from kit import *
W = 416
CSS = '''
.wave{animation:wave 5s ease-in-out infinite alternate}@keyframes wave{to{transform:translateX(-22px)}}
.float{animation:float 4.6s ease-in-out infinite}@keyframes float{50%{transform:translateY(-5px)}}
.steam{animation:steam 3.4s ease-out infinite}@keyframes steam{0%{opacity:0;transform:translateY(4px)}35%{opacity:.9}100%{opacity:0;transform:translateY(-6px)}}
.fill{animation:fill 7s ease-in-out infinite}@keyframes fill{0%{transform:scaleX(0)}45%,100%{transform:none}}.fill{transform-origin:14px 0}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
'''
INK = '#1B1E26'
def svg(h, title, body, bg):  # the few clear pixels around the frame are the gap between cards on GitHub
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-3 -4 {W+6} {h+8}" width="{W+6}" height="{h+8}"><title>{title}</title><style>{CSS}</style>'
            f'<defs><clipPath id="fr"><rect width="{W}" height="{h}" rx="14"/></clipPath></defs><g clip-path="url(#fr)">{rect(0, 0, W, h, bg)}{body}</g></svg>')

def phone(x, y, screen, rot, uid='p'):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g class="float"><clipPath id="{uid}"><rect x="6" y="6" width="112" height="220" rx="13"/></clipPath>'
            + rect(5, 6, 124, 236, '#000', 18, 'opacity=".22"') + rect(0, 0, 124, 236, '#15181F', 18) + f'<g clip-path="url(#{uid})">{screen}</g>' + rect(44, 11, 36, 7, '#15181F', 3.5) + '</g></g>')

def elabd():
    h = 236
    o = path(f'M0 198q52 -16 104 0t104 0t104 0t104 0t104 0V{h}H0Z', '#1E6F9E', 'class="wave"') + path(f'M-20 218q52 -13 104 0t104 0t104 0t104 0t104 0V{h}H-20Z', '#F3D9A2', 'class="wave" style="animation-delay:-2s"')
    s = rect(0, 0, 124, 236, '#F4FAFC') + rect(0, 0, 124, 104, '#63C0E2') + circ(94, 34, 10, '#FFD75E') + path('M0 74q16 -6 31 0t31 0t31 0t31 0v30h-124Z', '#2288BA') + path('M0 92q30 -9 62 0t62 -3v18H0Z', '#F3D9A2')
    s += rect(30, 56, 46, 36, '#fff') + rect(62, 48, 26, 44, '#EADCC2') + rect(36, 64, 10, 10, '#2C5FAA', 1) + rect(52, 64, 10, 28, '#DE6246', 1) + rect(69, 58, 12, 8, '#2C5FAA', 1) + rect(69, 72, 12, 8, '#2C5FAA', 1)
    s += text(14, 126, 'Sea-view chalet', 12.5, INK) + rect(14, 136, 72, 6, '#C7D5DC', 3) + rect(14, 148, 52, 6, '#DCE6EB', 3)
    s += rect(14, 166, 45, 28, '#DE6246', 8) + text(36.5, 184, 'Buy', 12.5, '#fff', anchor='middle') + rect(65, 166, 45, 28, '#2C5FAA', 8) + text(87.5, 184, 'Rent', 12.5, '#fff', anchor='middle') + rect(14, 204, 96, 6, '#DCE6EB', 3)
    o += phone(280, 22, s, 5)
    o += text(24, 50, 'ElAbd Marketplace', 26, '#fff', 'Ubuntu Ultra-Bold') + text(24, 76, 'Homes to buy, sell and rent', 15.5, '#fff', 'Ubuntu Medium') + text(24, 96, 'in a North Coast resort.', 15.5, '#fff', 'Ubuntu Medium')
    o += text(24, 142, 'About a month', 23, '#FFE38A', 'Ubuntu Ultra-Bold') + text(24, 164, 'from start to App Store, with card', 14.5, '#fff', 'Ubuntu Medium') + text(24, 183, 'payments, push, Arabic, English.', 14.5, '#fff', 'Ubuntu Medium')
    return svg(h, 'ElAbd Marketplace', o, '#2A8DBF')

def kampi():
    h = 236; RED = '#EE2B3B'
    o = circ(330, 250, 150, '#E2394A') + circ(330, 250, 104, '#EC5563')
    s = rect(0, 0, 124, 236, '#F7F8FA') + rect(0, 0, 124, 52, RED) + text(14, 42, 'Kampi', 17, '#fff', 'Ubuntu Ultra-Bold') + text(110, 41, '#76', 12.5, '#fff', 'Ubuntu Medium', 'end')
    s += rect(12, 62, 100, 78, '#fff', 10, 'stroke="#E6E9ED" stroke-width="1.5"')
    s += path('M47 86H77L73 124Q72.500 128 68 128H56Q51.500 128 51 124Z', '#fff', 'stroke="#D5DAE0" stroke-width="1.5"') + path('M48.500 98H75.500L74 112H50Z', RED) + rect(44, 80, 36, 7, '#3A2A24', 3) + ''.join(line(f'M{x} 76q3 -4 0 -8', '#C5CCD4', 2, f'class="steam" style="animation-delay:-{d}s"') for x, d in ((55, 0), (62, 1.1), (69, 2.2)))
    s += rect(14, 151, 96, 5, '#E3E7EB', 2.5) + rect(14, 151, 96, 5, '#2FA36B', 2.5, 'class="fill"') + ''.join(circ(x, 153.5, 6, '#2FA36B') + line(f'M{x-2.6} 153.5l2 2.200l3.600 -4', '#fff', 1.6) for x in (18, 62, 106))
    s += text(62, 183, 'Ready', 17, INK, 'Ubuntu Ultra-Bold', 'middle') + text(62, 200, 'Pick up at 4:29 PM', 11.5, '#5A6570', 'Ubuntu Medium', 'middle')
    o += phone(280, 22, s, -4, 'k')
    o += text(24, 50, 'Kampi', 26, '#fff', 'Ubuntu Ultra-Bold') + text(24, 76, 'Order food on campus, then pick', 15.5, '#fff', 'Ubuntu Medium') + text(24, 96, 'it up when it’s ready.', 15.5, '#fff', 'Ubuntu Medium')
    o += text(24, 142, 'AI checks the IDs', 23, '#FFE9BD', 'Ubuntu Ultra-Bold') + text(24, 164, 'and reads payment screenshots.', 14.5, '#fff', 'Ubuntu Medium') + text(24, 183, 'I work on the backend: wallet,', 14.5, '#fff', 'Ubuntu Medium') + text(24, 202, 'orders and live status.', 14.5, '#fff', 'Ubuntu Medium')
    return svg(h, 'Kampi', o, '#C9202F')

def store(app, where, bg, w):
    """Store buttons carry the app name, so they still make sense when they stack up on a phone."""
    import json, pathlib
    logo = json.loads((pathlib.Path(__file__).parent / 'logos.json').read_text())['apple' if where == 'App Store' else 'play']
    wide = w > 150; fs = 14 if wide else 12.5; s = f'{app} on {where}' if wide else f'{app}, {where}'; tw = width(s, fs) + 24; x = (w - tw) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 42" width="{w}" height="42"><title>{app} on {where}</title>' + rect(3 if wide else 1, 2, w-(6 if wide else 2), 38, bg, 10)
            + g(logo, f'translate({x:.1f} 12.500) scale(.7)', '', 'fill:#fff') + text(x+24, 26, s, fs, '#fff') + '</svg>')
