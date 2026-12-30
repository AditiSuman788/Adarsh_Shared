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


TITLE_U = 'PRE-SILICON VALIDATION OF A TSN ETHERNET SWITCH WITH AN AUTOMATED TEST FRAMEWORK'
TITLE = 'Pre-Silicon Validation of a TSN Ethernet Switch with an Automated Test Framework'

# --- title ---
set_text('PRE-SILICON VALIDATION OF AN AUTOMOTIVE', TITLE_U)
p = find_p(TITLE_U)
for r in p.getElementsByTagName('w:rPr'):
    pass

# --- 2, 3: supervisor and acknowledgement ---
set_p('I hereby submit the training seminar report',
      f'I hereby submit the training seminar report entitled **“{TITLE}”** in the Department of Electrical Engineering, '
      'Malaviya National Institute of Technology Jaipur. I have worked under the supervision of **Dr. Gagan Deep Meena**, '
      'Department of Electrical Engineering, and I declare that the work presented in this report is an authentic record '
      'of my own work carried out during my internship at GlobalFoundries from 8 June 2026 to 31 December 2026.')
for cellp in [p for p in paras() if txt(p) == 'Dr. Anil Swarnkar']:
    for t in cellp.getElementsByTagName('w:t'):
        t.firstChild.data = t.firstChild.data.replace('Anil Swarnkar', 'Gagan Deep Meena')
set_p('I would like to express my sincere gratitude to Dr. Anil Swarnkar',
      'I would like to express my sincere gratitude to **Dr. Gagan Deep Meena**, Department of Electrical Engineering, '
      'for supervising this seminar report and for his time in reviewing and evaluating my internship work. I am also '
      'thankful to the Department for allowing me to spend this semester in industry.')

# --- abstract ---
set_p('A modern car uses Ethernet',
      'A modern car uses Ethernet to connect its cameras, radars, brakes and infotainment units. Some of this traffic is '
      'safety-critical and must arrive on time, so automotive chips use **Time-Sensitive Networking (TSN)** switches. '
      'Before such a chip is made, its design is validated on pre-silicon platforms, because a bug found after '
      'manufacturing can need a new silicon spin. This report describes my internship as an Embedded Systems Intern in '
      'the networking team at GlobalFoundries, from 8 June 2026 to 31 December 2026, on the **pre-silicon validation of '
      'the TSN Ethernet switch and its DMA engine** inside an automotive microcontroller (MCU).')
set_p('At the start, every test needed',
      'At the start, no frame had yet passed through the switch on the FPGA prototype. I brought up the Gigabit Ethernet '
      'link and then built an **automated framework** in which a bare-metal C program running on the RISC-V processor '
      'of the FPGA prototype tells a Python traffic agent on a Linux PC what traffic to send or capture, and then checks '
      'the result itself. On top of this framework I wrote a **plan of more than 220 test cases** and the code for the '
      'DMA engine, Layer-2 switching (forwarding table, learning, ageing, flooding, VLAN, trap rules, forward modes, '
      'mirroring, statistics counters and registers), receive throughput, and per-stream filtering and policing (IEEE '
      '802.1Qci).')
set_p('The suite was run unattended on two FPGA',
      'The suite was run unattended on **an FPGA prototype and a hardware emulator**, and re-run on every new hardware '
      'and driver release of the IP. On the FPGA prototype 147 test cases were executed and 130 passed; on the emulator '
      '127 were executed and 115 passed. More than ten hardware issues were found, reproduced and reported to the IP '
      'vendor, and most of them were fixed in later releases. The work was handed over to the team with technical '
      'documents and a knowledge-transfer session.')

# --- 5: problem statement ---
set_p('When I joined, the Ethernet switch',
      'When I joined, the Ethernet switch and its DMA engine had just been put on the FPGA prototype, but no frame had yet '
      'been sent or received through them. The Gigabit PHY link had not been brought up, there was no way for a program '
      'on the board to exchange traffic with a PC and check the result, there was no plan for validating the switch, and '
      'there was no tracking of results. The switch was a third-party IP, so its behaviour also had to be checked against '
      'its manual and the IEEE standards, and every new release from the vendor had to be checked again.')
set_text('Run the full suite unattended on three platforms', 'Run the full suite unattended on the FPGA and the emulator, and on every new IP release')

# --- 6: remove 1.5 ---
remove_section('1.5 Organisation of the Report', 'CHAPTER 2: COMPANY AND INTERNSHIP OVERVIEW')

