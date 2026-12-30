"""Report figures: crops of the deck diagrams and new SVG diagrams, rendered to PNG with headless Edge."""
import os
import shutil
import subprocess
import sys
from xml.sax.saxutils import escape

WIN_DIR = '/mnt/c/Users/Public/rb'
WIN_PATH = r'C:\Users\Public\rb'
OUT = os.path.expanduser('~/Adarsh_Shared/Adarsh_SemWaiver/report_build/png')
EDGE = '/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
NAVY, BLUE, MID, LIGHT, TINT, GREY, TXT, MUTED, ORANGE = '#1F3864', '#2E75B6', '#9DC3E6', '#DEEAF6', '#F3F7FB', '#F2F2F2', '#222222', '#595959', '#C55A11'
GREEN, YELLOW, RED = '#2E7D32', '#E0A100', '#C62828'
S1, S2 = '#2a78d6', '#eb6834'  # chart series (validated pair)
FONT = "font-family='Calibri, Segoe UI, Arial'"
PPI = 180  # slide renders are 2400 x 1350 px for 13.333 x 7.5 in


def shot(name, html, w, h, scale=1):
    os.makedirs(OUT, exist_ok=True)
    open(f'{WIN_DIR}/{name}.html', 'w').write(html)
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars', f'--force-device-scale-factor={scale}',
                    f'--window-size={w},{h}', f'--screenshot={WIN_PATH}\\{name}.png', f'file:///C:/Users/Public/rb/{name}.html'],
                   capture_output=True, timeout=90)
    shutil.move(f'{WIN_DIR}/{name}.png', f'{OUT}/{name}.png')
    os.remove(f'{WIN_DIR}/{name}.html')


def crop(name, slide, x0, y0, x1, y1):
    X, Y, W, H = int(x0 * PPI), int(y0 * PPI), int((x1 - x0) * PPI), int((y1 - y0) * PPI)
    html = (f"<html><body style='margin:0;background:#fff'><div style='position:relative;width:{W}px;height:{H}px;overflow:hidden'>"
            f"<img src='slides/s{slide:02d}.png' style='position:absolute;left:-{X}px;top:-{Y}px'></div></body></html>")
    shot(name, html, W, H)


def image_to_png(name, src_rel, w, h):
    html = f"<html><body style='margin:0'><img src='{src_rel}' style='width:{w}px;height:{h}px;display:block'></body></html>"
    shot(name, html, w, h)


