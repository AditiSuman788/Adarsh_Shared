import os
from pptx_gen import Presentation, para, run, Canvas

NAVY, BLUE, MID, LIGHT, TINT, GREY, TXT, MUTED = '1F3864', '2E75B6', '9DC3E6', 'DEEAF6', 'F3F7FB', 'F2F2F2', '222222', '595959'
LOGOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logos')

def logo_bytes(name):
    for ext in ('png', 'jpg', 'jpeg'):
        f = os.path.join(LOGOS, f'{name}.{ext}')
        if os.path.exists(f):
            return open(f, 'rb').read(), ext
    return None, None

def logos(s, y=0.18, h=0.62, right=13.05):
    """GF monogram and MNIT seal at top-right, each at its native aspect ratio (GF 261x224, MNIT 220x221)."""
    x = right
    for name, label, ratio in (('mnit', 'MNIT Jaipur logo', 220 / 221), ('gf', 'GF logo', 261 / 224)):
        w = h * ratio; x -= w
        b, ext = logo_bytes(name)
        if b: s.image(x, y, w, h, b, ext)
        else: s.text(x, y, w, h, para(run(label, 9, color=MUTED), align='ctr'), fill='FFFFFF', line=MID, anchor='ctr', margin=0.02)
        x -= 0.2

def header(s, title, n, subtitle=None):
    s.rect(0, 0, 13.333, 1.0, 'FFFFFF')
    s.text(0.5, 0.15, 10.8, 0.75, para(run(title, 30, True, color=NAVY)), anchor='ctr')
    logos(s)
    s.rect(0.5, 0.98, 12.33, 0.05, BLUE)
    if subtitle: s.text(0.5, 1.1, 12.3, 0.5, para(run(subtitle, 16, italic=True, color=MUTED)))
    footer(s, n)

def footer(s, n):
    s.rect(0, 7.1, 13.333, 0.4, TINT)
    s.text(0.5, 7.12, 9, 0.36, para(run('Pre-Silicon Validation of an Automotive TSN Ethernet Switch', 11, color=MUTED)), anchor='ctr')
    s.text(11.8, 7.12, 1.0, 0.36, para(run(str(n), 11, color=MUTED), align='r'), anchor='ctr')

def bullets(items, size=22, color=TXT, gap=12, ch='•'):
    out = []
    for it in items:
        if isinstance(it, tuple): out.append(para(run(it[0], size - 2, color=MUTED), bullet='–', level=1, space_after=gap - 4))
        else: out.append(para(run(it, size, color=color), bullet=ch, space_after=gap))
    return out

def diagram():
    c = Canvas(900, 420, (243, 247, 251)); b = (31, 56, 100); w = (255, 255, 255); l = (222, 234, 246); m = (157, 195, 230)
    c.rect(40, 60, 380, 300, l, border=b, bw=3); c.rect(70, 110, 140, 70, w, border=b); c.rect(250, 110, 140, 70, w, border=b)
    c.rect(70, 220, 320, 70, m, border=b); c.rect(70, 310, 140, 36, w, border=b); c.rect(600, 120, 260, 200, w, border=b, bw=3)
    c.line(420, 140, 600, 140, b, 4); c.line(210, 328, 600, 328, b, 4); c.line(600, 328, 600, 320, b, 4)
    return c.png()

