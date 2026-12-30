"""Patch the user-edited report in place (keeps the user's own edits)."""
import os
import re
import sys
import zipfile
from xml.dom import minidom

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docxlib import rich, field, png_size  # noqa: E402

SRC = sys.argv[1]
DST = sys.argv[2]
PNG = os.path.expanduser('~/Adarsh_Shared/Adarsh_SemWaiver/report_build/png')

z = zipfile.ZipFile(SRC)
files = {n: z.read(n) for n in z.namelist()}
dom = minidom.parseString(files['word/document.xml'])
root = dom.documentElement
NSDECL = ' '.join(f'{a.name}="{a.value}"' for a in root.attributes.values() if a.name.startswith('xmlns'))
body = dom.getElementsByTagName('w:body')[0]


def txt(e):
    return ''.join(t.firstChild.data if t.firstChild else '' for t in e.getElementsByTagName('w:t'))


def rr(t):
    out = ''
    for k, part in enumerate(re.split(r'\{([TF]):(\w+)\}', t)):
        if k % 3 == 0:
            out += rich(part)
        elif k % 3 == 1:
            kind = part
        else:
            out += field(f'REF _{kind}_{part} \\h', '?')
    return out


def frag(xml):
    d = minidom.parseString(f'<w:root {NSDECL}>{xml}</w:root>')
    return [dom.importNode(n, True) for n in d.documentElement.childNodes]


def paras():
    return body.getElementsByTagName('w:p')


def find_p(anchor, exact=False):
    hits = [p for p in paras() if (txt(p) == anchor if exact else txt(p).startswith(anchor))]
    if exact and not hits:
        hits = [p for p in paras() if txt(p).startswith(anchor) and not p.getElementsByTagName('w:hyperlink')]
    assert len(hits) == 1, (anchor, len(hits))
    return hits[0]


def set_p(anchor, new, exact=False):
    p = find_p(anchor, exact)
    starts = [b for b in p.getElementsByTagName('w:bookmarkStart')]
    ends = [b for b in p.getElementsByTagName('w:bookmarkEnd')]
    for c in list(p.childNodes):
        if not (c.nodeType == 1 and c.tagName == 'w:pPr'):
            p.removeChild(c)
    for bk in starts:
        p.appendChild(bk)
    for n in frag(rr(new)):
        p.appendChild(n)
    for bk in ends:
        p.appendChild(bk)


def set_text(anchor, new, exact=False):
    """Replace the text but keep the formatting of the first run."""
    p = find_p(anchor, exact)
    ts = [t for t in p.getElementsByTagName('w:t')]
    ts[0].firstChild.data = new
    ts[0].setAttribute('xml:space', 'preserve')
    for t in ts[1:]:
        t.firstChild.data = ''


def sub_text(anchor, old, new):
    p = find_p(anchor)
    for t in p.getElementsByTagName('w:t'):
        if t.firstChild and old in t.firstChild.data:
            t.firstChild.data = t.firstChild.data.replace(old, new)
            return
    raise AssertionError((anchor, old))


def del_p(anchor, exact=False):
    p = find_p(anchor, exact)
    p.parentNode.removeChild(p)


def del_row(anchor):
    rows = [r for r in body.getElementsByTagName('w:tr') if txt(r).startswith(anchor)]
    assert len(rows) == 1, (anchor, len(rows))
    rows[0].parentNode.removeChild(rows[0])


def top(pred):
    return [k for k in body.childNodes if k.nodeType == 1 and pred(k)]


def heading_el(text):
    hs = top(lambda k: k.tagName == 'w:p' and txt(k) == text)
    assert len(hs) == 1, text
    return hs[0]


def remove_section(head_text, until_text):
    """Remove a heading and everything up to (not including) the next element whose text is until_text."""
    el = heading_el(head_text)
    while el is not None and not (el.nodeType == 1 and txt(el) == until_text):
        nxt = el.nextSibling
        body.removeChild(el)
        el = nxt


def remove_figure(bm):
    caps = [p for p in paras() if any(b.getAttribute('w:name') == bm for b in p.getElementsByTagName('w:bookmarkStart'))]
    assert len(caps) == 1, bm
    cap = caps[0]
    img = cap.previousSibling
    while img.nodeType != 1:
        img = img.previousSibling
    assert img.getElementsByTagName('w:drawing'), bm
    body.removeChild(img)
    body.removeChild(cap)