# --- 7, 8: team and role ---
set_p('The company was developing an automotive microcontroller',
      'The company was developing an **automotive microcontroller (MCU)** that contains many IPs: RISC-V processor cores, '
      'on-chip memories, clocks and timers, communication interfaces such as UART, SPI, I2C and CAN, a DMA controller, and '
      'an **Ethernet switch IP** with TSN support (Fig. {F:mcu}). Some of these IPs were developed inside the company and '
      'some came from outside vendors.')
set_p('The networking team was in charge of the Ethernet switch IP',
      'The **networking team** was in charge of the Ethernet switch IP: its integration into the MCU, its software driver '
      'and its validation. I worked in this team as an Embedded Systems Intern.')

# --- 9: timeline without mid-term ---
set_p('The internship lasted about seven months.',
      'The internship lasted about seven months. Fig. {F:gantt} shows the main activities, from the ramp-up and the PHY '
      'bring-up in June to the per-stream policing work and the knowledge transfer in December.')

# --- softer wording in summary / conclusion ---
set_p('A TSN switch in a car is safety-relevant',
      'A TSN switch in a car is safety-relevant: a wrong forwarding decision, a missed policing action or a lost interrupt '
      'can delay or drop a critical frame. Its behaviour should therefore be checked against the IEEE standards before the '
      'chip is made, on platforms that are as close to the final chip as possible, and the checks should be repeatable on '
      'every new release of the design. The next chapters describe how this was done.')

# --- 10: one FPGA prototype and one emulator ---
set_p('The same test suite was run on three pre-silicon platforms',
      'The same suite was run on two pre-silicon platforms (Table {T:plat}).')
del_row('FPGA prototype 2A second SoC')
for p in [p for p in paras() if txt(p) == 'FPGA prototype 1']:
    for t in p.getElementsByTagName('w:t'):
        t.firstChild.data = t.firstChild.data.replace('FPGA prototype 1', 'FPGA prototype')
del_row('FPGA prototype 278')
set_text('Main platform: MCU design on a large FPGA, real Gigabit PHYs', 'MCU design on a large FPGA, real Gigabit PHYs', exact=True)
set_text('4.5 Test Setup', '4.5 Platform Setup', exact=True)
set_p('Fig. 18 shows the test setup on the main FPGA platform.',
      'Fig. {F:platform} shows the platform setup. The FPGA board carries the RISC-V processor that runs the C test '
      'program, the memory for frame buffers and queues, two UARTs (one for the console log, one for commands), the DMA '
      'engine, the switch IP with its ports, and a Gigabit PHY (TI DP83865) on the Ethernet daughter board. A Linux PC is '
      'connected by a UART cable and by Ethernet at 1 Gb/s. On the PC, a Python agent uses pyserial for the UART, Scapy to '
      'build and send frames, and tshark to capture them; the Linux kernel pktgen generates high-rate traffic and '
      'Wireshark is used for inspection.')
set_text('Two FPGA prototypes, a hardware emulator, a shared FPGA run queue', 'An FPGA prototype, a hardware emulator, a shared FPGA run queue for unattended runs', exact=True)
set_text('Pass / Fail / Blocked / Not run on each FPGA platform', 'Pass / Fail / Blocked / Not run on the FPGA, the emulator and silicon', exact=True)
remove_section('6.9 Phase 7: Multi-Platform Validation and Emulator Bring-up', '6.10 Phase 8: Per-Stream Filtering and Policing (802.1Qci)')
set_text('6.10 Phase 8: Per-Stream Filtering and Policing (802.1Qci)', '6.9 Phase 7: Per-Stream Filtering and Policing (802.1Qci)', exact=True)
set_text('6.11 Documentation and Knowledge Transfer', '6.10 Documentation and Knowledge Transfer', exact=True)
del_row('7Multiple platforms')
r8 = [r for r in body.getElementsByTagName('w:tr') if txt(r).startswith('8Stream policing')][0]
r8.getElementsByTagName('w:t')[0].firstChild.data = '7'
remove_section('7.3 Case Study: The Missing Receive Interrupt', 'CHAPTER 8: LEARNING OUTCOMES')
set_p('Interrupts can be level-triggered',
      'Interrupts can be **level-triggered** (the controller sees the line while it is high) or **edge-triggered** (the '
      'controller latches the rising edge). A level-triggered controller can miss a very short pulse.')
