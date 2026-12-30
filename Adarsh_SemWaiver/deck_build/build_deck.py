from t1_style import *

P = Presentation('End-Term Internship Presentation', 'Calibri', 'Calibri')
n = 0
def new(bg='FFFFFF'):
    global n; n += 1; return P.add_slide(bg), n

ORANGE = 'C55A11'

def box(s, x, y, w, h, lines, fill='FFFFFF', line=NAVY, size=16, color=None, sub_color=None, margin=0.05, align='ctr'):
    c1 = color or ('FFFFFF' if fill in (NAVY, BLUE) else NAVY)
    c2 = sub_color or ('FFFFFF' if fill in (NAVY, BLUE) else TXT)
    ps = [para(run(t, size if k == 0 else size - 2, k == 0, color=c1 if k == 0 else c2), align=align, space_after=0) for k, t in enumerate(lines)]
    s.text(x, y, w, h, ps, fill=fill, line=line, anchor='ctr', margin=margin)

def arrow(s, pts, color=NAVY, width=2.0, both=False):
    s.connector(pts, color=color, width=width, start_head='triangle' if both else None)

def chev(s, x, y, w, h, lines, k, sizes=(16, 14)):
    dark = k % 2 == 0
    s.rect(x, y, w, h, NAVY if dark else LIGHT, shape='chevron' if k else 'homePlate')
    ps = [para(run(t, sizes[0] if j == 0 else sizes[1], j == 0, color=('FFFFFF' if dark else (NAVY if j == 0 else TXT))), align='ctr', space_after=0) for j, t in enumerate(lines) if t]
    inset = 0.15 if k == 0 else h * 0.5
    s.text(x + inset, y, w - inset - h * 0.4, h, ps, anchor='ctr', margin=0.02)

def callout(s, y, h, label, textv, size=16):
    s.rect(0.7, y, 11.9, h, TINT, line=MID); s.rect(0.7, y, 0.12, h, NAVY)
    s.text(1.0, y, 11.5, h, para([run(label + ':  ', size, True, color=NAVY), run(textv, size, color=TXT)]), anchor='ctr')

def card(s, x, y, w, h, title, body, tsize=17, bsize=14):
    s.rect(x, y, w, h, 'FFFFFF', line=MID); s.rect(x, y, w, 0.07, BLUE)
    s.text(x + 0.12, y + 0.1, w - 0.24, 0.5, para(run(title, tsize, True, color=NAVY)), anchor='ctr')
    if isinstance(body, list): s.text(x + 0.12, y + 0.6, w - 0.24, h - 0.65, bullets(body, bsize, gap=4))
    else: s.text(x + 0.12, y + 0.6, w - 0.24, h - 0.65, para(run(body, bsize, color=TXT)))

# 1 Cover
s, i = new()
s.rect(0, 0, 13.333, 0.12, NAVY); s.rect(0, 4.55, 13.333, 2.95, TINT); s.rect(0, 4.55, 13.333, 0.04, MID)
logos(s, y=0.45, h=0.9, right=12.9)
s.text(0.8, 1.6, 11.7, 2.4, [para(run('Pre-Silicon Validation of an Automotive', 38, True, color=NAVY)),
                             para(run('TSN Ethernet Switch with an Automated Test Framework', 34, True, color=NAVY))], anchor='b')
s.rect(0.8, 4.1, 1.6, 0.06, BLUE)
s.text(0.8, 4.8, 11.7, 2.2, [para(run('Internship Project Presentation  |  End-Term Evaluation', 22, color=BLUE), space_after=10),
                             para(run('Adarsh Kumar Malviya  |  2023UEE1046', 20, True, color=TXT), space_after=4),
                             para(run('Malaviya National Institute of Technology, Jaipur', 18, color=MUTED), space_after=4),
                             para(run('Internship at GlobalFoundries  |  8 June 2026 to 31 December 2026', 18, color=MUTED))])

# 2 Contents
s, i = new(); header(s, 'Contents', i)
items = ['Aim of the internship', 'Background: Ethernet, TSN and pre-silicon validation', 'Problem statement and objectives', 'Platform setup',
         'Automated test framework', 'DMA engine validation', 'Switch validation along the frame path', 'Throughput and advanced TSN',
         'Results', 'Learnings and the way forward']
half = (len(items) + 1) // 2
for col, x in ((items[:half], 0.8), (items[half:], 6.9)):
    s.text(x, 1.5, 5.9, 5.2, [para([run(f'{items.index(t)+1:02d}   ', 22, True, color=BLUE), run(t, 21, color=TXT)], space_after=16) for t in col])