class S:
    def __init__(self, w, h):
        self.w, self.h, self.x = w, h, []

    def add(self, s):
        self.x.append(s)

    def text(self, x, y, t, size=18, anchor='middle', bold=False, italic=False, color=TXT):
        lines = t.split('\n')
        y0 = y - (len(lines) - 1) * size * 0.6
        for k, ln in enumerate(lines):
            st = (" font-weight='bold'" if bold else '') + (" font-style='italic'" if italic else '')
            self.add(f"<text x='{x}' y='{y0 + k*size*1.2 + size*0.35:.1f}' {FONT} font-size='{size}' fill='{color}' "
                     f"text-anchor='{anchor}'{st}>{escape(ln)}</text>")

    def box(self, x, y, w, h, t='', size=18, bold=False, fill='#fff', stroke=NAVY, color=None, rx=4, sw=1.6, dash=False, sub=None, subsize=None):
        d = " stroke-dasharray='6,4'" if dash else ''
        st = f"stroke='{stroke}' stroke-width='{sw}'" if stroke else "stroke='none'"
        self.add(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' {st}{d}/>")
        c = color or ('#fff' if fill in (NAVY, BLUE, ORANGE, GREEN, RED) else NAVY)
        if t and sub:
            ss = subsize or size - 3
            self.text(x + w/2, y + h/2 - ss*0.62, t, size, bold=True, color=c)
            self.text(x + w/2, y + h/2 + size*0.62, sub, ss, color='#fff' if c == '#fff' else TXT)
        elif t:
            self.text(x + w/2, y + h/2, t, size, bold=bold, color=c)

    def line(self, x1, y1, x2, y2, sw=1.6, color=NAVY, dash=False):
        d = " stroke-dasharray='6,5'" if dash else ''
        self.add(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{sw}'{d}/>")

    def arrow(self, x1, y1, x2, y2, label='', size=16, color=NAVY, sw=2, both=False, loff=(0, -10), dash=False):
        d = " stroke-dasharray='6,5'" if dash else ''
        mk = {NAVY: 'an', BLUE: 'ab', ORANGE: 'ao', MUTED: 'am', GREEN: 'ag', RED: 'ar'}.get(color, 'an')
        st = f" marker-start='url(#{mk})'" if both else ''
        self.add(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{sw}' marker-end='url(#{mk})'{st}{d}/>")
        if label:
            self.text((x1 + x2)/2 + loff[0], (y1 + y2)/2 + loff[1], label, size, italic=True, color=color)

    def poly(self, pts, color=NAVY, sw=2, end=True):
        p = ' '.join(f'{a},{b}' for a, b in pts)
        mk = {NAVY: 'an', BLUE: 'ab', ORANGE: 'ao', MUTED: 'am'}.get(color, 'an')
        me = f" marker-end='url(#{mk})'" if end else ''
        self.add(f"<polyline points='{p}' fill='none' stroke='{color}' stroke-width='{sw}'{me}/>")

    def circle(self, cx, cy, r, fill='#fff', stroke=NAVY, t='', size=16, color=None):
        self.add(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{fill}' stroke='{stroke}' stroke-width='1.6'/>")
        if t: self.text(cx, cy, t, size, bold=True, color=color or ('#fff' if fill in (NAVY, BLUE) else NAVY))

    def svg(self):
        mk = ''.join(f"<marker id='{i}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
                     f"<path d='M0,0 L10,5 L0,10 z' fill='{c}'/></marker>"
                     for i, c in (('an', NAVY), ('ab', BLUE), ('ao', ORANGE), ('am', MUTED), ('ag', GREEN), ('ar', RED)))
        return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{self.w}' height='{self.h}' viewBox='0 0 {self.w} {self.h}'>"
                f"<rect width='100%' height='100%' fill='#fff'/><defs>{mk}</defs>" + ''.join(self.x) + '</svg>')


def render(name, s):
    shot(name, f"<html><body style='margin:0;background:#fff'>{s.svg()}</body></html>", s.w, s.h, scale=2.5)


# ---------------- new figures ----------------
def gantt():
    s = S(900, 470)
    months = ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    x0, mw = 290, 85
    for k, m in enumerate(months):
        s.box(x0 + k*mw, 20, mw - 3, 34, m, 17, bold=True, fill=NAVY, stroke=None)
        s.line(x0 + k*mw, 58, x0 + k*mw, 410, 1, MID, dash=True)
    rows = [('Ramp-up and PHY bring-up', 0, 1.6, BLUE), ('Test plan', 1.0, 2.0, BLUE), ('Command protocol and PC agent', 1.2, 2.6, BLUE),
            ('DMA engine tests', 2.0, 3.8, BLUE), ('Layer-2 switch tests', 3.0, 5.0, BLUE), ('Forward modes, mirroring, counters', 4.6, 6.0, ORANGE),
            ('Registers, throughput, regression', 4.8, 6.2, ORANGE), ('Second FPGA and emulator', 5.2, 7.0, ORANGE), ('Stream policing (802.1Qci)', 6.3, 7.0, ORANGE),
            ('Documents and knowledge transfer', 3.5, 7.0, MUTED)]
    for k, (t, a, b, c) in enumerate(rows):
        y = 70 + k*34
        s.text(280, y + 13, t, 16, anchor='end', color=TXT)
        s.box(x0 + a*mw, y + 2, (b - a)*mw - 3, 24, '', fill=c, stroke=None, rx=5)
    s.line(x0 + 2.9*mw, 60, x0 + 2.9*mw, 410, 2.5, NAVY)
    s.text(x0 + 2.9*mw + 6, 425, 'mid-term', 15, anchor='start', italic=True, bold=True, color=NAVY)
    for lx, c, t in ((300, BLUE, 'mainly before mid-term'), (520, ORANGE, 'after mid-term'), (690, MUTED, 'throughout')):
        s.box(lx, 445, 16, 16, fill=c, stroke=None); s.text(lx + 22, 453, t, 15, anchor='start')
    render('gantt', s)


def frame_format():
    s = S(900, 365)
    s.text(450, 22, 'Ethernet frame (untagged)', 19, bold=True, color=NAVY)
    f = [('Dest. MAC', 6, LIGHT), ('Source MAC', 6, LIGHT), ('Ethertype', 4, GREY), ('Payload', 16, '#fff'), ('FCS', 3, GREY)]
    tot = sum(w for _, w, _ in f); x = 30
    for t, w, c in f:
        ww = 840 * w / tot
        s.box(x, 45, ww, 60, t, 17, bold=True, fill=c, stroke=NAVY, rx=0)
        s.text(x + ww/2, 122, {'Dest. MAC': '6 B', 'Source MAC': '6 B', 'Ethertype': '2 B', 'Payload': '46–1500 B', 'FCS': '4 B'}[t], 15, color=MUTED)
        x += ww
    s.text(450, 165, 'Ethernet frame with an 802.1Q VLAN tag (4 bytes inserted after the source MAC)', 19, bold=True, color=NAVY)
    f2 = [('Dest. MAC', 6, LIGHT), ('Source MAC', 6, LIGHT), ('VLAN tag', 4, BLUE), ('Ethertype', 4, GREY), ('Payload', 12, '#fff'), ('FCS', 3, GREY)]
    tot = sum(w for _, w, _ in f2); x = 30; tagx = 0
    for t, w, c in f2:
        ww = 840 * w / tot
        if t == 'VLAN tag': tagx = (x, ww)
        s.box(x, 185, ww, 55, t, 17, bold=True, fill=c, stroke=NAVY, rx=0)
        x += ww
    tx, tw = tagx
    parts = [('TPID 0x8100', 16, 280), ('PCP', 3, 110), ('DEI', 1, 80), ('VID', 12, 230)]
    px = 150
    s.line(tx, 240, px, 262, 1.4, BLUE); s.line(tx + tw, 240, px + sum(p[2] for p in parts), 262, 1.4, BLUE)
    for t, bits, w in parts:
        s.box(px, 262, w, 44, t, 16, bold=True, fill=TINT, stroke=BLUE, rx=0)
        s.text(px + w/2, 320, f'{bits} bit' + ('s' if bits > 1 else ''), 14, color=MUTED)
        px += w
    s.text(450, 350, 'TPID: marks the tag   |   PCP: priority 0–7   |   DEI: drop eligible   |   VID: VLAN ID 0–4095', 15, color=TXT)
    render('frame_format', s)


def learning_example():
    s = S(900, 420)
    for k, (title, src, msg, learn, act) in enumerate((
            ('Step 1: A sends frame F1 to B', 1, 'SMAC A, DMAC B', 'learn  A → Port 1', 'B unknown: flood to ports 2 and 3'),
            ('Step 2: B replies with frame F2', 2, 'SMAC B, DMAC A', 'learn  B → Port 2', 'A known: forward to port 1 only'))):
        ox = k * 450
        s.text(ox + 225, 22, title, 19, bold=True, color=NAVY)
        s.box(ox + 140, 150, 170, 80, 'L2 switch', 19, bold=True, fill=NAVY, stroke=None)
        ports = {1: (ox + 60, 110), 2: (ox + 390, 110), 3: (ox + 225, 330)}
        anchors = {1: (ox + 140, 175), 2: (ox + 310, 175), 3: (ox + 225, 230)}
        for p, (cx, cy) in ports.items():
            s.circle(cx, cy, 30, fill=LIGHT, t='ABC'[p - 1], size=20)
            s.text(cx, cy + 46 if p != 3 else cy + 46, f'Port {p}', 15, color=MUTED)
        if k == 0:
            s.arrow(ports[1][0] + 22, ports[1][1] + 22, anchors[1][0], anchors[1][1], color=BLUE)
            s.arrow(anchors[2][0], anchors[2][1], ports[2][0] - 22, ports[2][1] + 22, color=ORANGE, dash=True)
            s.arrow(anchors[3][0], anchors[3][1], ports[3][0], ports[3][1] - 30, color=ORANGE, dash=True)
        else:
            s.arrow(ports[2][0] - 22, ports[2][1] + 22, anchors[2][0], anchors[2][1], color=BLUE)
            s.arrow(anchors[1][0], anchors[1][1], ports[1][0] + 22, ports[1][1] + 22, color=ORANGE)
        s.text(ox + 225, 60, msg, 16, italic=True, color=BLUE)
        s.box(ox + 270, 260, 175, 58, '', fill=TINT, stroke=MID)
        s.text(ox + 357, 276, 'FDB', 15, bold=True, color=NAVY)
        s.text(ox + 357, 300, 'A → 1' if k == 0 else 'A → 1,  B → 2', 15, color=TXT)
        s.text(ox + 225, 395, learn + ';  ' + act, 15, color=TXT)
    s.line(450, 40, 450, 380, 1, MID, dash=True)
    render('learning_example', s)


def ageing_move():
    s = S(900, 300)
    steps = [('B on port 1', 'FDB: B → 1', LIGHT), ('B moves to port 2', 'FDB still: B → 1', GREY), ('Frames to B go to port 1', 'B gets nothing', '#FBE5D6'),
             ('Ageing timer expires', 'entry B removed', LIGHT), ('Next frame to B flooded', 'B relearned on port 2', '#E2F0D9')]
    for k, (t, d, c) in enumerate(steps):
        x = 20 + k*176
        s.box(x, 60, 160, 110, '', fill=c, stroke=NAVY)
        s.text(x + 80, 92, t.replace(' to ', '\nto ', 1) if len(t) > 18 else t, 15, bold=True, color=NAVY)
        s.text(x + 80, 135, d, 15, color=TXT)
        if k: s.arrow(x - 14, 115, x, 115, color=NAVY)
    s.text(450, 28, 'Why ageing is needed: a station that moves', 19, bold=True, color=NAVY)
    s.box(20, 200, 860, 80, '', fill=TINT, stroke=MID)
    s.text(450, 225, 'Each entry keeps the time it was last seen. A background task removes entries not seen for the ageing time', 15)
    s.text(450, 255, '(typically 300 s, configurable). Static entries are never aged out.', 15)
    render('ageing_move', s)


def sf_ct():
    s = S(900, 280)
    s.text(450, 22, 'Store-and-forward and cut-through', 19, bold=True, color=NAVY)
    for k, (t, rx, txs, note) in enumerate((('Store-and-forward', 0, 520, 'waits for the whole frame, checks the FCS, then sends'),
                                             ('Cut-through', 0, 230, 'starts sending after the header; lower latency, bad frames pass'))):
        y = 60 + k*105
        s.text(20, y + 22, t, 17, anchor='start', bold=True, color=NAVY)
        s.box(200, y, 320, 40, 'frame received on port N', 15, fill=LIGHT, stroke=NAVY, rx=0)
        s.box(200 + txs - 200 + 20, y + 48, 320, 40, 'frame sent on port M', 15, fill=BLUE, stroke=None, rx=0)
        s.text(200 + txs + 160, y + 68, note, 14, anchor='start', italic=True, color=MUTED) if False else None
        s.text(560 if k == 0 else 600, y + 20, '', 14)
    s.text(450, 262, 'time  →', 15, italic=True, color=MUTED)
    s.text(860, 130, 'latency =\none full frame', 15, anchor='end', color=ORANGE, bold=True)
    s.text(860, 235, 'latency =\nheader only', 15, anchor='end', color=ORANGE, bold=True)
    render('sf_ct', s)


def ring():
    s = S(900, 360)
    import math
    cx, cy, r = 240, 175, 130
    n = 12
    for k in range(n):
        a0, a1 = 2*math.pi*k/n - math.pi/2, 2*math.pi*(k + 1)/n - math.pi/2
        used = 2 <= k <= 7
        fill = BLUE if used else LIGHT
        x0, y0 = cx + r*math.cos(a0), cy + r*math.sin(a0)
        x1, y1 = cx + r*math.cos(a1), cy + r*math.sin(a1)
        xi0, yi0 = cx + 70*math.cos(a0), cy + 70*math.sin(a0)
        xi1, yi1 = cx + 70*math.cos(a1), cy + 70*math.sin(a1)
        s.add(f"<path d='M{xi0:.1f},{yi0:.1f} L{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f} L{xi1:.1f},{yi1:.1f} A70,70 0 0 0 {xi0:.1f},{yi0:.1f} z' fill='{fill}' stroke='#fff' stroke-width='3'/>")
    s.text(cx, cy, 'receive\nqueue', 17, bold=True, color=NAVY)
    for k, lab, col in ((2, 'SW read pointer', ORANGE), (8, 'HW write pointer', NAVY)):
        a = 2*math.pi*k/n - math.pi/2
        s.arrow(cx + 190*math.cos(a), cy + 190*math.sin(a), cx + 135*math.cos(a), cy + 135*math.sin(a), color=col, sw=3)
        s.text(cx + 215*math.cos(a) + (60 if k == 8 else -45), cy + 205*math.sin(a) + (22 if k == 8 else -6), lab, 15, bold=True, color=col)
    items = [('Hardware (DMA)', 'writes a descriptor and the frame at the write pointer, then moves the pointer and raises the interrupt'),
             ('Software (CPU)', 'reads frames from the read pointer up to the write pointer, then moves the read pointer to free the space'),
             ('Wraparound', 'both pointers return to the start at the end of the buffer'),
             ('Queue full', 'write pointer catches the read pointer: new frames are held or dropped')]
    for k, (t, d) in enumerate(items):
        y = 35 + k*80
        s.box(470, y, 8, 62, fill=BLUE if k < 2 else ORANGE, stroke=None, rx=0)
        s.text(490, y + 12, t, 17, anchor='start', bold=True, color=NAVY)
        words = d.split(); l1, l2 = ' '.join(words[:9]), ' '.join(words[9:])
        s.text(490, y + 36, l1, 14, anchor='start'); s.text(490, y + 54, l2, 14, anchor='start')
    s.box(40, 330, 16, 16, fill=BLUE, stroke=None); s.text(62, 338, 'frames waiting', 14, anchor='start')
    s.box(200, 330, 16, 16, fill=LIGHT, stroke=None); s.text(222, 338, 'free', 14, anchor='start')
    render('ring', s)


def irq_wave():
    s = S(900, 330)
    s.text(450, 22, 'Case study: a one-clock interrupt pulse', 19, bold=True, color=NAVY)
    x0 = 170
    s.text(150, 75, 'clock', 16, anchor='end', bold=True)
    pts = []
    for k in range(17):
        x = x0 + k*40
        pts += [(x, 90), (x, 60), (x + 20, 60), (x + 20, 90)]
    s.poly(pts, MUTED, 1.6, end=False)
    s.text(150, 140, 'DMA interrupt', 16, anchor='end', bold=True)
    s.poly([(x0, 150), (x0 + 240, 150), (x0 + 240, 120), (x0 + 280, 120), (x0 + 280, 150), (x0 + 680, 150)], BLUE, 2.5, end=False)
    s.text(x0 + 260, 108, 'one clock', 14, italic=True, color=BLUE)
    s.text(150, 200, 'level-triggered', 16, anchor='end', bold=True)
    s.text(150, 220, 'controller', 14, anchor='end', color=MUTED)
    for xx in (x0 + 100, x0 + 400):
        s.line(xx, 110, xx, 235, 1.6, RED, dash=True)
    s.text(x0 + 100, 252, 'samples', 14, color=RED); s.text(x0 + 400, 252, 'samples', 14, color=RED)
    s.text(x0 + 560, 205, 'pulse missed ✗', 17, bold=True, color=RED)
    s.text(150, 290, 'edge-triggered', 16, anchor='end', bold=True)
    s.text(150, 310, 'controller', 14, anchor='end', color=MUTED)
    s.arrow(x0 + 240, 270, x0 + 240, 300, color=GREEN, sw=3)
    s.text(x0 + 560, 295, 'rising edge caught ✓', 17, bold=True, color=GREEN)
    render('irq_wave', s)


def method_flow():
    s = S(900, 520)
    steps = [('1', 'Read the register map', 'and the IP manual'), ('2', 'Separate standard', 'from vendor behaviour'), ('3', 'Follow the frame', 'path and the tables'),
             ('4', 'Write every', 'combination as a test'), ('5', 'Give it an ID, a motive', 'and a pass criterion'), ('6', 'Code the test', 'and the PC handler'),
             ('7', 'Run on FPGA,', 'then on the emulator')]
    pos = {}
    for k, (n, a, b) in enumerate(steps):
        row, col = divmod(k, 4)
        x = 20 + col*220 if row == 0 else 20 + (3 - col)*220
        y = 30 + row*160
        pos[k] = (x, y)
        s.box(x, y, 195, 105, '', fill=LIGHT if k % 2 else TINT, stroke=NAVY)
        s.circle(x + 22, y + 22, 15, fill=NAVY, t=n, size=16)
        s.text(x + 105, y + 52, a, 16, bold=True, color=NAVY)
        s.text(x + 105, y + 80, b, 15)
        if k < 3: s.arrow(x + 195, y + 52, x + 220, y + 52)
        elif k == 3: s.arrow(x + 97, y + 105, x + 97, y + 160)
        elif k < 6: s.arrow(x, y + 52, x - 25, y + 52)
    x7, y7 = pos[6]
    cx, cy = x7 + 97, 410
    s.arrow(cx, y7 + 105, cx, cy - 45)
    s.add(f"<polygon points='{cx},{cy-45} {cx+95},{cy} {cx},{cy+45} {cx-95},{cy}' fill='#fff' stroke='{ORANGE}' stroke-width='2'/>")
    s.text(cx, cy, 'Pass?', 17, bold=True, color=ORANGE)
    s.arrow(cx - 95, cy, 175, cy, color=GREEN); s.text(210, cy - 16, 'yes', 15, color=GREEN, bold=True)
    s.box(15, cy - 35, 160, 70, 'Update the', 16, bold=True, fill='#E2F0D9', stroke=GREEN, sub='test plan', subsize=16)
    s.arrow(cx + 95, cy, 560, cy, color=ORANGE); s.text(cx + 125, cy - 14, 'no', 15, color=ORANGE, bold=True)
    s.box(560, cy - 85, 320, 170, '', fill='#FBE5D6', stroke=ORANGE)
    s.text(720, cy - 58, 'Find the cause', 17, bold=True, color=ORANGE)
    s.text(720, cy - 25, 'test bug → fix the test', 15)
    s.text(720, cy + 3, 'driver bug → report to the team', 15)
    s.text(720, cy + 31, 'hardware bug → small reproducer', 15)
    s.text(720, cy + 59, 'and an issue to the IP vendor', 15)
    render('method_flow', s)


def phases():
    s = S(900, 250)
    ph = [('0', 'PHY\nbring-up'), ('1', 'Command\nprotocol'), ('2', 'DMA\ntests'), ('3', 'Layer-2\nswitch'), ('4', 'Through-\nput'),
          ('5', 'Counters,\nregisters'), ('6', 'Regression\nat scale'), ('7', 'Emulator,\nplatforms'), ('8', 'Stream\npolicing')]
    w = 96
    for k, (n, t) in enumerate(ph):
        x = 12 + k*w
        after = k >= 5
        fill = ORANGE if after else (NAVY if k % 2 == 0 else BLUE)
        pts = f"{x},{60} {x+w-14},{60} {x+w+4},{120} {x+w-14},{180} {x},{180} {x+18 if k else x},{120}"
        s.add(f"<polygon points='{pts}' fill='{fill}' stroke='#fff' stroke-width='2'/>")
        s.text(x + w/2 + 2, 85, f'Phase {n}', 14, bold=True, color='#fff')
        s.text(x + w/2 + 2, 135, t, 15, bold=True, color='#fff')
    s.text(260, 30, 'covered in the mid-term report', 16, italic=True, color=NAVY)
    s.text(705, 30, 'added after the mid-term', 16, italic=True, color=ORANGE)
    s.line(12, 42, 490, 42, 2, NAVY); s.line(492, 42, 880, 42, 2, ORANGE)
    s.text(450, 220, 'Each phase builds on the one before it: later tests reuse the framework and the DMA path.', 15, italic=True, color=MUTED)
    render('phases', s)


def token_bucket():
    s = S(900, 400)
    s.text(450, 22, 'Flow meter: two token buckets (two-rate, three-colour)', 19, bold=True, color=NAVY)
    for k, (name, rate, size, col) in enumerate((('Committed bucket', 'CIR', 'CBS', GREEN), ('Excess bucket', 'EIR', 'EBS', YELLOW))):
        x = 110 + k*320
        s.text(x + 80, 62, f'tokens added at {rate}', 15, italic=True, color=MUTED)
        s.arrow(x + 80, 72, x + 80, 105, color=MUTED)
        s.add(f"<path d='M{x},{110} L{x+20},{260} L{x+140},{260} L{x+160},{110}' fill='{TINT}' stroke='{NAVY}' stroke-width='2'/>")
        s.add(f"<path d='M{x+12},{170} L{x+20},{258} L{x+140},{258} L{x+148},{170} z' fill='{col}' opacity='0.55'/>")
        s.text(x + 80, 215, name, 15, bold=True, color=NAVY)
        s.text(x + 80, 280, f'size = {size}', 15, color=TXT)
    s.box(20, 310, 270, 70, '', fill='#E2F0D9', stroke=GREEN)
    s.text(155, 333, 'GREEN', 17, bold=True, color=GREEN); s.text(155, 360, 'enough committed tokens: pass', 14)
    s.box(315, 310, 270, 70, '', fill='#FFF2CC', stroke=YELLOW)
    s.text(450, 333, 'YELLOW', 17, bold=True, color='#9C6B00'); s.text(450, 360, 'only excess tokens: pass, may drop', 14)
    s.box(610, 310, 270, 70, '', fill='#F8D7DA', stroke=RED)
    s.text(745, 333, 'RED', 17, bold=True, color=RED); s.text(745, 360, 'no tokens: frame dropped', 14)
    s.text(780, 160, 'frame of N bytes\ntakes N tokens', 15, color=NAVY, bold=True)
    s.arrow(780, 190, 780, 240, color=NAVY)
    render('token_bucket', s)


def gate_gcl():
    s = S(900, 250)
    s.text(450, 22, 'Stream gate: a gate control list repeats every cycle', 19, bold=True, color=NAVY)
    segs = [('open', 2), ('closed', 3), ('open', 1.5), ('closed', 1.5)] * 2
    x = 80; unit = 46
    for t, w in segs:
        ww = w*unit
        s.box(x, 70, ww - 2, 60, t, 16, bold=True, fill=GREEN if t == 'open' else '#BBBBBB', stroke=None, rx=0, color='#fff')
        x += ww
    cyc = 8*unit
    s.line(80, 145, 80, 160, 2); s.line(80 + cyc, 145, 80 + cyc, 160, 2); s.line(80 + 2*cyc, 145, 80 + 2*cyc, 160, 2)
    s.arrow(80, 153, 80 + cyc, 153, both=True)
    s.text(80 + cyc/2, 176, 'cycle time', 15, italic=True, color=NAVY)
    s.text(80, 196, 'base time', 15, italic=True, color=NAVY)
    s.text(450, 230, 'Frames that arrive while the gate is closed are dropped. Each entry can also set the frame priority (IPV).', 15, color=TXT)
    render('gate_gcl', s)


def bars(name, title, groups, series, maxv, h=380, note=''):
    s = S(900, h)
    s.text(450, 22, title, 19, bold=True, color=NAVY)
    x0, y0, y1 = 80, 60, h - 70
    for v in range(0, maxv + 1, 50):
        y = y1 - (y1 - y0) * v / maxv
        s.line(x0, y, 880, y, 1, '#E0E0E0')
        s.text(x0 - 10, y, str(v), 14, anchor='end', color=MUTED)
    s.line(x0, y1, 880, y1, 1.5, MUTED)
    gw = (880 - x0) / len(groups)
    bw = min(70, gw * 0.7 / len(series))
    for g, (gname, vals) in enumerate(groups):
        cx = x0 + gw * (g + 0.5)
        for k, v in enumerate(vals):
            bx = cx - bw * len(vals) / 2 + k * bw + 1
            bh = (y1 - y0) * v / maxv
            s.add(f"<path d='M{bx},{y1} L{bx},{y1-bh+4} Q{bx},{y1-bh} {bx+4},{y1-bh} L{bx+bw-6},{y1-bh} Q{bx+bw-2},{y1-bh} {bx+bw-2},{y1-bh+4} L{bx+bw-2},{y1} z' fill='{series[k][1]}'/>")
            s.text(bx + (bw - 2)/2, y1 - bh - 12, str(v), 15, bold=True, color=TXT)
        s.text(cx, y1 + 22, gname, 16, bold=True, color=TXT)
    lx = 300
    for t, c in series:
        s.box(lx, h - 30, 16, 16, fill=c, stroke=None, rx=2); s.text(lx + 24, h - 22, t, 15, anchor='start'); lx += 180
    if note: s.text(880, h - 22, note, 13, anchor='end', italic=True, color=MUTED)
    render(name, s)


def all_new():
    gantt(); frame_format(); learning_example(); ageing_move(); ring(); irq_wave(); method_flow(); phases(); token_bucket(); gate_gcl()
    sf_ct2()
    bars('results_chart', 'Test cases executed and passed on each platform (DMA engine + switch)',
         [('FPGA prototype 1', [147, 130]), ('FPGA prototype 2', [78, 71]), ('Hardware emulator', [127, 115])],
         [('executed', S1), ('passed', S2)], 200)
    bars('progress_chart', 'Progress from the mid-term to the end-term (main FPGA platform)',
         [('Mid-term', [138, 107, 101]), ('End-term', [223, 147, 130])],
         [('planned', NAVY), ('executed', S1), ('passed', S2)], 250)


def sf_ct2():
    s = S(900, 300)
    s.text(450, 22, 'Store-and-forward and cut-through', 19, bold=True, color=NAVY)
    for k, (t, start, note) in enumerate((('Store-and-forward', 270, 'latency =\none full frame'), ('Cut-through', 70, 'latency =\nheader only'))):
        y = 55 + k*115
        s.text(20, y + 38, t, 17, anchor='start', bold=True, color=NAVY)
        s.box(200, y, 260, 32, 'received on port N', 15, fill=LIGHT, stroke=NAVY, rx=0)
        s.box(200 + start, y + 40, 260, 32, 'sent on port M', 15, fill=BLUE, stroke=None, rx=0)
        s.arrow(200, y + 85, 200 + start, y + 85, color=ORANGE, both=True, sw=1.6)
        s.text(200 + start + 280, y + 56, note, 15, anchor='start', bold=True, color=ORANGE)
    s.text(450, 285, 'Store-and-forward checks the FCS and drops bad frames. Cut-through is faster, but a bad frame is already on its way.', 14, italic=True, color=MUTED)
    render('sf_ct', s)


def all_crops():
    crop('mcu', 3, 0.55, 1.3, 6.95, 6.95)
    crop('osi', 4, 0.65, 1.3, 4.35, 7.0)
    crop('presilicon', 6, 0.55, 1.4, 12.95, 3.3)
    crop('platform', 8, 0.65, 1.35, 12.65, 7.05)
    crop('framework', 9, 0.65, 2.15, 12.65, 6.95)
    crop('protocol', 10, 0.65, 1.2, 12.65, 7.05)
    crop('regression', 11, 0.55, 4.6, 12.95, 5.75)
    crop('dma', 12, 0.55, 1.3, 13.1, 6.9)
    crop('framepath', 14, 0.55, 1.55, 13.0, 5.55)
    crop('ingress', 15, 0.45, 1.3, 12.75, 6.2)
    crop('lookup', 16, 0.55, 1.3, 12.65, 7.0)
    crop('tp_pipeline', 17, 0.55, 2.9, 12.95, 4.1)
    crop('psfp_pipeline', 18, 0.55, 2.2, 12.95, 3.35)
    crop('tsn_table', 5, 5.95, 1.35, 12.65, 5.5)
    image_to_png('offer', 'offer.jpg', 1089, 884)


if __name__ == '__main__':
    what = sys.argv[1:] or ['crops', 'new']
    if 'crops' in what: all_crops()
    if 'new' in what: all_new()
    for f in what:
        if f not in ('crops', 'new'): globals()[f]()
