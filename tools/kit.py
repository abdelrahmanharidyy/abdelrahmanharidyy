"""Small drawing kit: text as outlines, so visitors need no font files."""
import gi, cairo
gi.require_version('Pango', '1.0'); gi.require_version('PangoCairo', '1.0')
from gi.repository import Pango, PangoCairo

_ctx = cairo.Context(cairo.RecordingSurface(cairo.CONTENT_ALPHA, None))  # unbounded: a sized surface drops glyphs outside it
def _layout(s, size, font):
    l = PangoCairo.create_layout(_ctx); d = Pango.FontDescription(font)
    d.set_absolute_size(size * Pango.SCALE); l.set_font_description(d); l.set_text(s, -1); return l
def width(s, size, font='Ubuntu Bold'): return _layout(s, size, font).get_size()[0] / Pango.SCALE
def text(x, y, s, size=16, fill='#000', font='Ubuntu Bold', anchor='start', extra=''):
    l = _layout(s, size, font); w = l.get_size()[0] / Pango.SCALE
    x -= {'start': 0, 'middle': w / 2, 'end': w}[anchor]
    y -= l.get_baseline() / Pango.SCALE
    _ctx.new_path(); _ctx.move_to(0, 0); PangoCairo.layout_path(_ctx, l)
    n = lambda v: ('%.1f' % v).rstrip('0').rstrip('.').replace('-0.', '-.').replace('0.', '.') if abs(v) < 1 else ('%.1f' % v).rstrip('0').rstrip('.')
    d, cx, cy = '', 0, 0
    for t, p in _ctx.copy_path():
        if t == cairo.PATH_CLOSE_PATH: d += 'z'; cx, cy = sx, sy; continue
        q = [round(v + (y if i % 2 else x), 1) for i, v in enumerate(p)]
        if t == cairo.PATH_MOVE_TO: d += f'M{n(q[0])} {n(q[1])}'; sx, sy = q
        else: d += 'lc'[int(t) - 1] + ' '.join(n(v - (cy if i % 2 else cx)) or '0' for i, v in enumerate(q))
        cx, cy = q[-2], q[-1]
    d = d.replace(' -', '-')
    assert d.count('M') >= len(s.replace(' ', '')), f'glyphs lost in {s!r}'
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def rect(x, y, w, h, fill, r=0, extra=''): return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}" {extra}/>'
def circ(x, y, r, fill, extra=''): return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" {extra}/>'
def path(d, fill='none', extra=''): return f'<path d="{d}" fill="{fill}" {extra}/>'
def line(d, stroke, w, extra=''): return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def g(body, tf='', cls='', style=''):
    a = (f' transform="{tf}"' if tf else '') + (f' class="{cls}"' if cls else '') + (f' style="{style}"' if style else '')
    return f'<g{a}>{body}</g>'