# 3 Aim of the internship
s, i = new(); header(s, 'Aim of the internship', i)
s.rect(0.6, 1.35, 6.3, 5.55, TINT, line=NAVY, line_w=1.5)
s.text(0.75, 1.4, 6.0, 0.45, para(run('Automotive MCU: many IPs on one chip', 16, True, color=NAVY)))
ips = ['RISC-V cores', 'SRAM / MRAM', 'Clocks, timers', 'UART', 'SPI', 'I2C', 'GPIO', 'CAN / CAN-FD', 'PWM, ADC', 'DMA', 'Watchdog', 'Security']
for k, t in enumerate(ips):
    x = 0.85 + (k % 3) * 1.98; y = 1.95 + (k // 3) * 0.72
    box(s, x, y, 1.85, 0.6, [t], fill='FFFFFF', line=MID, size=15)
box(s, 0.85, 4.95, 5.81, 0.85, ['Ethernet Switch IP (TSN) + DMA', 'owned by the networking team'], fill=BLUE, line=NAVY, size=18)
s.text(0.85, 5.95, 5.81, 0.85, para([run('My work:  ', 15, True, color=NAVY), run('validate this IP before the chip is made', 15, color=TXT)], align='ctr'), fill='FFFFFF', line=BLUE, anchor='ctr')
aims = (('The project', 'The company was developing an automotive microcontroller (MCU) with many IPs, one of them an Ethernet switch.'),
        ('Third-party IPs', 'Many IPs come from outside vendors. Each must be proven inside the full chip, with its driver, before silicon.'),
        ('My team', 'The networking team owned the Ethernet switch: integration into the MCU, the driver and the validation.'),
        ('My aim', 'Validate the switch and its DMA engine before silicon: test plan, test automation, test runs and issue reports.'))
for k, (t, d) in enumerate(aims):
    y = 1.35 + k * 1.4
    s.rect(7.2, y, 0.1, 1.25, BLUE)
    s.text(7.45, y, 5.3, 0.45, para(run(t, 18, True, color=NAVY)), anchor='ctr')
    s.text(7.45, y + 0.42, 5.3, 0.85, para(run(d, 15, color=TXT)))

# 4 Introduction
s, i = new(); header(s, 'Introduction: Ethernet and the switch', i)
layers = ['7  Application', '6  Presentation', '5  Session', '4  Transport', '3  Network', '2  Data Link', '1  Physical']
s.text(0.7, 1.35, 3.6, 0.45, para(run('OSI model', 18, True, color=NAVY)))
for k, name in enumerate(layers):
    y = 1.85 + k * 0.62
    hot = k >= 5
    s.text(0.7, y, 3.6, 0.56, para(run(name, 16, hot, color='FFFFFF' if hot else TXT)), fill=BLUE if hot else GREY, anchor='ctr', margin=0.15)
s.text(0.7, 6.25, 3.6, 0.7, para(run('This work lives in layers 1 and 2: PHY and Ethernet switch.', 14, italic=True, color=MUTED)))
blocks = (('Ethernet switch', 'Receives a frame on one port, looks up the destination MAC address in its forwarding table and sends it out of the right port. Unknown destinations are flooded to all ports.'),
          ('DMA engine', 'The link between the switch and the on-chip processor. Received frames are written into memory (ingress). Frames built by software are transmitted (egress).'),
          ('PHY', 'The chip that puts the bits on the copper wire. The switch configures it over the MDIO management bus.'))
for k, (t, d) in enumerate(blocks):
    y = 1.4 + k * 1.85
    s.rect(4.8, y, 0.1, 1.6, BLUE)
    s.text(5.05, y, 7.8, 0.5, para(run(t, 20, True, color=NAVY)), anchor='ctr')
    s.text(5.05, y + 0.5, 7.8, 1.15, para(run(d, 16, color=TXT)))

# 5 Why cars need TSN
s, i = new(); header(s, 'Why cars need Time-Sensitive Networking (TSN)', i)
pts = (('Cars move to Ethernet', 'Cameras, radar, brakes, steering and infotainment need more bandwidth than CAN gives.'),
       ('Normal Ethernet is best effort', 'A brake command can wait behind a large video frame. That is not safe.'),
       ('TSN fixes this', 'A set of IEEE 802.1 standards that give Ethernet guaranteed, predictable latency.'))
for k, (t, d) in enumerate(pts):
    y = 1.4 + k * 1.55
    s.rect(0.7, y, 0.1, 1.35, BLUE)
    s.text(0.95, y, 4.7, 0.5, para(run(t, 18, True, color=NAVY)), anchor='ctr')
    s.text(0.95, y + 0.5, 4.7, 0.9, para(run(d, 15, color=TXT)))
rows = [['Standard', 'What it does'],
        ['802.1Q (VLAN)', 'virtual networks and priorities'],
        ['802.1Qci', 'per-stream filtering and policing'],
        ['802.1Qav', 'credit-based shaper: limits bandwidth'],
        ['802.1Qbv', 'time-aware shaper: queues open on a schedule'],
        ['802.1CB', 'frame sent on two paths for safety'],
        ['802.1Qbu', 'urgent frame interrupts a long frame']]
s.table(6.0, 1.4, 6.6, rows, [2.0, 4.6], row_h=0.58, header_fill=NAVY, band_fill=LIGHT, size=15)
s.rect(0.7, 6.15, 11.9, 0.8, TINT, line=MID); s.rect(0.7, 6.15, 0.12, 0.8, NAVY)
s.text(1.0, 6.15, 11.5, 0.8, para([run('The switch I validated:  ', 16, True, color=NAVY), run('a 1 Gb/s TSN switch inside the automotive MCU, with a CAN gateway and two DMA ports to the processor.', 16, color=TXT)]), anchor='ctr')

# 6 Why validate before silicon
s, i = new(); header(s, 'Why validate before silicon', i)
stages = (('RTL design', 'hardware as code'), ('FPGA prototype', 'real traffic'), ('Emulator', 'full chip'), ('Silicon', 'final chip'))
for k, (t, d) in enumerate(stages):
    x = 0.6 + k * 3.1
    hot = k in (1, 2)
    s.rect(x, 1.45, 3.0, 1.15, NAVY if hot else LIGHT, shape='chevron' if k else 'homePlate')
    inset = 0.15 if k == 0 else 0.6
    s.text(x + inset, 1.45, 3.0 - inset - 0.45, 1.15, [para(run(t, 19, True, color='FFFFFF' if hot else NAVY), align='ctr', space_after=0),
                              para(run(d, 15, color='FFFFFF' if hot else TXT), align='ctr', space_after=0)], anchor='ctr', margin=0.02)
s.rect(3.9, 2.75, 5.85, 0.05, BLUE)
s.text(3.9, 2.82, 5.85, 0.4, para(run('my tests ran here', 15, True, italic=True, color=BLUE), align='ctr'))
s.text(0.7, 3.4, 5.6, 0.55, para(run('Why test before silicon', 19, True, color='FFFFFF')), fill=NAVY, anchor='ctr', margin=0.2)
s.text(0.7, 3.95, 5.6, 1.9, bullets(['Making a chip: months, high cost', 'Late bug: new silicon spin', 'Same tests reused on silicon'], 19, gap=10), fill=GREY, margin=0.25)
for k, (t, its) in enumerate((('FPGA prototype', ['Fast', 'Real Ethernet cables']), ('Emulator', ['Exact full chip', 'Slow']))):
    x = 6.7 + k * 3.0
    s.text(x, 3.4, 2.85, 0.55, para(run(t, 19, True, color='FFFFFF'), align='ctr'), fill=BLUE, anchor='ctr', margin=0.1)
    s.text(x, 3.95, 2.85, 1.9, bullets(its, 19, gap=10), fill=GREY, margin=0.25)
s.rect(0.7, 6.1, 11.9, 0.8, TINT, line=MID); s.rect(0.7, 6.1, 0.12, 0.8, NAVY)
s.text(1.0, 6.1, 11.5, 0.8, para([run('Bug before silicon', 18, True, color=NAVY), run('  →  a bug report        ', 18, color=TXT),
                                  run('Bug after silicon', 18, True, color=NAVY), run('  →  a new chip', 18, color=TXT)], align='ctr'), anchor='ctr')

# 7 Problem statement and objectives
s, i = new(); header(s, 'Problem statement and objectives', i)
s.rect(0.7, 1.35, 11.9, 1.5, TINT, line=MID); s.rect(0.7, 1.35, 0.12, 1.5, NAVY)
s.text(1.0, 1.4, 11.4, 0.45, para(run('Problem', 18, True, color=NAVY)), anchor='ctr')
s.text(1.0, 1.8, 11.4, 1.05, para(run('The switch and DMA engine ran on the FPGA, but every test needed a person to send traffic from a PC, read the console and judge the result by hand. There was no test plan, no automation and no results tracking. The IP came from a third party, so it had to be checked against its manual and the IEEE standards.', 16, color=TXT)))
s.text(0.7, 3.0, 11.9, 0.45, para(run('Objectives', 18, True, color=NAVY)))
objs = (('Bring up the link', 'Gigabit PHY over MDIO, auto-negotiation with the PC'),
        ('Write the test plan', 'every feature as a test case with a pass criterion'),
        ('Build the framework', 'FPGA test asks the PC to send or capture traffic'),
        ('Validate', 'DMA engine, Layer-2 switch, then advanced TSN'),
        ('Scale', 'unattended runs on three platforms and every release'),
        ('Report', 'issues to the vendor, results and documents for the team'))
for k, (t, d) in enumerate(objs):
    x = 0.7 + k * 2.0
    s.rect(x, 3.5, 1.9, 3.4, 'FFFFFF', line=MID); s.rect(x, 3.5, 1.9, 0.08, BLUE)
    s.text(x, 3.65, 1.9, 0.65, para(run(f'0{k+1}', 26, True, color=BLUE), align='ctr'), anchor='ctr')
    s.text(x + 0.08, 4.3, 1.74, 0.85, para(run(t, 16, True, color=NAVY), align='ctr'), anchor='ctr')
    s.text(x + 0.08, 5.15, 1.74, 1.7, para(run(d, 14, color=TXT), align='ctr'))

# 8 Platform overview (same as mid-term deck)
s, i = new(); header(s, 'Platform setup', i)
def pbox(x, y, w, h, lines, fill='FFFFFF', line=NAVY, size=16): box(s, x, y, w, h, lines, fill=fill, line=line, size=size)
def vline(x, y0, y1, c=NAVY): s.rect(x, min(y0, y1), 0.05, abs(y1 - y0), c)
def hline(x0, x1, y, c=NAVY): s.rect(min(x0, x1), y, abs(x1 - x0), 0.05, c)
s.rect(0.7, 1.4, 7.4, 5.25, TINT, line=NAVY, line_w=1.5)
s.text(0.85, 1.45, 4, 0.4, para(run('FPGA prototyping board', 14, True, color=NAVY)))
pbox(1.0, 1.95, 2.1, 1.1, ['RISC-V processor', 'runs the C test program'])
pbox(3.25, 1.95, 2.1, 1.1, ['Memory', 'frame buffers and queue entries'])
pbox(5.5, 1.95, 2.3, 1.1, ['UART', 'console and test commands'], fill=GREY, line=MID)
vline(2.05, 3.05, 3.45); vline(4.3, 3.05, 3.45); vline(6.65, 3.05, 3.45)
hline(1.0, 7.8, 3.45); s.text(6.0, 3.5, 1.8, 0.35, para(run('system bus', 13, italic=True, color=MUTED), align='r'))
vline(4.3, 3.5, 3.9)
pbox(2.85, 3.9, 2.9, 0.9, ['DMA engine', 'ingress and egress queues'], fill=LIGHT)
vline(4.3, 4.8, 5.05)
pbox(1.0, 5.05, 6.8, 0.8, ['TSN Ethernet switch IP', 'forwarding table, VLAN, trap, policing, CPU port'], fill=MID)
for k in range(4):
    pbox(1.1 + k * 0.95, 5.95, 0.85, 0.5, [f'Port {k}'], fill='FFFFFF', line=MID, size=13)
pbox(5.2, 5.95, 2.6, 0.5, ['Gigabit PHY (DP83865)'], fill='FFFFFF', line=MID, size=13)
s.rect(9.4, 1.4, 3.2, 5.25, GREY, line=NAVY, line_w=1.5)
s.text(9.55, 1.45, 3, 0.4, para(run('Linux PC', 14, True, color=NAVY)))
pbox(9.55, 1.95, 2.9, 1.1, ['Python test agent', 'pyserial, Scapy, tshark'])
pbox(9.55, 3.25, 2.9, 1.0, ['pktgen', 'kernel traffic generator'])
pbox(9.55, 4.45, 2.9, 1.0, ['Wireshark', 'capture and inspection'])
pbox(9.55, 5.95, 1.35, 0.5, ['USB-UART'], line=MID, size=13)
pbox(11.1, 5.95, 1.35, 0.5, ['NIC'], line=MID, size=13)
hline(7.8, 9.4, 2.5, BLUE); s.text(7.8, 2.05, 1.6, 0.4, para(run('UART cable', 13, True, color=BLUE), align='ctr'))
hline(7.8, 9.4, 6.2); s.text(7.8, 6.25, 1.6, 0.4, para(run('Ethernet, 1 Gb/s', 13, True, color=NAVY), align='ctr'))
s.text(0.7, 6.72, 12, 0.35, para(run('Also run on a second FPGA platform and on a hardware emulator. FPGA side: bare-metal C, CMake, RISC-V GCC. PC side: Python 3.', 13, italic=True, color=MUTED)))

# 9 Framework: how it works
s, i = new(); header(s, 'Automated test framework: how it works', i)
callout(s, 1.3, 0.7, 'Idea', 'the test on the FPGA is the master. It tells the PC what traffic to send or capture, then checks the result itself.', 16)
s.rect(0.7, 2.2, 5.3, 4.7, TINT, line=NAVY, line_w=1.5)
s.text(0.7, 2.2, 5.3, 0.5, para(run('FPGA BOARD', 16, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
box(s, 0.95, 2.9, 4.8, 0.7, ['Test runner (C, on RISC-V)'], fill='FFFFFF', line=BLUE, size=18)
box(s, 0.95, 3.9, 2.3, 0.9, ['UART 0', 'console log'], fill=GREY, line=MID)
box(s, 3.45, 3.9, 2.3, 0.9, ['UART 1', 'commands'], fill=GREY, line=MID)
s.rect(2.1, 3.6, 0.04, 0.3, NAVY); s.rect(4.6, 3.6, 0.04, 0.3, NAVY)
s.rect(0.95, 5.05, 4.8, 1.65, NAVY)
s.text(1.05, 5.05, 2.2, 1.65, para(run('TSN Ethernet switch', 17, True, color='FFFFFF'), align='ctr'), anchor='ctr')
box(s, 3.45, 5.2, 2.15, 0.62, ['Port 0', 'PHY'], fill='FFFFFF', line=MID, size=15)
box(s, 3.45, 5.95, 2.15, 0.62, ['Port 1', 'PHY'], fill='FFFFFF', line=MID, size=15)
s.rect(7.3, 2.2, 5.3, 4.7, GREY, line=NAVY, line_w=1.5)
s.text(7.3, 2.2, 5.3, 0.5, para(run('LINUX PC', 16, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
box(s, 7.55, 2.9, 4.8, 0.7, ['Python traffic agent'], fill='FFFFFF', line=BLUE, size=18)
box(s, 7.55, 3.9, 2.3, 0.9, ['Serial', 'reads commands, replies'], fill='FFFFFF', line=MID)
box(s, 10.05, 3.9, 2.3, 0.9, ['Scapy', 'sends and counts frames'], fill='FFFFFF', line=MID)
s.rect(8.7, 3.6, 0.04, 0.3, NAVY); s.rect(11.2, 3.6, 0.04, 0.3, NAVY)
box(s, 9.6, 5.2, 2.75, 0.62, ['NIC 0'], fill='FFFFFF', line=NAVY, size=15)
box(s, 9.6, 5.95, 2.75, 0.62, ['NIC 1'], fill='FFFFFF', line=NAVY, size=15)
s.rect(11.2, 4.8, 0.04, 0.4, NAVY)
arrow(s, [(5.75, 4.35), (7.55, 4.35)], color=BLUE, width=2.5, both=True)
s.text(5.8, 3.85, 1.7, 0.45, para(run('UART link', 14, True, color=BLUE), align='ctr'), anchor='ctr')
arrow(s, [(5.6, 5.51), (9.6, 5.51)], both=True); arrow(s, [(5.6, 6.26), (9.6, 6.26)], both=True)
s.text(6.0, 5.6, 1.25, 0.4, para(run('Ethernet', 14, True, color=NAVY), align='ctr'), anchor='ctr', margin=0)

# 10 Protocol
s, i = new(); header(s, 'Automated test framework: the protocol', i)
s.text(0.7, 1.25, 1.6, 0.45, para(run('SETUP', 15, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
s.text(2.3, 1.25, 10.3, 0.45, para(run('Board: start automation   →   PC: started', 15, color=TXT)), fill=GREY, anchor='ctr', margin=0.2)
def seq(x0, title, msgs):
    w = 5.85; y0 = 1.85
    s.rect(x0, y0, w, 4.65, 'FFFFFF', line=NAVY)
    s.text(x0, y0, w, 0.45, para(run(title, 15, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
    bx, px = x0 + 0.75, x0 + w - 0.75
    for xx, lab in ((bx, 'Board'), (px, 'PC')):
        s.text(xx - 0.55, y0 + 0.55, 1.1, 0.35, para(run(lab, 14, True, color=NAVY), align='ctr'), fill=LIGHT, anchor='ctr', margin=0.02)
        s.connector([(xx, y0 + 0.9), (xx, y0 + 4.55)], color=MUTED, width=1.0, head=None, dash='dash')
    step = 3.55 / len(msgs)
    for k, (d, lab, kind) in enumerate(msgs):
        y = y0 + 1.3 + k * step
        c = BLUE if kind == 'cmd' else (NAVY if kind == 'frames' else '404040')
        a, b = (bx, px) if d == '>' else (px, bx)
        arrow(s, [(a, y), (b, y)], color=c, width=4.0 if kind == 'frames' else 1.5)
        s.text(bx, y - 0.33, px - bx, 0.32, para(run(lab, 13, kind != 'reply', color=c), align='ctr'), anchor='b', margin=0.0)
seq(0.7, 'EGRESS TEST: board sends', [('>', '<test ID>', 'cmd'), ('<', 'capture started', 'reply'), ('>', 'frames: DMA queue → switch port → PC', 'frames'),
                                      ('>', 'return count, <port>', 'cmd'), ('<', '<frames captured>', 'reply'), ('>', 'end test', 'cmd'), ('<', '<test ID> done', 'reply')])
seq(6.75, 'INGRESS TEST: PC sends', [('>', '<test ID>', 'cmd'), ('<', 'ready', 'reply'), ('>', '<port>, <frames>, <size>, <class>, <VLAN>', 'cmd'),
                                     ('<', 'Scapy frames: PC → switch port', 'frames'), ('>', 'return count', 'cmd'), ('<', '<frames sent>', 'reply'),
                                     ('>', 'end test', 'cmd'), ('<', '<test ID> done', 'reply')])
s.text(0.7, 6.6, 1.6, 0.42, para(run('END', 15, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
s.text(2.3, 6.6, 10.3, 0.42, para(run('Board: all tests finished   →   PC stops and waits for the next run.   Every wait has a timeout.', 15, color=TXT)), fill=GREY, anchor='ctr', margin=0.2)

# 11 Why the framework, and how it scaled
s, i = new(); header(s, 'Why the framework was needed, and how it scaled', i)
rows = [['', 'Before: manual', 'After: automated'],
        ['Egress', 'frames from the FPGA checked by hand on the PC', 'PC counts the frames, board checks the count'],
        ['Ingress', 'frames crafted and sent by hand for each test', 'frames for each test defined once in the script'],
        ['Timing', 'hard to send frames while the FPGA waits', 'board tells the PC when to send'],
        ['Speed', 'one test at a time', 'full suite from one command']]
s.table(0.7, 1.35, 11.9, rows, [1.7, 5.1, 5.1], row_h=0.52, header_fill=NAVY, band_fill=LIGHT, size=15)
s.text(0.7, 4.15, 11.9, 0.45, para(run('Regression at scale: one run, no person needed', 17, True, color=NAVY)))
steps = (('Build', 'test image'), ('Queue', 'shared FPGA'), ('Run', 'board + PC'), ('Log', 'pass / fail'), ('Update', 'test plan'))
for k, (t, d) in enumerate(steps):
    x = 0.6 + k * 2.47
    chev(s, x, 4.65, 2.4, 1.05, [t, d], k, (17, 14))
for k, t in enumerate(('One shared PC script for every board host', 'Results written into the test plan from the run log')):
    x = 0.7 + k * 6.05
    s.rect(x, 5.95, 5.85, 0.9, GREY); s.rect(x, 5.95, 0.1, 0.9, BLUE)
    s.text(x + 0.25, 5.95, 5.5, 0.9, para(run(t, 16, color=TXT)), anchor='ctr')

# 12 How the DMA engine moves frames
s, i = new(); header(s, 'How the DMA engine moves frames', i)
s.rect(0.6, 1.35, 3.6, 3.9, 'FFFFFF', line=NAVY, line_w=1.5)
s.text(0.6, 1.35, 3.6, 0.45, para(run('Memory', 16, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
def ring(x, y):
    w = 1.9; s.rect(x, y, w, 0.38, 'FFFFFF', line=MID)
    for f in (0.0, 0.7): s.rect(x + f, y, 0.2, 0.38, NAVY)
    s.rect(x + 1.4, y, 0.2, 0.38, ORANGE)
for k, (lab, y) in enumerate((('RX queue 0', 1.95), ('RX queue 1', 2.45), ('TX queue 0', 3.65), ('TX queue 1', 4.15))):
    s.text(0.7, y, 1.3, 0.38, para(run(lab, 14, True, color=TXT)), anchor='ctr', margin=0.02)
    ring(2.1, y)
s.text(0.7, 2.95, 3.4, 0.6, para(run('one ring buffer per queue', 14, italic=True, color=MUTED), align='ctr'), anchor='ctr')
s.rect(5.0, 1.35, 4.9, 3.9, 'FFFFFF', line=NAVY, line_w=1.5)
s.text(5.0, 1.35, 4.9, 0.45, para(run('DMA engine', 16, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
box(s, 5.2, 1.95, 4.5, 0.95, ['Ingress datapath', 'switch → memory: descriptor + frame'], fill=LIGHT, line=BLUE, size=17)
box(s, 5.2, 3.0, 4.5, 0.85, ['Queue state', 'base, size, read / write pointers, ready'], fill=GREY, line=MID, size=16)
box(s, 5.2, 3.95, 4.5, 0.95, ['Egress datapath', 'memory → switch: descriptor + frame'], fill=LIGHT, line=BLUE, size=17)
box(s, 10.6, 2.0, 2.1, 2.8, ['TSN switch', 'CPU port'], fill=NAVY, line=NAVY, size=20)
arrow(s, [(5.2, 2.42), (4.2, 2.42)]); arrow(s, [(4.2, 4.42), (5.2, 4.42)])
arrow(s, [(10.6, 2.42), (9.7, 2.42)], color=ORANGE); arrow(s, [(9.7, 4.42), (10.6, 4.42)], color=ORANGE)
s.text(4.2, 3.0, 0.8, 0.8, para(run('bus', 13, True, color=MUTED), align='ctr'), anchor='ctr', margin=0)
s.text(9.9, 3.05, 0.7, 0.8, para(run('stream', 13, True, color=ORANGE), align='ctr'), anchor='ctr', margin=0)
s.text(0.6, 5.45, 9.3, 0.6, para(run('RISC-V CPU: sets up the queues, gets the receive interrupt, reads and writes frames in memory', 16, color=TXT)), fill=GREY, anchor='ctr', margin=0.2)
arrow(s, [(2.4, 5.45), (2.4, 5.25)]); arrow(s, [(7.45, 5.45), (7.45, 5.25)])
s.text(0.6, 6.3, 2.2, 0.55, para(run('One RX queue:', 16, True, color=NAVY)), anchor='ctr')
cells = (('desc', NAVY, 0.8), ('frame 1', GREY, 1.9), ('desc', NAVY, 0.8), ('frame 2', GREY, 1.9), ('desc = 0', ORANGE, 1.2), ('free', 'FFFFFF', 1.6))
x = 2.8
for t, f, w in cells:
    s.text(x, 6.3, w, 0.55, para(run(t, 14, True, color='FFFFFF' if f in (NAVY, ORANGE) else TXT), align='ctr'), fill=f, line=MID, anchor='ctr', margin=0.02)
    x += w
s.text(x + 0.1, 6.3, 2.5, 0.55, para(run('desc = 0 marks the end', 13, italic=True, color=MUTED)), anchor='ctr')

# 13 DMA engine: what was validated
s, i = new(); header(s, 'DMA engine: what was validated', i)
cards = (('Transmit (egress)', ['Single frame, sizes 64 to 1522 bytes', 'Queue wraparound', 'Disabled queue does not send']),
         ('Transmit recovery', ['Queue halts on error, then recovers', 'Wrong CPU-port setting drops the frame']),
         ('Receive modes', ['Polling and interrupt modes', 'All 8 traffic classes']),
         ('Receive data', ['Frame sizes and wraparound', 'Descriptors are correct', 'Data matches the frame sent']),
         ('Queue limits', ['Queue full, then recovery', 'Disabled queue drops frames']),
         ('Robustness', ['Long-duration receive', 'Transmit and receive together', 'All ports at the same time']))
for k, (t, items_) in enumerate(cards):
    x = 0.7 + (k % 3) * 4.05; y = 1.35 + (k // 3) * 2.3
    card(s, x, y, 3.8, 2.15, t, items_, tsize=18, bsize=15)
for k, (t, d) in enumerate((('How a test checks itself', 'receive: PC sends N frames, firmware counts what reached memory. Transmit: firmware sends N, the PC count comes back over UART.'),
                            ('Outcome', '28 test cases, about 90% passing on FPGA. The suite runs end to end in minutes with no manual steps.'))):
    x = 0.7 + k * 6.05
    s.rect(x, 6.0, 5.85, 0.95, TINT, line=MID); s.rect(x, 6.0, 0.1, 0.95, NAVY)
    s.text(x + 0.25, 6.0, 5.5, 0.95, para([run(t + ':  ', 14, True, color=NAVY), run(d, 14, color=TXT)]), anchor='ctr')

# 14 The switch frame path
s, i = new(); header(s, 'The switch frame path: one picture', i)
row1 = (('Port N', 'frame in'), ('Parser', 'reads the headers'), ('VLAN check', 'accept or drop'), ('Trap rules', 'send to CPU?'), ('Lookup', 'forwarding table'))
row2 = (('Forward mode', 'store or cut-through'), ('Mirror', 'copy to monitor'), ('Queues', 'by traffic class'), ('Scheduler', 'picks next frame'), ('VLAN tag', 'keep, strip, insert'), ('Port M', 'frame out'))
hot = {'VLAN check': 'next slide', 'Trap rules': 'next slide', 'Lookup': ''}
for k, (t, d) in enumerate(row1):
    x = 0.7 + k * 2.5
    f = BLUE if t in hot else (NAVY if k == 0 else LIGHT)
    box(s, x, 1.6, 2.0, 1.15, [t, d], fill=f, line=NAVY, size=18)
    if hot.get(t): s.text(x, 2.8, 2.0, 0.35, para(run(hot[t], 13, italic=True, color=BLUE), align='ctr'))
    if k: arrow(s, [(x - 0.5, 2.17), (x, 2.17)])
s.text(10.4, 3.15, 2.6, 0.6, para(run('+ learning and aging (slide after)', 13, True, color=NAVY), align='ctr'), fill=TINT, line=MID, anchor='ctr', margin=0.03)
arrow(s, [(11.7, 2.75), (11.7, 3.15)])
arrow(s, [(11.7, 3.75), (11.7, 4.0), (1.53, 4.0), (1.53, 4.35)])
for k, (t, d) in enumerate(row2):
    x = 0.6 + k * 2.08
    box(s, x, 4.35, 1.85, 1.15, [t, d], fill=NAVY if k == 5 else LIGHT, line=NAVY, size=17)
    if k: arrow(s, [(x - 0.23, 4.92), (x, 4.92)])
s.rect(0.7, 5.9, 11.9, 0.95, TINT, line=MID); s.rect(0.7, 5.9, 0.12, 0.95, NAVY)
s.text(1.0, 5.9, 11.5, 0.95, para([run('Method:  ', 16, True, color=NAVY), run('I followed this path and wrote tests for every box. Statistics counters at the receive MAC, the queues and the transmit MAC show where each frame went.', 16, color=TXT)]), anchor='ctr')

# 15 Ingress: VLAN check and trap rules
s, i = new(); header(s, 'Ingress: VLAN check and trap rules', i)
box(s, 0.5, 3.0, 1.4, 1.0, ['Port N', 'ingress'], fill=NAVY, size=18)
s.rect(2.3, 1.35, 7.6, 4.8, 'FFFFFF', line=NAVY, line_w=1.5)
s.text(2.3, 1.35, 7.6, 0.45, para(run('Frame parser', 16, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
arrow(s, [(1.9, 3.5), (2.3, 3.5)], color=ORANGE)
s.text(2.5, 1.9, 4, 0.4, para(run('VLAN CHECK', 15, True, color=ORANGE)))
vl = (('VID', 'tagged: frame VID', 'untagged: port PVID'), ('Accept?', 'tagged only, untagged', 'only, or both'), ('VID → FID', 'selects the', 'forwarding table'))
for k, (t, a, b) in enumerate(vl):
    x = 2.5 + k * 2.45
    s.rect(x, 2.35, 2.2, 1.25, GREY); s.rect(x, 2.35, 0.08, 1.25, ORANGE)
    s.text(x + 0.15, 2.35, 2.0, 1.25, [para(run(t, 17, True, color=NAVY), space_after=2), para(run(a, 14, color=TXT), space_after=0), para(run(b, 14, color=TXT), space_after=0)], anchor='ctr')
    if k: arrow(s, [(x - 0.25, 2.97), (x, 2.97)])
arrow(s, [(6.0, 3.6), (6.0, 3.95)])
s.text(4.9, 3.9, 2.2, 0.35, para(run('not accepted: drop', 14, color=MUTED), align='ctr'))
s.text(2.5, 4.3, 5, 0.4, para(run('TRAP RULES (PRIORITY ORDER)', 15, True, color=ORANGE)))
for k, t in enumerate(('Ethertype', 'MAC', 'LLC', 'VLAN')):
    box(s, 2.5 + k * 1.75, 4.75, 1.6, 0.7, [t], fill=LIGHT, line=MID, size=17)
s.text(2.5, 5.5, 7.3, 0.55, para(run('a match sends the frame to the trap destination and skips the lookup', 14, italic=True, color=TXT)), anchor='ctr')
box(s, 10.4, 2.5, 2.3, 1.0, ['Lookup', 'next slide'], fill='FFFFFF', line=NAVY, size=18)
box(s, 10.4, 4.6, 2.3, 1.0, ['Trap destination', 'e.g. the CPU'], fill=NAVY, size=18)
arrow(s, [(9.7, 2.97), (10.4, 2.97)], color=ORANGE); arrow(s, [(9.5, 5.1), (10.4, 5.1)], color=ORANGE)
callout(s, 6.3, 0.7, 'Tests', 'acceptable frame types, port defaults, priority tags, VLAN table, rule capacity, miss, remove, trap-all, rule priority.', 15)

# 16 Lookup: FDB, learning, aging, flooding
s, i = new(); header(s, 'Lookup: forwarding table, learning, aging and flooding', i)
box(s, 0.6, 1.4, 2.0, 0.9, ['Frame', 'dest. + source MAC'], fill=NAVY, size=17)
box(s, 3.1, 1.45, 1.3, 0.8, ['hash', 'of dest. MAC'], fill=GREY, line=MID, size=16)
arrow(s, [(2.6, 1.85), (3.1, 1.85)], color=ORANGE); arrow(s, [(4.4, 1.85), (4.9, 1.85)], color=ORANGE)
s.rect(4.9, 1.35, 4.4, 2.35, 'FFFFFF', line=NAVY, line_w=1.5)
s.text(4.9, 1.35, 4.4, 0.42, para(run('Forwarding table (FDB)', 15, True, color='FFFFFF'), align='ctr'), fill=NAVY, anchor='ctr')
s.text(5.0, 1.9, 1.1, 0.6, para(run('Bank A / B', 14, True, color=TXT)), anchor='ctr', margin=0.02)
box(s, 6.15, 1.9, 1.45, 0.6, ['Table 0'], fill=GREY, line=None, size=15); box(s, 7.7, 1.9, 1.45, 0.6, ['Table 1'], fill=GREY, line=None, size=15)
s.text(5.0, 2.75, 1.1, 0.6, para(run('CAM', 14, True, color=TXT)), anchor='ctr', margin=0.02)
box(s, 6.15, 2.75, 3.0, 0.6, ['small CAM for collisions'], fill=LIGHT, line=None, size=15)
for k, (t, d) in enumerate((('Hit', "forward to the entry's ports"), ('Miss', 'flood, or drop if flooding is off'), ('Flooding', 'unknown unicast, multicast, broadcast'))):
    x = 4.9 + k * 2.65
    s.rect(x, 4.0, 2.4, 1.2, GREY); s.rect(x, 4.0, 0.08, 1.2, ORANGE)
    s.text(x + 0.15, 4.0, 2.22, 1.2, [para(run(t, 17, True, color=NAVY), space_after=2), para(run(d, 14, color=TXT), space_after=0)], anchor='ctr')
arrow(s, [(6.15, 3.7), (6.15, 4.0)], color=ORANGE); arrow(s, [(8.2, 3.7), (8.2, 4.0)], color=ORANGE); arrow(s, [(9.95, 4.6), (10.2, 4.6)])
s.text(1.2, 2.55, 3.8, 0.4, para(run('LEARNING (source MAC)', 15, True, color=ORANGE)))
arrow(s, [(1.0, 2.3), (1.0, 3.05)])
for k, t in enumerate(('New source MAC → learning FIFO → CPU adds the entry', 'Known MAC on a new port → the entry moves')):
    y = 3.05 + k * 1.1
    s.rect(0.6, y, 3.9, 0.95, GREY); s.rect(0.6, y, 0.08, 0.95, ORANGE)
    s.text(0.8, y, 3.6, 0.95, para(run(t, 15, True, color=TXT)), anchor='ctr')
s.text(0.6, 5.4, 3, 0.4, para(run('AGING', 15, True, color=ORANGE)))
s.text(8.6, 5.4, 4.0, 0.4, para(run('↻ repeats every aging period', 14, color=MUTED), align='r'))
for k, (t, d) in enumerate((('1. Frame from a known MAC', 'hardware sets the seen bit of the entry'), ('2. Check at each period', 'entries seen since the last check stay'), ('3. Not seen: removed', 'static entries stay; the MAC is flooded again'))):
    x = 0.6 + k * 4.05
    s.rect(x, 5.8, 3.85, 1.15, GREY); s.rect(x, 5.8, 0.08, 1.15, ORANGE)
    s.text(x + 0.15, 5.8, 3.65, 1.15, [para(run(t, 16, True, color=NAVY), space_after=2), para(run(d, 14, color=TXT), space_after=0)], anchor='ctr')
    if k: arrow(s, [(x - 0.2, 6.37), (x, 6.37)], color=ORANGE)

# 17 Receive throughput
s, i = new(); header(s, 'Receive throughput measurement', i)
callout(s, 1.35, 0.95, 'Goal', 'measure how much receive traffic the DMA engine can move into memory without dropping frames, and how that depends on frame size. Functional tests send a few frames; this sends millions.', 16)
s.text(0.7, 2.5, 11.9, 0.4, para(run('Measurement pipeline', 16, True, color=NAVY)))
steps = (('pktgen on PC', 'frames at a set rate'), ('PC NIC', 'Ethernet link'), ('Switch port', 'to the CPU port'), ('DMA engine', 'frames to memory'), ('Counters', 'frames per second'))
for k, (t, d) in enumerate(steps):
    x = 0.6 + k * 2.47
    chev(s, x, 2.95, 2.4, 1.1, [t, d], k, (15, 13))
s.text(0.7, 4.3, 5.8, 0.4, para(run('Sweep parameters', 16, True, color=NAVY)))
rows = [['Parameter', 'Values'], ['Frame size', '64, 128, 256, 512, 1024, 1518 bytes'], ['Offered rate', 'stepped up to full line rate'], ['Duration', 'fixed time per step, unattended'], ['Traffic source', 'Linux kernel pktgen, repeatable']]
s.table(0.7, 4.75, 5.8, rows, [1.7, 4.1], row_h=0.42, header_fill=NAVY, band_fill=LIGHT, size=14)
s.rect(6.9, 4.3, 5.7, 2.6, 'FFFFFF', line=MID); s.rect(6.9, 4.3, 5.7, 0.07, BLUE)
s.text(7.1, 4.45, 5.3, 0.45, para(run('What the sweep shows', 17, True, color=NAVY)))
s.text(7.1, 4.95, 5.3, 1.9, bullets(['Large frames reach close to line rate', 'Small frames are limited by the work done per frame (CPU and queue handling), not by bus bandwidth', 'One script runs the whole sweep and writes the table'], 15, gap=6))

# 18 Advanced TSN: PSFP
s, i = new(); header(s, 'Advanced TSN: per-stream filtering and policing (802.1Qci)', i)
callout(s, 1.3, 0.75, 'Why', 'in a car, one faulty ECU can flood the network. Policing per stream stops one bad stream from hurting the others.', 16)
stg = (('Stream ID', 'which stream?'), ('Filter', 'size OK?'), ('Gate', 'open now?'), ('Meter', 'rate OK?'), ('Result', 'pass or drop'))
for k, (t, d) in enumerate(stg):
    x = 0.6 + k * 2.47
    chev(s, x, 2.25, 2.4, 1.05, [t, d], k, (16, 13))
det = (('Stream ID', 'Match rules on MAC address, VLAN and priority give the frame a stream handle.'),
       ('Stream filter', 'Checks the maximum frame size and picks the gate and the meter for the stream.'),
       ('Stream gate', 'Opens and closes on a time schedule (gate control list). Can change the frame priority.'),
       ('Flow meter', 'Two token buckets. Frames are marked green, yellow or red; red frames are dropped.'))
for k, (t, d) in enumerate(det):
    x = 0.7 + k * 3.0
    card(s, x, 3.5, 2.8, 2.35, t, d, tsize=18, bsize=16)
s.rect(0.7, 6.05, 11.9, 0.9, TINT, line=MID); s.rect(0.7, 6.05, 0.12, 0.9, NAVY)
s.text(1.0, 6.05, 11.5, 0.9, para([run('My work:  ', 16, True, color=NAVY), run('a test plan of 55 new test cases, the first tests coded and run, and questions on unclear behaviour sent to the IP vendor.', 16, color=TXT)]), anchor='ctr')

# 19 Results at a glance
s, i = new(); header(s, 'Results at a glance', i)
tiles = (('220+', 'test cases planned', 'DMA engine, Layer-2 switch, statistics, registers, TSN policing and throughput'),
         ('130', 'passed on FPGA', '140+ test cases executed; the suite also ran on a second FPGA and on the emulator'),
         ('10+', 'hardware issues reported', 'each with a small test that shows it; most fixed in later IP releases'),
         ('8+', 'technical documents', 'switch, DMA, VLAN, counters, emulator setup, automation guide, plus a KT session'))
for k, (v, l, d) in enumerate(tiles):
    x = 0.7 + k * 3.0
    s.rect(x, 1.5, 2.8, 4.6, TINT, line=MID); s.rect(x, 1.5, 2.8, 0.08, BLUE)
    s.text(x, 1.75, 2.8, 1.3, para(run(v, 54, True, color=BLUE), align='ctr'), anchor='ctr')
    s.text(x + 0.15, 3.05, 2.5, 0.8, para(run(l, 19, True, color=NAVY), align='ctr'), anchor='ctr')
    s.rect(x + 0.9, 3.95, 1.0, 0.04, MID)
    s.text(x + 0.15, 4.1, 2.5, 1.9, para(run(d, 15, color=TXT), align='ctr'))
s.text(0.7, 6.3, 11.9, 0.6, para(run('Validated on three pre-silicon platforms and re-run on every new hardware and driver release.', 16, italic=True, color=MUTED), align='ctr'), anchor='ctr')

# 20 Learnings and the way forward
s, i = new(); header(s, 'Learnings and the way forward', i)
cols = (('Challenges', NAVY, ['New to embedded and to Ethernet at the start', 'No view inside the hardware: only counters and captures', 'The IP changed during the project: three hardware releases']),
        ('Learnings', BLUE, ['How a TSN switch handles a frame, step by step', 'Automate early: it pays back on every new release', 'Separate test, driver and hardware bugs; report them so others can reproduce them']),
        ('Future work', NAVY, ['Finish stream filtering and policing (802.1Qci)', 'Shapers and time-aware scheduling (802.1Qav, Qbv) with time sync (PTP)', 'Run the full suite on the emulator, then on the first silicon']))
for k, (t, c, its) in enumerate(cols):
    x = 0.7 + k * 4.05
    s.text(x, 1.4, 3.8, 0.6, para(run(t, 20, True, color='FFFFFF')), fill=c, anchor='ctr', margin=0.2)
    s.text(x, 2.0, 3.8, 3.85, bullets(its, 16, gap=14), fill=GREY, margin=0.22)
s.rect(0.7, 6.05, 11.9, 0.9, TINT, line=MID); s.rect(0.7, 6.05, 0.12, 0.9, NAVY)
s.text(1.0, 6.05, 11.5, 0.9, para(run('The switch was tested automatically, step by step along the frame path, on every platform and on every release, before silicon.', 17, True, color=NAVY)), anchor='ctr')

# 21 Thank you
s, i = new(); s.rect(0, 0, 13.333, 0.12, NAVY); s.rect(0, 4.55, 13.333, 2.95, TINT); s.rect(0, 4.55, 13.333, 0.04, MID)
logos(s, y=0.45, h=0.9, right=12.9)
s.text(0.8, 2.0, 11.7, 1.8, para(run('Thank you', 48, True, color=NAVY), align='ctr'), anchor='ctr')
s.text(0.8, 4.8, 11.7, 1.2, [para(run('Questions', 24, color=BLUE), align='ctr'), para(run('Adarsh Kumar Malviya  |  2023UEE1046  |  MNIT Jaipur', 18, color=MUTED), align='ctr')])

out = '../Adarsh_EndTerm_Presentation.pptx'
P.save(out); print('slides', n, out)