def replace_image(bm, name):
    caps = [p for p in paras() if any(b.getAttribute('w:name') == bm for b in p.getElementsByTagName('w:bookmarkStart'))]
    img = caps[0].previousSibling
    while img.nodeType != 1:
        img = img.previousSibling
    blip = img.getElementsByTagName('a:blip')[0]
    rid = blip.getAttribute('r:embed')
    rels = files['word/_rels/document.xml.rels'].decode()
    target = re.search(rf'Id="{rid}"[^>]*Target="([^"]+)"', rels) or re.search(rf'Target="([^"]+)"[^>]*Id="{rid}"', rels)
    files['word/' + target.group(1)] = open(f'{PNG}/{name}.png', 'rb').read()
    w, h = png_size(f'{PNG}/{name}.png')
    ext = img.getElementsByTagName('wp:extent')[0]
    cx = int(ext.getAttribute('cx'))
    cy = str(int(cx * h / w))
    ext.setAttribute('cy', cy)
    img.getElementsByTagName('a:ext')[0].setAttribute('cy', cy)


def drop_fig_ref(anchor, bm):
    """Remove ' (Fig. <REF bm>)' from a paragraph without touching the rest of its text."""
    p = find_p(anchor)
    x = p.toxml()
    m = re.search(r'(<w:t[^>]*>[^<]*?) \(Fig\. (</w:t>)', x)
    begin = x.find('<w:fldChar w:fldCharType="begin"/>', m.end())
    assert f'REF {bm}' in x[begin:begin + 400]
    endpos = x.find('<w:fldChar w:fldCharType="end"/>', begin)
    run_start = x.rfind('<w:r>', 0, begin) if x.rfind('<w:r>', 0, begin) > x.rfind('<w:r ', 0, begin) else x.rfind('<w:r ', 0, begin)
    run_end = x.find('</w:r>', endpos) + len('</w:r>')
    after = x[run_end:]
    after = re.sub(r'(<w:t[^>]*>)\)', r'\1', after, count=1)
    new = x[:m.start()] + m.group(1) + m.group(2) + x[m.end():run_start] + after
    new = new.replace(x[m.end():run_start], x[m.end():run_start])
    n = frag(new)[0]
    p.parentNode.replaceChild(n, p)


def style(p):
    st = p.getElementsByTagName('w:pStyle')
    return st[0].getAttribute('w:val') if st else ''


# ===== round 2 edits =====
# 2. remove the failures paragraph
del_p('Most failures are caused by confirmed hardware issues')

# 3. remove the 3rd and the last challenge rows
del_row('The IP changed during the project')
del_row('Board limits on some link speeds')

# 5. references: keep 1, 6, 7, 9, 10 and renumber
refs = [p for p in paras() if re.match(r'\[\d+\]', txt(p))]
keep = {1: 1, 6: 2, 7: 3, 9: 4, 10: 5}
for p in refs:
    k = int(re.match(r'\[(\d+)\]', txt(p)).group(1))
    if k not in keep:
        p.parentNode.removeChild(p)
        continue
    for t in p.getElementsByTagName('w:t'):
        if t.firstChild and t.firstChild.data.startswith(f'[{k}]'):
            t.firstChild.data = t.firstChild.data.replace(f'[{k}]', f'[{keep[k]}]', 1)
            break
for t in body.getElementsByTagName('w:t'):
    if t.firstChild and '[1]–[5]' in t.firstChild.data:
        t.firstChild.data = t.firstChild.data.replace('[1]–[5]', '[1]')
    if t.firstChild and 'MEF 10.3 [6]' in t.firstChild.data:
        t.firstChild.data = t.firstChild.data.replace('MEF 10.3 [6]', 'MEF 10.3 [2]')

# 4. move the appendices to the very end, out of the contents and the list of tables
sect = [k for k in body.childNodes if k.nodeType == 1 and k.tagName == 'w:sectPr'][-1]
start = heading_el('APPENDIX A: COMMAND PROTOCOL')
stop = heading_el('CANDIDATE DECLARATION')
moving = []
el = start
while el is not stop:
    nxt = el.nextSibling
    moving.append(el)
    el = nxt
for el in moving:
    body.removeChild(el)
    body.insertBefore(el, sect)
for h, letter in (('APPENDIX A: COMMAND PROTOCOL', 'A'), ('APPENDIX B: EXAMPLE TEST CASE', 'B')):
    hp = heading_el(h)
    hp.getElementsByTagName('w:pStyle')[0].setAttribute('w:val', 'FrontTitle')
    ppr = hp.getElementsByTagName('w:pPr')[0]
    if not ppr.getElementsByTagName('w:pageBreakBefore'):
        ppr.appendChild(frag('<w:pageBreakBefore/>')[0])