set_p('Working with three pre-silicon platforms', 'Working with an FPGA prototype and a hardware emulator.')
set_p('Validation on three pre-silicon platforms',
      'Validation on **an FPGA prototype and a hardware emulator** and across **three hardware and three driver releases**, '
      'with 130 test cases passing on the FPGA and 115 on the emulator.')
set_p('Back to the question at the start',
      'The switch was validated before the chip exists by checking every step of the frame path, automatically, on both '
      'platforms and on every release. Beyond the technical work, the internship taught me how a real validation team '
      'works, and gave me a strong foundation for a career in embedded systems and hardware validation.')

# --- 11: remove 5.5 ---
remove_section('5.5 Development Workflow', 'CHAPTER 6: WORK DONE: IMPLEMENTED SYSTEM')

# --- 12, 13: phases ---
set_p('The work was organised in nine phases',
      'The work can be categorised into eight phases (Fig. {F:phases}). Each phase builds on the one before it: later '
      'work reuses the framework and the DMA path.')

# --- 14: PHY ---
set_p('Before any traffic test, the Ethernet link must be up.',
      'Before any traffic can flow, the Ethernet link must be up. The Gigabit PHY on the FPGA daughter board is configured '
      'through the MDIO bus. I brought up the link and wrote checks that probe the PHY, reset it, run auto-negotiation '
      'with the PC, detect a link-down event, report the negotiated speed and duplex, and check read and write access to '
      'its registers. These checks run before every traffic test, so that a cable or PHY problem is never mistaken for a '
      'switch bug.')

# --- 15: protocol paragraph without the mid-term sentence ---
set_p('Two details make the protocol reliable.',
      'Two details make the protocol reliable. **Synchronisation:** the capture starts before the board transmits and '
      'stays open for a short settle time after it, so no frame is missed. **Timeouts:** every wait has a bound; if the PC '
      'does not reply, the test fails with a timeout reason instead of hanging the whole run. Table {T:before} compares '
      'working without and with the framework.')
sub_text('TABLE 10 : Testing before and after the framework', 'Testing before and after the framework', 'Working without and with the framework')
set_text('Before: manual', 'Without the framework', exact=True)
set_text('After: automated', 'With the framework', exact=True)
set_p('The DMA tests cover both directions',
      'The DMA tests cover both directions and the queue mechanics, including all eight traffic classes, halt and '
      'recovery, and queue limits (Table {T:dma}).')

# --- 16: remove the regression figure ---
remove_figure('_F_regression')
set_p('With more than a hundred tests',
      'With more than a hundred tests, running them by hand was no longer possible. The suite was made to run unattended '
      'through a shared FPGA run queue: the test image is built, queued on a shared FPGA board, run with the PC agent, and '
      'the UART log with a pass or fail line per test is collected. One shared PC script works for every board host. A full '
      'regression could now be started with one command and checked the next morning.')

# --- results without the mid-term comparison and without a second FPGA ---
remove_figure('_F_progress_chart')
set_p('Most failures are caused by confirmed hardware issues',
      'Most failures are caused by confirmed hardware issues (Section 7.2), not by test bugs: a failing test stays in the '
      'suite as evidence until the vendor fixes the issue. A further group of tests was **blocked** by a known link-speed '
      'limit of the FPGA board, and the policing and benchmark tests were still being coded at the end of the internship.')
for t in body.getElementsByTagName('w:t'):
    if t.firstChild and 'The nine work phases' in t.firstChild.data:
        t.firstChild.data = t.firstChild.data.replace('The nine work phases', 'The eight work phases')
replace_image('_F_gantt', 'gantt')
replace_image('_F_phases', 'phases')
replace_image('_F_results_chart', 'results_chart')

# --- 1: move the candidate declaration to the end, out of the contents list ---
start = heading_el('CANDIDATE DECLARATION')
stop = heading_el('ACKNOWLEDGEMENTS')
moving = []
el = start
while el is not stop:
    nxt = el.nextSibling
    moving.append(el)
    el = nxt
sect = [k for k in body.childNodes if k.nodeType == 1 and k.tagName == 'w:sectPr'][-1]
for el in moving:
    body.removeChild(el)
    body.insertBefore(el, sect)
start.getElementsByTagName('w:pStyle')[0].setAttribute('w:val', 'FrontTitle')
ppr = start.getElementsByTagName('w:pPr')[0]
if not ppr.getElementsByTagName('w:pageBreakBefore'):
    ppr.appendChild(frag('<w:pageBreakBefore/>')[0])



# --- renumber SEQ fields, refresh REF results, rebuild the contents lists ---
def style(p):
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
