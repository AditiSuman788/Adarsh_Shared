"""Black-and-white report diagrams as SVG, rendered to PNG through headless Edge."""
import math
import os
import shutil
import subprocess
from xml.sax.saxutils import escape

WIN_DIR = '/mnt/c/Users/Public/rb'
WIN_PATH = r'C:\Users\Public\rb'
OUT = os.path.expanduser('~/aditi_report_build/png')
EDGE = '/mnt/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'
F = "font-family='Times New Roman'"


class S:
    def __init__(self, w, h):
        self.w, self.h, self.x = w, h, []

    def add(self, s):
        self.x.append(s)

    def text(self, x, y, t, size=15, anchor='middle', bold=False, italic=False):
        lines = t.split('\n')
        y0 = y - (len(lines) - 1) * size * 0.6
        for k, ln in enumerate(lines):
            st = (" font-weight='bold'" if bold else '') + (" font-style='italic'" if italic else '')
            self.add(f"<text x='{x}' y='{y0 + k*size*1.2 + size*0.35:.1f}' {F} font-size='{size}' "
                     f"text-anchor='{anchor}'{st}>{escape(ln)}</text>")

    def box(self, x, y, w, h, t='', size=15, bold=False, fill='#fff', dash=False, rx=0, sw=1.6):
        d = " stroke-dasharray='6,4'" if dash else ''
        self.add(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' "
                 f"stroke='#000' stroke-width='{sw}'{d}/>")
        if t:
            self.text(x + w/2, y + h/2, t, size, bold=bold)

    def diamond(self, cx, cy, w, h, t, size=14):
        pts = f"{cx},{cy-h/2} {cx+w/2},{cy} {cx},{cy+h/2} {cx-w/2},{cy}"
        self.add(f"<polygon points='{pts}' fill='#fff' stroke='#000' stroke-width='1.6'/>")
        self.text(cx, cy, t, size)

    def oval(self, cx, cy, rx, ry, t, size=15, bold=False):
        self.add(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='#fff' stroke='#000' stroke-width='1.6'/>")
        self.text(cx, cy, t, size, bold=bold)

    def line(self, x1, y1, x2, y2, sw=1.4, dash=False, color='#000'):
        d = " stroke-dasharray='5,4'" if dash else ''
        self.add(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{sw}'{d}/>")

    def arrow(self, x1, y1, x2, y2, label='', size=13, sw=1.5, dash=False, lpos=0.5, loff=(0, -8)):
        d = " stroke-dasharray='6,4'" if dash else ''
        self.add(f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#000' stroke-width='{sw}' "
                 f"marker-end='url(#ah)'{d}/>")
        if label:
            self.text(x1 + (x2-x1)*lpos + loff[0], y1 + (y2-y1)*lpos + loff[1], label, size, italic=True)

    def poly_arrow(self, pts, label='', size=13):
        p = ' '.join(f'{a},{b}' for a, b in pts)
        self.add(f"<polyline points='{p}' fill='none' stroke='#000' stroke-width='1.5' marker-end='url(#ah)'/>")

    def svg(self):
        defs = ("<defs><marker id='ah' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='8' "
                "markerHeight='8' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='#000'/>"
                "</marker><pattern id='hatch' width='6' height='6' patternUnits='userSpaceOnUse' "
                "patternTransform='rotate(45)'><line x1='0' y1='0' x2='0' y2='6' stroke='#000' "
                "stroke-width='1.2'/></pattern></defs>")
        return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{self.w}' height='{self.h}' "
                f"viewBox='0 0 {self.w} {self.h}'><rect width='100%' height='100%' fill='#fff'/>"
                + defs + ''.join(self.x) + '</svg>')


def render(name, s):
    os.makedirs(WIN_DIR, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    html = f"<html><body style='margin:0;background:#fff'>{s.svg()}</body></html>"
    open(f'{WIN_DIR}/{name}.html', 'w').write(html)
    subprocess.run([EDGE, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--force-device-scale-factor=2.5', f'--window-size={s.w},{s.h}',
                    f'--screenshot={WIN_PATH}\\{name}.png', f'file:///C:/Users/Public/rb/{name}.html'],
                   capture_output=True, timeout=90)
    shutil.move(f"{WIN_DIR}/{name}.png", f"{OUT}/{name}.png")
    os.remove(f'{WIN_DIR}/{name}.html')


# ---------------- figures ----------------
def org_chart():
    s = S(760, 400)
    s.box(280, 20, 200, 60, 'Director\nMr. Priyansh Joshi', 15, bold=True)
    s.box(280, 130, 200, 60, 'Industry Mentor', 15)
    s.box(40, 250, 200, 60, 'App Development\nTeam', 15)
    s.box(280, 250, 200, 60, 'Backend & Data\nTeam', 15)
    s.box(520, 250, 200, 60, 'Product & Design\nTeam', 15)
    s.box(280, 340, 200, 46, 'Intern (Aditi Suman)', 15, bold=True, dash=True)
    s.arrow(380, 80, 380, 130)
    s.line(380, 190, 380, 220)
    s.line(140, 220, 620, 220)
    for x in (140, 380, 620):
        s.arrow(x, 220, x, 250)
    s.arrow(380, 310, 380, 340)
    return s


def gantt():
    phases = [('Ramp-up', 0, 1), ('Exploratory Study', 1, 3), ('Mentor Discussion', 2.85, 3.15),
              ('Learning', 3, 5), ('Implementation', 5, 7), ('Testing & Evaluation', 7, 8),
              ('Demo & Documentation', 8, 9)]
    s = S(820, 380)
    x0, wk, y0, rh = 210, 64, 60, 40
    for k in range(9):
        s.box(x0 + k*wk, 20, wk, 34, f'W{k+1}', 14, bold=True, fill='#e6e6e6')
    for k in range(10):
        s.line(x0 + k*wk, 54, x0 + k*wk, y0 + len(phases)*rh, 0.6, dash=True, color='#888')
    for r, (nm, a, b) in enumerate(phases):
        y = y0 + r*rh
        s.text(x0 - 10, y + rh/2, nm, 14, anchor='end')
        s.add(f"<rect x='{x0+a*wk}' y='{y+9}' width='{(b-a)*wk}' height='{rh-18}' fill='url(#hatch)' stroke='#000' stroke-width='1.3'/>")
    s.line(x0, y0 + len(phases)*rh, x0 + 9*wk, y0 + len(phases)*rh)
    s.text(x0 + 4.5*wk, y0 + len(phases)*rh + 26, 'Week (19 May 2026 – 21 July 2026)', 14, italic=True)
    return s


def architecture():
    s = S(860, 360)
    s.box(20, 130, 170, 90, 'Sloop Mobile App\n(Swipe Feed)', 15, bold=True)
    s.box(270, 130, 170, 90, 'Backend Server', 15, bold=True)
    s.box(520, 40, 300, 120, '', 15)
    s.text(670, 62, 'Recommendation Module', 15, bold=True)
    s.box(540, 82, 125, 60, 'Content-based\nFiltering', 13)
    s.box(680, 82, 125, 60, 'Collaborative\nFiltering', 13)
    s.box(520, 220, 300, 90, 'Database\n(Products, Users, Interactions)', 15, bold=True)
    s.arrow(190, 160, 270, 160, 'swipe event', 13, loff=(0, -12))
    s.arrow(270, 195, 190, 195, 'next card', 13, loff=(0, 18))
    s.arrow(440, 150, 520, 110, 'request\nranking', 12, loff=(-6, -22))
    s.arrow(520, 130, 440, 170, '', 12)
    s.arrow(440, 200, 520, 250, 'store like / skip', 12, loff=(-20, 22))
    s.arrow(670, 220, 670, 160, 'read profiles', 12, loff=(52, 0))
    return s


def swipe_flow():
    s = S(900, 300)
    xs = [20, 200, 380, 560, 740]
    labels = ['User swipes\na card', 'Swipe stored as\nlike / skip', 'Profiles\nupdated',
              'Model ranks\nunseen products', 'Top product shown\nas next card']
    for x, t in zip(xs, labels):
        s.box(x, 60, 140, 80, t, 14, rx=6)
    for k in range(4):
        s.arrow(xs[k] + 140, 100, xs[k+1], 100)
    s.poly_arrow([(810, 140), (810, 230), (90, 230), (90, 140)])
    s.text(450, 252, 'repeats after every swipe', 14, italic=True)
    return s


def model_tree():
    s = S(860, 330)
    s.box(300, 20, 260, 56, 'Recommendation Models', 16, bold=True)
    kids = [(30, 'Popularity-based'), (240, 'Content-based\nFiltering'),
            (450, 'Collaborative\nFiltering'), (660, 'Matrix\nFactorisation')]
    s.line(430, 76, 430, 110)
    s.line(125, 110, 755, 110)
    for x, t in kids:
        s.arrow(x + 95, 110, x + 95, 140)
        s.box(x, 140, 190, 64, t, 15)
    s.box(240, 250, 400, 56, 'Selected for Sloop: Hybrid (Content-based + Collaborative)', 14, bold=True, dash=True)
    s.arrow(335, 204, 380, 250)
    s.arrow(545, 204, 500, 250)
    return s


def methodology():
    s = S(900, 270)
    st = ['Stage I\nRamp-up', 'Stage II\nExploratory\nStudy', 'Stage III\nMentor\nDiscussion',
          'Stage IV\nLearning', 'Stage V\nImplementation', 'Stage VI\nTesting &\nEvaluation']
    wk = ['Week 1', 'Week 2–3', 'End of Week 3', 'Week 4–5', 'Week 6–7', 'Week 8']
    for k, (t, w) in enumerate(zip(st, wk)):
        x = 10 + k*148
        s.box(x, 60, 124, 110, t, 14, rx=6)
        s.text(x + 62, 195, w, 13, italic=True)
        if k < 5:
            s.arrow(x + 124, 115, x + 148, 115)
    s.text(450, 30, 'Six-stage methodology followed during the internship', 15, bold=True)
    return s


def travel_flow():
    s = S(900, 330)
    s.text(450, 22, 'Practice prototype on a public travel dataset', 15, bold=True)
    s.box(20, 60, 180, 70, 'Cities_data.csv\n(city description,\nbest time, transport)', 13)
    s.box(250, 60, 160, 70, 'TF-IDF\nvectors', 14)
    s.box(460, 60, 160, 70, 'Cosine similarity\n(city × city)', 14)
    s.box(670, 60, 210, 70, 'Top 10 similar\ncities', 14, bold=True)
    s.box(20, 200, 180, 70, 'new.csv\n(travel style, type,\ntransport, partner)', 13)
    s.box(250, 200, 160, 70, 'TF-IDF\nvectors', 14)
    s.box(460, 200, 160, 70, 'Cosine similarity\n(user × user)', 14)
    s.box(670, 200, 210, 70, 'Top 5 similar users\n→ their cities', 14, bold=True)
    for y in (95, 235):
        s.arrow(200, y, 250, y)
        s.arrow(410, y, 460, y)
        s.arrow(620, y, 670, y)
    s.text(110, 160, 'Content-based', 14, italic=True)
    s.text(110, 300, 'Collaborative', 14, italic=True)
    return s


def hybrid_pipeline():
    s = S(920, 300)
    s.box(10, 30, 170, 70, 'Product Profile\n(text + numeric)', 14)
    s.box(10, 190, 170, 70, 'User Profile\n(behaviour + attributes)', 13)
    s.box(230, 30, 170, 70, 'Content Score\n(Eq. 8)', 14, bold=True)
    s.box(230, 190, 170, 70, 'Collaborative Score\n(Eq. 10)', 14, bold=True)
    s.box(450, 105, 150, 80, 'Weighted Sum\nw₁·C + w₂·CF\n(Eq. 11)', 14)
    s.box(640, 105, 130, 80, 'Filters\n(own & seen\nproducts)', 13)
    s.box(805, 105, 105, 80, 'Rank →\nNext Card', 14, bold=True)
    s.arrow(180, 65, 230, 65)
    s.arrow(180, 225, 230, 225)
    s.arrow(400, 65, 450, 130)
    s.arrow(400, 225, 450, 160)
    s.arrow(600, 145, 640, 145)
    s.arrow(770, 145, 805, 145)
    return s


def radar():
    crit = ['Data needed\n(less = better)', 'Cold-start\nhandling', 'Personalisation',
            'Explainability', 'Implementation\neffort (low = better)', 'Compute cost\n(low = better)']
    models = [('Popularity (19)', [4, 4, 1, 4, 3, 3], '6,0', 1.4),
              ('Content-based (22)', [4, 4, 3, 5, 4, 2], '', 2.6),
              ('Collaborative (21)', [3, 2, 5, 4, 4, 3], '8,4', 1.8),
              ('Matrix Factorisation (15)', [1, 1, 5, 2, 2, 4], '2,3', 1.8)]
    s = S(820, 560)
    cx, cy, R = 330, 290, 200
    n = len(crit)
    ang = [(-90 + 360*k/n) * math.pi/180 for k in range(n)]
    for lv in range(1, 6):
        pts = ' '.join(f'{cx+R*lv/5*math.cos(a):.1f},{cy+R*lv/5*math.sin(a):.1f}' for a in ang)
        s.add(f"<polygon points='{pts}' fill='none' stroke='#999' stroke-width='0.8'/>")
        s.text(cx + 6, cy - R*lv/5 + 2, str(lv), 11, anchor='start')
    for k, a in enumerate(ang):
        s.line(cx, cy, cx + R*math.cos(a), cy + R*math.sin(a), 0.8, color='#999')
        lx, ly = cx + (R+52)*math.cos(a), cy + (R+40)*math.sin(a)
        s.text(lx, ly, crit[k], 13)
    for nm, v, dash, sw in models:
        pts = ' '.join(f'{cx+R*v[k]/5*math.cos(a):.1f},{cy+R*v[k]/5*math.sin(a):.1f}' for k, a in enumerate(ang))
        d = f" stroke-dasharray='{dash}'" if dash else ''
        s.add(f"<polygon points='{pts}' fill='none' stroke='#000' stroke-width='{sw}'{d}/>")
    ly = 220
    for nm, v, dash, sw in models:
        d = f" stroke-dasharray='{dash}'" if dash else ''
        s.add(f"<line x1='620' y1='{ly}' x2='670' y2='{ly}' stroke='#000' stroke-width='{sw}'{d}/>")
        s.text(680, ly, nm, 13, anchor='start')
        ly += 30
    return s


def vectors():
    s = S(520, 430)
    ox, oy, u = 70, 370, 70
    s.arrow(ox, oy, ox + 6*u, oy)
    s.arrow(ox, oy, ox, oy - 5*u)
    for k in range(1, 6):
        s.line(ox + k*u, oy - 4, ox + k*u, oy + 4)
        s.text(ox + k*u, oy + 20, str(k), 13)
    for k in range(1, 5):
        s.line(ox - 4, oy - k*u, ox + 4, oy - k*u)
        s.text(ox - 16, oy - k*u, str(k), 13)
    s.text(ox + 6*u - 10, oy + 40, 'Feature 1 ("shoes")', 14, anchor='end', italic=True)
    s.text(ox + 10, oy - 5*u - 10, 'Feature 2 ("running")', 14, anchor='start', italic=True)
    ax, ay = ox + 4*u, oy - 1.5*u
    bx, by = ox + 2*u, oy - 3*u
    s.arrow(ox, oy, ax, ay, sw=2.4)
    s.arrow(ox, oy, bx, by, sw=2.4)
    s.text(ax + 12, ay - 6, 'A (4, 1.5)', 15, anchor='start', bold=True)
    s.text(bx - 6, by - 14, 'B (2, 3)', 15, anchor='end', bold=True)
    a1, a2 = math.atan2(1.5, 4), math.atan2(3, 2)
    r = 85
    s.add(f"<path d='M{ox+r*math.cos(a1):.1f},{oy-r*math.sin(a1):.1f} A{r},{r} 0 0,0 "
          f"{ox+r*math.cos(a2):.1f},{oy-r*math.sin(a2):.1f}' fill='none' stroke='#000' stroke-width='1.3'/>")
    am = (a1 + a2) / 2
    s.text(ox + (r+18)*math.cos(am), oy - (r+18)*math.sin(am), 'θ ≈ 36°', 14, italic=True)
    return s


def cos_cases():
    s = S(780, 260)
    cases = [(0, 'θ = 0°', 'cos θ = 1\nsame direction'), (45, 'θ = 45°', 'cos θ = 0.71\npartly similar'),
             (90, 'θ = 90°', 'cos θ = 0\nnot similar')]
    for k, (deg, t, cap) in enumerate(cases):
        ox, oy, L = 60 + k*250, 160, 140
        s.arrow(ox, oy, ox + L, oy, sw=2.2)
        a = deg * math.pi / 180
        if deg == 0:
            s.arrow(ox, oy - 6, ox + L*0.8, oy - 6, sw=2.2)
        else:
            s.arrow(ox, oy, ox + L*math.cos(a), oy - L*math.sin(a), sw=2.2)
        s.text(ox + 70, oy - 120, t, 15, bold=True)
        s.text(ox + 70, oy + 45, cap, 14)
    return s


def heatmap():
    names = ['P1 Nike running shoes', 'P2 Study table', 'P3 Adidas sports shoes',
             'P4 Office chair', 'P5 Puma sneakers']
    m = [[1, .05, .82, .04, .64], [.05, 1, .03, .58, .02], [.82, .03, 1, .06, .71],
         [.04, .58, .06, 1, .03], [.64, .02, .71, .03, 1]]
    s = S(760, 560)
    x0, y0, c = 220, 60, 86
    for j in range(5):
        s.text(x0 + j*c + c/2, y0 - 16, f'P{j+1}', 15, bold=True)
    for i in range(5):
        s.text(x0 - 10, y0 + i*c + c/2, names[i], 14, anchor='end')
        for j in range(5):
            v = m[i][j]
            g = int(255 - v*200)
            s.box(x0 + j*c, y0 + i*c, c, c, '', fill=f'rgb({g},{g},{g})', sw=1)
            s.text(x0 + j*c + c/2, y0 + i*c + c/2, f'{v:.2f}', 15, bold=v > .5)
    for k in range(6):
        g = int(255 - k/5*200)
        s.box(x0 + k*48 + 60, 510, 48, 18, '', fill=f'rgb({g},{g},{g})', sw=0.8)
        s.text(x0 + k*48 + 84, 544, f'{k/5:.1f}', 12)
    s.text(x0 + 50, 519, 'Similarity:', 13, anchor='end', italic=True)
    return s


def cold_start():
    s = S(820, 640)
    s.oval(330, 40, 140, 28, 'Next card requested', 15, bold=True)
    s.diamond(330, 150, 240, 90, 'New user?\n(0 interactions)')
    s.box(560, 120, 200, 60, 'Popularity-based\nfeed', 14, bold=True)
    s.diamond(330, 290, 240, 90, 'Fewer than 5\ninteractions?')
    s.box(560, 260, 200, 60, 'Content-heavy\nw₁ = 0.7, w₂ = 0.3', 14)
    s.box(230, 390, 200, 60, 'Collaborative-heavy\nw₁ = 0.3, w₂ = 0.7', 14)
    s.box(230, 490, 200, 60, 'Apply filters\nand rank', 14)
    s.oval(330, 600, 100, 26, 'Show next card', 14, bold=True)
    s.arrow(330, 68, 330, 105)
    s.arrow(450, 150, 560, 150, 'Yes', 14)
    s.arrow(330, 195, 330, 245, 'No', 14, loff=(18, 0))
    s.arrow(450, 290, 560, 290, 'Yes', 14)
    s.arrow(330, 335, 330, 390, 'No', 14, loff=(18, 0))
    s.arrow(330, 450, 330, 490)
    s.line(760, 150, 790, 150)
    s.line(790, 150, 790, 520)
    s.line(660, 320, 660, 520)
    s.arrow(790, 520, 430, 520)
    s.arrow(330, 550, 330, 574)
    return s


def bar_chart():
    data = [('Random feed', .35), ('Popularity', .48), ('Content-based', .61),
            ('Collaborative', .58), ('Hybrid', .70)]
    s = S(760, 430)
    x0, y0, H, bw, gap = 90, 360, 300, 80, 50
    for k in range(0, 9):
        v = k/10
        y = y0 - v/0.8*H
        s.line(x0, y, x0 + 5*(bw+gap) + 20, y, 0.6, dash=True, color='#aaa')
        s.text(x0 - 10, y, f'{v:.1f}', 13, anchor='end')
    s.line(x0, y0, x0 + 5*(bw+gap) + 20, y0, 1.4)
    s.line(x0, y0, x0, y0 - H - 10, 1.4)
    for k, (nm, v) in enumerate(data):
        x = x0 + 30 + k*(bw+gap)
        h = v/0.8*H
        fill = '#000' if nm == 'Hybrid' else ('url(#hatch)' if k % 2 else '#bbb')
        s.add(f"<rect x='{x}' y='{y0-h}' width='{bw}' height='{h}' fill='{fill}' stroke='#000' stroke-width='1.3'/>")
        s.text(x + bw/2, y0 - h - 14, f'{v:.2f}', 15, bold=True)
        s.text(x + bw/2, y0 + 22, nm, 14)
    s.add(f"<text transform='translate(28,{y0-H/2}) rotate(-90)' {F} font-size='15' text-anchor='middle' font-style='italic'>Precision@10</text>")
    return s


def line_chart():
    xs = [0, 5, 10, 20, 30]
    series = [('Content-based', [.55, .60, .62, .63, .63], '6,4', 'square'),
              ('Collaborative', [.20, .45, .58, .66, .70], '2,3', 'tri'),
              ('Hybrid', [.48, .62, .68, .72, .74], '', 'circle')]
    s = S(760, 430)
    x0, y0, W, H = 90, 350, 500, 290
    for k in range(0, 9):
        v = k/10
        y = y0 - v/0.8*H
        s.line(x0, y, x0 + W, y, 0.6, dash=True, color='#aaa')
        s.text(x0 - 10, y, f'{v:.1f}', 13, anchor='end')
    s.line(x0, y0, x0 + W, y0, 1.4)
    s.line(x0, y0, x0, y0 - H - 10, 1.4)
    px = lambda x: x0 + x/30*W
    for x in xs:
        s.text(px(x), y0 + 20, str(x), 13)
    s.text(x0 + W/2, y0 + 48, 'Number of interactions by the user', 15, italic=True)
    s.add(f"<text transform='translate(28,{y0-H/2}) rotate(-90)' {F} font-size='15' text-anchor='middle' font-style='italic'>Precision@10</text>")
    ly = 120
    for nm, v, dash, mk in series:
        pts = ' '.join(f'{px(x):.1f},{y0 - y/0.8*H:.1f}' for x, y in zip(xs, v))
        d = f" stroke-dasharray='{dash}'" if dash else ''
        s.add(f"<polyline points='{pts}' fill='none' stroke='#000' stroke-width='2'{d}/>")
        for x, y in zip(xs, v):
            X, Y = px(x), y0 - y/0.8*H
            s.add(marker(mk, X, Y))
        s.add(f"<line x1='610' y1='{ly}' x2='650' y2='{ly}' stroke='#000' stroke-width='2'{d}/>" + marker(mk, 630, ly))
        s.text(660, ly, nm, 14, anchor='start')
        ly += 30
    return s


def marker(kind, x, y):
    if kind == 'square':
        return f"<rect x='{x-4}' y='{y-4}' width='8' height='8' fill='#fff' stroke='#000' stroke-width='1.5'/>"
    if kind == 'tri':
        return f"<polygon points='{x},{y-5} {x+5},{y+4} {x-5},{y+4}' fill='#fff' stroke='#000' stroke-width='1.5'/>"
    return f"<circle cx='{x}' cy='{y}' r='4.5' fill='#000'/>"


def roadmap():
    s = S(900, 200)
    st = [('Now', 'Hybrid prototype\n(Content + Collaborative)'), ('Next', 'Matrix factorisation\nas data grows'),
          ('Then', 'Product images\nfor similarity'), ('Later', 'A/B testing in\nthe live app')]
    for k, (t, d) in enumerate(st):
        x = 15 + k*222
        s.add(f"<polygon points='{x},50 {x+190},50 {x+212},95 {x+190},140 {x},140 {x+22},95' "
              f"fill='{'#ddd' if k == 0 else '#fff'}' stroke='#000' stroke-width='1.6'/>")
        s.text(x + 108, 72, t, 15, bold=True)
        s.text(x + 108, 108, d, 13)
    return s


def sensitivity():
    w = [1.0, .9, .8, .7, .6, .5, .4, .3, .2, .1, 0]
    few = [.60, .62, .63, .64, .63, .61, .58, .55, .52, .48, .45]
    act = [.63, .65, .67, .69, .71, .73, .74, .75, .74, .72, .70]
    s = S(760, 430)
    x0, y0, W, H = 90, 350, 500, 290
    lo, hi = .40, .80
    py = lambda v: y0 - (v - lo) / (hi - lo) * H
    px = lambda v: x0 + (1 - v) * W
    for k in range(9):
        v = lo + k * .05
        s.line(x0, py(v), x0 + W, py(v), 0.6, dash=True, color='#aaa')
        s.text(x0 - 10, py(v), f'{v:.2f}', 13, anchor='end')
    s.line(x0, y0, x0 + W, y0, 1.4)
    s.line(x0, y0, x0, y0 - H - 10, 1.4)
    for v in w:
        s.text(px(v), y0 + 20, f'{v:.1f}', 13)
    s.text(x0 + W/2, y0 + 48, 'Content weight w₁  (w₂ = 1 − w₁)', 15, italic=True)
    s.add(f"<text transform='translate(28,{y0-H/2}) rotate(-90)' {F} font-size='15' text-anchor='middle' font-style='italic'>Precision@10</text>")
    ly = 150
    for nm, v, dash, mk, best in [('1 – 4 interactions', few, '6,4', 'square', .7), ('5+ interactions', act, '', 'circle', .3)]:
        pts = ' '.join(f'{px(a):.1f},{py(b):.1f}' for a, b in zip(w, v))
        dd = f" stroke-dasharray='{dash}'" if dash else ''
        s.add(f"<polyline points='{pts}' fill='none' stroke='#000' stroke-width='2'{dd}/>")
        for a, b in zip(w, v):
            s.add(marker(mk, px(a), py(b)))
        bv = v[w.index(best)]
        s.line(px(best), py(bv) - 10, px(best), y0, 1, dash=True)
        s.text(px(best), py(bv) - 20, f'best: w₁ = {best}', 13, bold=True)
        s.add(f"<line x1='610' y1='{ly}' x2='650' y2='{ly}' stroke='#000' stroke-width='2'{dd}/>" + marker(mk, 630, ly))
        s.text(660, ly - 9, 'Users with', 14, anchor='start')
        s.text(660, ly + 9, nm, 14, anchor='start')
        ly += 50
    return s


FIGS = {
    'sensitivity': sensitivity,
    'org_chart': org_chart, 'gantt': gantt, 'architecture': architecture, 'swipe_flow': swipe_flow,
    'model_tree': model_tree, 'methodology': methodology, 'travel_flow': travel_flow,
    'hybrid_pipeline': hybrid_pipeline, 'radar': radar, 'vectors': vectors, 'cos_cases': cos_cases,
    'heatmap': heatmap, 'cold_start': cold_start, 'bar_chart': bar_chart, 'line_chart': line_chart,
    'roadmap': roadmap,
}

if __name__ == '__main__':
    import sys
    for n in (sys.argv[1:] or FIGS):
        render(n, FIGS[n]())
        print('ok', n)