# appendix table captions: plain "TABLE A1" instead of a SEQ field
for cap_text, label in (('Messages of the PC–FPGA command protocol', 'A1'), ('Example test-plan row', 'B1')):
    caps = [p for p in paras() if txt(p).endswith(cap_text) and txt(p).startswith('TABLE') and style(p) == 'TableCaption'] if False else \
           [p for p in paras() if txt(p).startswith('TABLE') and txt(p).endswith(' : ' + cap_text) and not p.getElementsByTagName('w:hyperlink')]
    assert len(caps) == 1, cap_text
    p = caps[0]
    pstyle = p.getElementsByTagName('w:pPr')[0]
    ps = pstyle.getElementsByTagName('w:pStyle')
    if ps:
        ps[0].setAttribute('w:val', 'Caption')
    for c in list(p.childNodes):
        if not (c.nodeType == 1 and c.tagName == 'w:pPr'):
            p.removeChild(c)
    for n in frag(f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">TABLE {label} : {cap_text}</w:t></w:r>'):
        p.appendChild(n)

# --- renumber SEQ fields, refresh REF results, rebuild the contents lists ---
def style(p):  # noqa
    st = p.getElementsByTagName('w:pStyle')
    return st[0].getAttribute('w:val') if st else ''


def fields(p):
    """Yield (instr, [result w:t nodes]) for simple fields in a paragraph."""
    out, depth, instr, res, state = [], 0, '', [], None
    for r in p.getElementsByTagName('w:r'):
        for c in r.childNodes:
            if c.nodeType != 1:
                continue
            if c.tagName == 'w:fldChar':
                t = c.getAttribute('w:fldCharType')
                if t == 'begin':
                    instr, res, state = '', [], 'instr'
                elif t == 'separate':
                    state = 'res'
                elif t == 'end':
                    out.append((instr.strip(), res))
                    state = None
            elif c.tagName == 'w:instrText' and state == 'instr':
                instr += c.firstChild.data if c.firstChild else ''
            elif c.tagName == 'w:t' and state == 'res':
                res.append(c)
    return out


def set_res(res, val):
    if res:
        res[0].firstChild.data = val
        for t in res[1:]:
            t.firstChild.data = ''


num = {}
cnt = {'Figure': 0, 'Table': 0}
for p in paras():
    if style(p) in ('TableofFigures', 'TOC1', 'TOC2', 'TOC3'):
        continue
    for instr, res in fields(p):
        m = re.match(r'SEQ (Figure|Table)', instr)
        if m:
            cnt[m.group(1)] += 1
            set_res(res, str(cnt[m.group(1)]))
            for b in p.getElementsByTagName('w:bookmarkStart'):
                if b.getAttribute('w:name')[:3] in ('_F_', '_T_'):
                    num[b.getAttribute('w:name')] = str(cnt[m.group(1)])
for p in paras():
    for instr, res in fields(p):
        m = re.match(r'REF (_[FT]_\w+)', instr)
        if m:
            assert m.group(1) in num, m.group(1)
            set_res(res, num[m.group(1)])

marks = {}
for p in paras():
    for b in p.getElementsByTagName('w:bookmarkStart'):
        marks[b.getAttribute('w:name')] = p
for p in list(paras()):
    if style(p) not in ('TableofFigures', 'TOC1', 'TOC2', 'TOC3'):
        continue
    hl = p.getElementsByTagName('w:hyperlink')
    if not hl:
        continue
    target = marks.get(hl[0].getAttribute('w:anchor'))
    if target is None or style(target) == 'FrontTitle' or txt(target) == 'CANDIDATE DECLARATION':
        p.parentNode.removeChild(p)
        continue
    before = []
    for r in hl[0].getElementsByTagName('w:r'):
        if r.getElementsByTagName('w:fldChar'):
            break
        before += r.getElementsByTagName('w:t')
    if before:
        before[0].firstChild.data = txt(target)
        for t in before[1:]:
            t.firstChild.data = ''

st = files['word/settings.xml'].decode()
if '<w:updateFields' not in st:
    m = re.search(r'<w:(hdrShapeDefaults|footnotePr|endnotePr|compat)\b', st)
    st = st[:m.start()] + '<w:updateFields w:val="true"/>' + st[m.start():]
    files['word/settings.xml'] = st.encode()

files['word/document.xml'] = dom.toxml(encoding='UTF-8')

with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as out:
    for n in z.namelist():
        out.writestr(n, files[n])
print('patched', DST)
