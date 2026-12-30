"""Builds Adarsh Kumar Malviya's end-term internship report (.docx)."""
import os
import re
from docxlib import Doc, para, run, rich, field, table, equation, mt, frac, msub, paren

B = os.path.expanduser('~/Adarsh_Shared/Adarsh_SemWaiver/report_build')
PNG = f'{B}/png'
A = f'{B}/assets'
OUT = os.path.expanduser('~/Adarsh_Shared/Adarsh_SemWaiver/Adarsh_EndTerm_Internship_Report.docx')

d = Doc()
add = d.add
FULL = 9026


def H1(t, first=False):
    add(para(run(t), style='Heading1', page_break_before=not first))


def H2(t):
    add(para(run(t), style='Heading2'))


def H3(t):
    add(para(run(t), style='Heading3'))


BM = [0]


def bm(name, inner):
    BM[0] += 1
    return f'<w:bookmarkStart w:id="{BM[0]}" w:name="{name}"/>{inner}<w:bookmarkEnd w:id="{BM[0]}"/>'


def rr(t, **kw):
    out = ''
    for k, part in enumerate(re.split(r'\{([TFE]):(\w+)\}', t)):
        if k % 3 == 0:
            out += rich(part, **kw)
        elif k % 3 == 1:
            kind = part
        else:
            out += field(f'REF _{kind}_{part} \\h', '?')
    return out


def P(t, **kw):
    add(para(rr(t), **kw))


def BL(items, lvl=0):
    for it in items:
        if isinstance(it, list):
            BL(it, 1)
        else:
            add(para(rr(it), numid=1, ilvl=lvl, after=2))


def FIG(name, width, cap, src=PNG):
    d.image(f'{src}/{name}.png', width)
    add(para(run('Fig. ', b=True) + bm(f'_F_{name}', field('SEQ Figure \\* ARABIC', '1', '<w:rPr><w:b/></w:rPr>'))
             + run('. ' + cap, b=True), style='Caption'))


def TBL(key, cap, rows, widths, **kw):
    add(para(run('TABLE ', b=True) + bm(f'_T_{key}', field('SEQ Table \\* ARABIC', '1', '<w:rPr><w:b/></w:rPr>'))
             + run(' : ' + cap, b=True), style='TableCaption'))
    add(table(rows, widths, **kw))
    add(para('', after=3))


EQN = [0]


def EQ(math, key):
    EQN[0] += 1
    add(equation(math, bm(f'_E_{key}', run(str(EQN[0])))))


def W(*fr):
    tot = sum(fr)
    return [int(FULL * f / tot) for f in fr]


def cp(t, sz, b=True, after=4, i=False):
    add(para(run(t, b=b, sz=sz, i=i), align='center', before=0, after=after, line=1.15))


# =====================================================================
# COVER
# =====================================================================
cp('A TRAINING SEMINAR REPORT', 18, after=6)
cp('on', 12, b=False, after=10)
cp('PRE-SILICON VALIDATION OF AN AUTOMOTIVE TSN ETHERNET SWITCH WITH AN AUTOMATED TEST FRAMEWORK', 17, after=6)
cp('Summer and Semester Internship at GlobalFoundries (8 June 2026 – 31 December 2026)', 13, b=False, i=True, after=24)
cp('Submitted in partial fulfilment of the requirements for the award of the degree of', 12, b=False, after=10)
cp('BACHELOR OF TECHNOLOGY', 15, after=4)
cp('in', 12, b=False, after=4)
cp('ELECTRICAL ENGINEERING', 15, after=18)
add(para(d.drawing(f'{A}/mnit.png', 1.5), align='center', before=0, after=18))
cp('Submitted By:', 13, after=2)
cp('Adarsh Kumar Malviya (2023UEE1046)', 12, b=False, after=2)
cp('Electrical Engineering', 12, b=False, after=16)
cp('Submitted To:', 13, after=2)
cp('Dr. Anil Swarnkar', 12, b=False, after=2)
cp('Department of Electrical Engineering', 12, b=False, after=30)
cp('DEPARTMENT OF ELECTRICAL ENGINEERING', 13, after=2)
cp('MALAVIYA NATIONAL INSTITUTE OF TECHNOLOGY JAIPUR', 13, after=2)
cp('December 2026', 12, b=False)
SEC_COVER = len(d.body)

# =====================================================================
# FRONT MATTER
# =====================================================================
H1('OFFER LETTER', first=True)
FIG('offer', 6.2, 'Internship offer letter from GlobalFoundries (first page)')

H1('CANDIDATE DECLARATION')
P('I hereby submit the training seminar report entitled **“Pre-Silicon Validation of an Automotive TSN Ethernet Switch '
  'with an Automated Test Framework”** in the Department of Electrical Engineering, Malaviya National Institute of '
  'Technology Jaipur. I have worked under the supervision of **Dr. Anil Swarnkar**, Department of Electrical '
  'Engineering, and I declare that the work presented in this report is an authentic record of my own work carried out '
  'during my internship at GlobalFoundries from 8 June 2026 to 31 December 2026.')
P('The report describes the work at a level that does not disclose confidential details of the company, its products '
  'or its partners. Product names, vendor names and internal identifiers have been replaced by general terms.', after=40)
add(table([['____________________\n**Adarsh Kumar Malviya**\n2023UEE1046', '____________________\n**Dr. Anil Swarnkar**\nSupervisor\nDepartment of Electrical Engineering']],
          [4513, 4513], header=False, center_all=True, sz=12).replace('w:val="single"', 'w:val="nil"'))
P('Date: ____________', before=24)

H1('ACKNOWLEDGEMENTS')
for t in [
    'I would like to express my sincere gratitude to **Dr. Anil Swarnkar** for his valuable guidance and continuous '
    'support throughout the preparation of this seminar report. His feedback helped me connect the theory studied in '
    'the classroom with the practical work I did during the internship.',
    'I am equally grateful to **Mr. Prasad Jondhale**, my Reporting Manager at GlobalFoundries, and **Mr. Swapnil '
    'Agarwal**, my Mentor, for giving me the opportunity to work in the networking team and to contribute to the '
    'validation of the Ethernet switch and its DMA engine. Their reviews of my test plans, code and reports taught me '
    'how validation is done on a real product.',
    'I also thank all the members of the networking team for the many discussions on the switch, the drivers and the '
    'platforms, for their help when a board or an emulator run did not behave as expected, and for their feedback during '
    'the knowledge-transfer session at the end of the internship.',
    'Finally, I thank the Department of Electrical Engineering, MNIT Jaipur, for the academic environment and the '
    'opportunity to do a semester-long internship, and my family and friends for their constant encouragement.']:
    P(t)
add(para('', after=16))
for t in ['Adarsh Kumar Malviya', '(2023UEE1046)', 'Department of Electrical Engineering, MNIT Jaipur']:
    add(para(run(t, b=t == 'Adarsh Kumar Malviya'), align='right', before=0, after=0))

H1('ABSTRACT')
for t in [
    'A modern car uses Ethernet to connect its cameras, radars, brakes and infotainment units. Some of this traffic is '
    'safety-critical and must arrive on time, so automotive chips use **Time-Sensitive Networking (TSN)** switches. '
    'Before such a chip is made, its design must be proven to work, because a bug found after manufacturing can need a '
    'new silicon spin. This report describes my internship as an Embedded Systems Intern in the networking team at '
    'GlobalFoundries, from 8 June 2026 to 31 December 2026, where I worked on the **pre-silicon validation of the TSN '
    'Ethernet switch and its DMA engine** inside an automotive microcontroller (MCU).',
    'At the start, every test needed a person to send traffic from a PC and judge the result by hand. I built an '
    '**automated test framework** in which a bare-metal C test running on the RISC-V processor of the FPGA prototype '
    'tells a Python traffic agent on a Linux PC what traffic to send or capture, and then checks the result itself. On '
    'top of this framework I wrote a **test plan of more than 220 test cases** and the test code for the DMA engine, '
    'Layer-2 switching (forwarding table, learning, ageing, flooding, VLAN, trap rules, forward modes, mirroring, '
    'statistics counters and registers), receive throughput, and per-stream filtering and policing (IEEE 802.1Qci).',
    'The suite was run unattended on **two FPGA prototype platforms and a hardware emulator**, and re-run on every new '
    'hardware and driver release of the IP. On the main FPGA platform 147 test cases were executed and 130 passed; on '
    'the emulator 127 were executed and 115 passed. More than ten hardware issues were found, reproduced with small '
    'tests and reported to the IP vendor, and most of them were fixed in later releases. The work was handed over to '
    'the team with technical documents and a knowledge-transfer session. The report presents the background, the '
    'platform, the methodology, the work done in nine phases, the results and the learning outcomes.']:
    P(t)

H1('LIST OF CONTENTS')
add(para(field('TOC \\o "2-3" \\h \\z \\u \\t "Heading 1,1"', 'Right-click and choose Update Field to build the table of contents.')))
H1('LIST OF FIGURES')
add(para(field('TOC \\h \\z \\c "Figure"', 'Right-click and choose Update Field to build the list of figures.')))
H1('LIST OF TABLES')
add(para(field('TOC \\h \\z \\c "Table"', 'Right-click and choose Update Field to build the list of tables.')))

H1('LIST OF ABBREVIATIONS')
abbr = [('Abbreviation', 'Full form'), ('ADC', 'Analog-to-Digital Converter'), ('CAM', 'Content-Addressable Memory'),
        ('CAN', 'Controller Area Network'), ('CBS', 'Committed Burst Size'), ('CIR', 'Committed Information Rate'),
        ('CPU', 'Central Processing Unit'), ('DEI', 'Drop Eligible Indicator'), ('DMA', 'Direct Memory Access'),
        ('EBS', 'Excess Burst Size'), ('ECU', 'Electronic Control Unit'), ('EIR', 'Excess Information Rate'),
        ('FCS', 'Frame Check Sequence'), ('FDB', 'Forwarding Database'), ('FID', 'Filtering Identifier'),
        ('FPGA', 'Field-Programmable Gate Array'), ('FRER', 'Frame Replication and Elimination for Reliability'),
        ('GCL', 'Gate Control List'), ('IP', 'Intellectual Property (a reusable hardware block)'),
        ('IRQ', 'Interrupt Request'), ('KT', 'Knowledge Transfer'), ('LLC', 'Logical Link Control'),
        ('MAC', 'Media Access Control'), ('MCU', 'Microcontroller Unit'), ('MDIO', 'Management Data Input/Output'),
        ('NIC', 'Network Interface Card'), ('OSI', 'Open Systems Interconnection'), ('PC', 'Personal Computer'),
        ('PCP', 'Priority Code Point'), ('PHY', 'Physical-layer transceiver'), ('PSFP', 'Per-Stream Filtering and Policing'),
        ('PTP', 'Precision Time Protocol'), ('PVID', 'Port VLAN Identifier'), ('RTL', 'Register-Transfer Level'),
        ('RX / TX', 'Receive / Transmit'), ('SoC', 'System on Chip'), ('TPID', 'Tag Protocol Identifier'),
        ('TSN', 'Time-Sensitive Networking'), ('UART', 'Universal Asynchronous Receiver-Transmitter'),
        ('VID', 'VLAN Identifier'), ('VLAN', 'Virtual Local Area Network')]
add(table([list(r) for r in abbr], W(1, 3), cell_align=['center', 'left'], sz=11))
SEC_FRONT = len(d.body)

# =====================================================================
# CHAPTER 1
# =====================================================================
H1('CHAPTER 1: INTRODUCTION', first=True)
H2('1.1 Background')
P('An Ethernet switch receives frames on one port, looks up the destination address in a forwarding table, and sends '
  'each frame out on the right port. When the destination is not known, it floods the frame to all the other ports. '
  'A switch inside a chip also needs a path to the on-chip processor: a **DMA engine** moves received frames into '
  'memory (ingress) and transmits frames that software has built (egress).')
P('Cars are moving from many separate buses, such as CAN, to Ethernet, because cameras, radars and high-resolution '
  'displays need much more bandwidth. But normal Ethernet is “best effort”: a brake command can wait behind a large '
  'video frame. **Time-Sensitive Networking (TSN)** is a family of IEEE 802.1 standards that adds priorities, '
  'policing, time-based scheduling and redundancy, so that critical traffic always arrives on time.')
P('Making a chip takes months and costs a lot. If a bug is found after the chip is manufactured, it may need a new '
  'silicon spin. Therefore the hardware design is first run on **pre-silicon platforms** – FPGA prototypes and '
  'hardware emulators – where the design and its software can be tested while a bug is still cheap to fix '
  '(Fig. {F:presilicon}).')
FIG('presilicon', 6.3, 'From the RTL design to silicon: the pre-silicon platforms where the tests ran')

H2('1.2 Problem Statement')
P('When I joined, the Ethernet switch and its DMA engine were already running on an FPGA prototype, but there was no '
  'systematic way to test them. Every test needed a person to send traffic from a PC, read the console of the board '
  'and decide by hand whether the result was right. There was no test plan for the switch, no repeatable end-to-end '
  'automation and no tracking of results across platforms. The switch was a third-party IP, so its behaviour also had '
  'to be checked against its manual and against the IEEE standards, and every new release from the vendor had to be '
  'checked again.')

H2('1.3 Objectives of the Internship')
TBL('objectives', 'Objectives of the internship', [
    ['No.', 'Objective', 'What it means'],
    ['01', 'Bring up the link', 'Configure the Gigabit PHY over MDIO and auto-negotiate with the PC'],
    ['02', 'Write the test plan', 'Every feature of the DMA engine and the switch as a test case with a pass criterion'],
    ['03', 'Build the framework', 'A test on the FPGA asks the PC to send or capture traffic and gets the result back'],
    ['04', 'Validate', 'DMA engine, Layer-2 switching, statistics, registers, then advanced TSN features'],
    ['05', 'Scale', 'Run the full suite unattended on three platforms and on every new IP release'],
    ['06', 'Report', 'Issues to the IP vendor, results in the test plan, documents for the team']],
    W(0.6, 2, 5), cell_align=['center', 'left', 'left'])

H2('1.4 Scope of the Work')
P('The work covers the DMA engine (ingress, egress, queues, interrupts and recovery), the Layer-2 functions of the '
  'switch (forwarding table, learning, ageing, flooding, VLAN, trap rules, forward modes, mirroring, statistics '
  'counters and registers), receive throughput, and the first advanced TSN feature, per-stream filtering and policing '
  '(802.1Qci). Other TSN features – the shapers, time synchronisation, frame replication and preemption – are listed '
  'as future work.')

H2('1.5 Organisation of the Report')
BL(['**Chapter 2** gives an overview of the company, the team and the internship timeline.',
    '**Chapter 3** explains the theory: Ethernet, Layer-2 switching, VLANs, TSN, per-stream policing, DMA and '
    'pre-silicon validation.',
    '**Chapter 4** describes the MCU, the switch, the DMA engine and the test platforms.',
    '**Chapter 5** explains the methodology: how a feature becomes a test case.',
    '**Chapter 6** describes the work done in nine phases.',
    '**Chapter 7** presents the results and discusses them.',
    '**Chapters 8 and 9** give the learning outcomes, the conclusion and the future scope.'])

# =====================================================================
# CHAPTER 2
# =====================================================================
H1('CHAPTER 2: COMPANY AND INTERNSHIP OVERVIEW')
H2('2.1 Company Overview')
P('I worked at **MIPS, a GlobalFoundries company**, which designs processor IP and custom silicon for physical AI and '
  'the autonomous edge. Custom silicon is designed for one customer’s exact needs – a specific mix of processor '
  'cores, memories, interfaces and accelerators – which gives better performance per watt and tighter integration '
  'than an off-the-shelf chip, at the cost of a longer design cycle. Pre-silicon validation is an important part of '
  'that cycle.')

H2('2.2 Team and Role')
P('The company was developing an **automotive microcontroller (MCU)** that contains many IPs: RISC-V processor cores, '
  'on-chip memories, clocks and timers, communication interfaces such as UART, SPI, I2C and CAN, a DMA controller, and '
  'an **Ethernet switch IP** with TSN support (Fig. {F:mcu}). Many of these IPs come from outside vendors, and each '
  'one has to be proven to work inside the full chip, with its software driver, before the chip is made.')
FIG('mcu', 4.6, 'The automotive MCU and its IPs; the Ethernet switch IP was the responsibility of the networking team')
P('The **networking team** was in charge of the Ethernet switch IP: its integration into the MCU, its software driver '
  'and its validation. I joined this team as an **Embedded Systems Intern** and worked on the validation of the switch '
  'and its DMA engine, under the guidance of my mentor and my reporting manager. My tasks were to write test plans and '
  'test code, build the test automation, run the tests on the pre-silicon platforms, analyse failures, report issues '
  'and document what I learned.')

H2('2.3 Internship Timeline')
P('The internship lasted about seven months. Fig. {F:gantt} shows the main activities. The first half (covered in the '
  'mid-term report) built the foundation: ramp-up, PHY bring-up, the test plan, the command protocol, the DMA tests '
  'and the first Layer-2 tests. The second half scaled the work: more switch features, register tests, unattended '
  'regression, a second FPGA platform, the hardware emulator and the first advanced TSN feature.')
FIG('gantt', 6.3, 'Internship timeline, June to December 2026')

# =====================================================================
# CHAPTER 3
# =====================================================================
H1('CHAPTER 3: BACKGROUND AND LITERATURE REVIEW')
P('This chapter gives the theory needed to follow the rest of the report. It is based on the IEEE standards, '
  'textbooks on computer networks, and the team’s own notes on Layer-2 switching fundamentals [1]–[5].')
H2('3.1 Ethernet Frames and the OSI Model')
P('The OSI model divides networking into seven layers (Fig. {F:osi}). An Ethernet switch works at **layer 2, the data '
  'link layer**; the PHY chip that drives the cable works at layer 1. At layer 2 the unit of data is a **frame** '
  '(Fig. {F:frame_format}). A frame carries the destination MAC address, the source MAC address, an Ethertype that '
  'tells what is inside, the payload, and a 4-byte Frame Check Sequence (FCS) used to detect errors. A frame is 64 to '
  '1518 bytes long, or up to 1522 bytes with a VLAN tag.')
FIG('osi', 2.4, 'The OSI model; the work in this report lives in layers 1 and 2')
FIG('frame_format', 6.3, 'Ethernet frame format, without and with an 802.1Q VLAN tag')

H2('3.2 Layer-2 Switching')
P('A switch forwards Ethernet frames within a local area network. When a frame arrives on an ingress port, the switch '
  'decides the egress port from the destination MAC address and sends the frame only to that port. This selective '
  'forwarding reduces unnecessary traffic and improves the throughput of the network compared with a hub, which '
  'repeats every frame on every port.')
H3('3.2.1 The three basic operations of a switch')
TBL('l2ops', 'The three basic operations of a Layer-2 switch', [
    ['Operation', 'Uses', 'What it does'],
    ['Address learning', 'Source MAC address', 'Builds the forwarding database (FDB, also called the ARL table) automatically'],
    ['L2 forwarding', 'Destination MAC address + FDB', 'Decides where to send each frame'],
    ['Address ageing', 'Time stamp of each entry', 'Removes stale entries, so moved or removed devices are handled']],
    W(1.6, 2.2, 4.4), cell_align=['left', 'left', 'left'], bold_first_col=True)
H3('3.2.2 Address learning')
P('At power-up the forwarding table is empty. For every received frame the switch looks at the **source MAC address**. '
  'If that address is not in the table, the switch creates an entry with the MAC address, the port the frame came from, '
  'and a time stamp. If the address is already in the table, only the time stamp is updated. In this way the table is '
  'built automatically, without any manual configuration (Table {T:fdbex}).')
TBL('fdbex', 'Example of a forwarding-table entry', [['MAC address', 'Port', 'Time stamp'], ['00:00:0A', '1', '10:00:00']],
    W(1, 1, 1), center_all=True)
H3('3.2.3 Forwarding decision')
P('For forwarding, the switch looks up the **destination MAC address** in the table:')
BL(['**Lookup hit:** the frame is sent only to the port in the entry. If that port is the same as the ingress port, '
    'the frame is discarded, because the destination has already received it on that segment.',
    '**Lookup miss:** the frame is sent to all ports except the ingress port. This is called **unknown unicast '
    'flooding**. It continues until the switch learns the destination from a frame that the destination sends.',
    'Broadcast frames and multicast frames without a table entry are also flooded.'])
H3('3.2.4 A worked example')
P('Fig. {F:learning_example} shows learning and flooding with three stations. In step 1, station A on port 1 sends '
  'frame F1 to station B. The switch learns “A is on port 1”, does not find B, and floods F1 to ports 2 and 3. Station B '
  'receives it. In step 2, B replies with frame F2. The switch learns “B is on port 2”, finds A in the table and sends '
  'F2 only to port 1. From now on, traffic between A and B is no longer flooded.')
FIG('learning_example', 6.3, 'Learning and flooding: A sends to B (learn and flood), B replies (learn and forward)')
H3('3.2.5 Devices that never transmit')
P('Learning assumes that the destination sends frames sooner or later, for example ARP replies, ping replies, TCP '
  'handshakes or DNS queries. Some devices never do: sensors, receive-only devices and monitoring equipment. Their MAC '
  'address is never learned and all traffic to them is flooded. For such devices the forwarding table can hold **static '
  'entries** that are configured by software and never aged out.')
H3('3.2.6 Address ageing')
P('Every entry carries the time it was last seen. A background ageing task checks all entries periodically and removes '
  'the ones that have not been updated for the **ageing time** – typically 300 seconds, and configurable. Fig. '
  '{F:ageing_move} shows why this is needed. If station B moves from port 1 to port 2 and stays silent, the table still '
  'says “B is on port 1”, so frames to B go to the wrong port and B receives nothing. Only when the entry ages out are '
  'frames to B flooded again, and B is relearned on port 2.')
FIG('ageing_move', 6.3, 'Why ageing is needed: a station that moves to another port')
H3('3.2.7 Store-and-forward and cut-through')
P('A switch can forward a frame in two ways (Fig. {F:sf_ct}). In **store-and-forward** mode it receives the whole frame, '
  'checks the FCS and only then starts to send it; bad frames are dropped. In **cut-through** mode it starts sending as '
  'soon as the header has been received and the lookup is done; the latency is much lower, but a frame with a bad FCS is '
  'already on its way when the error is detected.')
FIG('sf_ct', 6.3, 'Store-and-forward and cut-through forwarding')

H2('3.3 VLANs and IEEE 802.1Q')
P('A **Virtual LAN (VLAN)** splits one physical network into several logical networks. IEEE 802.1Q adds a 4-byte tag '
  'after the source MAC address (Fig. {F:frame_format}). The tag holds a **TPID** (0x8100) that marks it as a VLAN tag, '
  'a 3-bit **PCP** priority, a 1-bit **DEI** (drop eligible) flag and a 12-bit **VID**, the VLAN identifier. The main '
  'VLAN functions of a switch port are:')
BL(['**Acceptable frame types:** a port can accept only tagged frames, only untagged frames, or both.',
    '**Port VLAN ID (PVID):** an untagged frame gets the default VLAN and priority of the port it arrives on. A '
    '**priority-tagged** frame (VID = 0) carries a priority but no VLAN, so it should also get the PVID.',
    '**Membership:** a frame is forwarded and flooded only to ports that are members of its VLAN.',
    '**Egress tag handling:** on the way out, a port can keep the tag, strip it, or insert one.'])

H2('3.4 Time-Sensitive Networking')
P('TSN is a set of IEEE 802.1 amendments that make Ethernet deterministic. Table {T:tsn} lists the main standards. '
  'They work together: priorities separate the traffic, policing protects the network from a faulty sender, shapers '
  'and schedules control when each class may send, and replication gives redundancy for safety-critical streams.')
TBL('tsn', 'Main TSN standards', [
    ['Standard', 'Name', 'What it does'],
    ['802.1Q', 'VLANs and priorities', 'Virtual networks and eight priority classes'],
    ['802.1Qci', 'Per-stream filtering and policing', 'Blocks or limits a stream that misbehaves'],
    ['802.1Qav', 'Credit-based shaper', 'Limits the bandwidth of a traffic class'],
    ['802.1Qbv', 'Time-aware shaper', 'Opens and closes queues on a fixed time schedule'],
    ['802.1CB', 'Frame replication and elimination', 'Sends a frame on two paths and removes the duplicate'],
    ['802.1Qbu', 'Frame preemption', 'An urgent frame interrupts a long frame'],
    ['802.1AS', 'Time synchronisation (PTP)', 'Gives all devices a common time base']],
    W(1.2, 2.6, 4.2), cell_align=['left', 'left', 'left'], bold_first_col=True)

H2('3.5 Per-Stream Filtering and Policing (802.1Qci)')
P('A **stream** is a flow of frames from one talker to one or more listeners, for example the frames of one camera. '
  'Per-stream filtering and policing (PSFP) checks every frame of a stream in four stages (Fig. {F:psfp_pipeline}):')
FIG('psfp_pipeline', 6.3, 'The four stages of per-stream filtering and policing')
BL(['**Stream identification:** match rules on the MAC addresses, the VLAN and the priority give the frame a stream '
    'handle.',
    '**Stream filter:** checks the maximum frame size and selects a stream gate and a flow meter.',
    '**Stream gate:** opens and closes according to a **gate control list** that repeats every cycle (Fig. '
    '{F:gate_gcl}). Frames arriving while the gate is closed are dropped. A gate entry can also change the priority of '
    'the frame.',
    '**Flow meter:** limits the rate of the stream with two token buckets (Fig. {F:token_bucket}).'])
FIG('gate_gcl', 6.3, 'Stream gate: the gate control list repeats every cycle time')
P('The flow meter follows the two-rate, three-colour model of MEF 10.3 [6]. The committed bucket is filled at the '
  'committed information rate (CIR) up to the committed burst size (CBS); the excess bucket is filled at the excess '
  'rate (EIR) up to the excess burst size (EBS). A frame of N bytes is **green** if the committed bucket has N tokens, '
  '**yellow** if only the excess bucket has them, and **red** otherwise; red frames are dropped. In terms of the token '
  'counts at the arrival of a frame of length L:')
EQ(mt('colour = ') + '<m:d><m:dPr><m:begChr m:val="{"/><m:endChr m:val=""/></m:dPr><m:e>'
   '<m:eqArr><m:e>' + mt('green,   if ') + msub(mt('T', False), mt('C', False)) + mt(' ≥ L') + '</m:e>'
   '<m:e>' + mt('yellow,  if ') + msub(mt('T', False), mt('C', False)) + mt(' < L ≤ ') + msub(mt('T', False), mt('E', False)) + '</m:e>'
   '<m:e>' + mt('red,     otherwise') + '</m:e></m:eqArr></m:e></m:d>', 'colour')
FIG('token_bucket', 6.0, 'Flow meter with two token buckets and three colours')

H2('3.6 DMA and Descriptor Rings')
P('A DMA engine moves data between a peripheral and memory without the CPU copying every byte. Network DMA engines '
  'use **ring buffers** (Fig. {F:ring}): a fixed area of memory used as a circle. On receive, the hardware writes a '
  'descriptor and the frame at the **write pointer** and advances it; software reads frames from the **read pointer** up '
  'to the write pointer and then advances the read pointer to free the space. Both pointers wrap around at the end of '
  'the buffer. If the write pointer catches up with the read pointer, the queue is full and new frames must be held back '
  'or dropped. Software learns about new frames either by **polling** the pointers or through an **interrupt**.')
FIG('ring', 6.3, 'A receive queue as a ring buffer with a hardware write pointer and a software read pointer')
P('Interrupts can be **level-triggered** (the controller sees the line while it is high) or **edge-triggered** (the '
  'controller latches the rising edge). A level-triggered controller can miss a very short pulse, which became an '
  'important point in this work (Section 7.3).')

H2('3.7 Pre-Silicon Validation')
TBL('platforms_cmp', 'Pre-silicon platforms compared', [
    ['Platform', 'Speed', 'Accuracy', 'Used for'],
    ['RTL simulation', 'very slow', 'exact', 'block-level design verification'],
    ['FPGA prototype', 'fast (MHz)', 'close, real I/O and cables', 'software and system tests with real traffic'],
    ['Hardware emulator', 'slow', 'exact full chip', 'full-chip tests before tape-out'],
    ['Silicon', 'full speed', 'final', 'final validation']],
    W(1.6, 1.3, 2.1, 3.2), cell_align=['left', 'center', 'left', 'left'], bold_first_col=True)
P('Design verification checks each hardware block in simulation. **Application validation** – the area of this work – '
  'checks that the block works inside the full chip, together with its driver, as a real application would use it. '
  'This is **hardware-in-the-loop testing**: the test runs on the real (prototyped) hardware, with real cables and real '
  'traffic from a PC, and the only view inside the hardware is through registers, counters and frame captures.')

H2('3.8 Summary')
P('A TSN switch in a car is safety-relevant: a wrong forwarding decision, a missed policing action or a lost interrupt '
  'can delay or drop a critical frame. Its behaviour must therefore be proven against the IEEE standards before the '
  'chip is made, on platforms that are as close to the final chip as possible, and the proof must be repeatable on '
  'every new release of the design. The next chapters describe how this was done.')

# =====================================================================
# CHAPTER 4
# =====================================================================
H1('CHAPTER 4: PLATFORM AND SYSTEM ARCHITECTURE')
H2('4.1 The Switch Subsystem in the MCU')
P('The switch subsystem sits in the connectivity block of the MCU, next to UART, SPI and CAN-FD. It contains a '
  'register interface for the CPU, two stream DMA engines that connect the switch to the CPU memory, the TSN switch '
  'core, three Ethernet MACs with converters to the PHY interfaces (RGMII or SGMII), an MDIO controller for the PHYs, '
  'and a CAN gateway that carries CAN traffic over Ethernet. The switch has one port for each MAC and a CPU port '
  'reached through the DMA engines.')

H2('4.2 The Frame Path Through the Switch')
P('Fig. {F:framepath} shows the path of a frame through the switch. The frame enters on a port, the parser reads its '
  'headers, the VLAN check accepts or drops it, the trap rules decide whether it goes to the CPU, and the lookup in the '
  'forwarding table decides the egress ports, with learning and ageing in the background. On the egress side, the '
  'forward mode, port disable and mirroring are applied, the frame is queued by traffic class, the scheduler picks the '
  'next frame, and the VLAN tag is kept, stripped or inserted. Statistics counters at the receive MAC, the queues and '
  'the transmit MAC show where each frame went. This picture was the map for the test plan: every box became a group '
  'of tests.')
FIG('framepath', 6.3, 'The path of a frame through the switch')
P('Fig. {F:ingress} and Fig. {F:lookup} show the ingress and lookup stages in more detail. On ingress, the VID of a '
  'tagged frame, or the PVID of the port for an untagged frame, is checked against the acceptable frame types and '
  'mapped to a forwarding database (FID). Trap rules on the Ethertype, the MAC address, the LLC header and the VLAN are '
  'checked in priority order; a match sends the frame to the trap destination, such as the CPU, and skips the lookup.')
FIG('ingress', 6.3, 'Ingress processing: VLAN check and trap rules')
P('In the lookup stage, the destination MAC is hashed into two tables, with a small CAM for entries whose hashes '
  'collide. Two banks of tables allow software to update one bank while the hardware uses the other. A hit forwards the '
  'frame to the ports of the entry; a miss floods it, separately controlled for unknown unicast, unknown multicast and '
  'broadcast. New source addresses go into a learning FIFO, from which the CPU adds them to the table, and a seen bit '
  'in each entry drives the ageing.')
FIG('lookup', 6.3, 'Lookup: forwarding table, learning, ageing and flooding')

H2('4.3 The DMA Engine')
P('The DMA engine connects the CPU port of the switch to the processor memory (Fig. {F:dma}). Memory holds one ring '
  'buffer per queue. The ingress datapath writes a descriptor and then the frame into a receive queue; the egress '
  'datapath reads a descriptor and then the frame from a transmit queue. The queue state memory keeps the base address, '
  'the size, the read and write pointers and a ready flag for each queue. The CPU sets up the queues, receives the '
  'receive interrupt and reads and writes the frames. A descriptor with value 0 marks the end of the valid data.')
FIG('dma', 6.3, 'How the DMA engine moves frames between the switch and memory')

H2('4.4 Validation Platforms')
P('The same test suite was run on three pre-silicon platforms (Table {T:plat}).')
TBL('plat', 'Validation platforms used', [
    ['Platform', 'Description', 'Strength', 'Limitation'],
    ['FPGA prototype 1', 'Main platform: MCU design on a large FPGA, real Gigabit PHYs', 'fast, real cables and traffic',
     'some link speeds not supported by the board'],
    ['FPGA prototype 2', 'A second SoC configuration on FPGA', 'a different integration of the same IP', 'smaller subset of tests run'],
    ['Hardware emulator', 'The full chip running cycle by cycle', 'exact full-chip behaviour', 'much slower; limited memory']],
    W(1.5, 2.8, 2.0, 2.0), cell_align=['left', 'left', 'left', 'left'], bold_first_col=True)

H2('4.5 Test Setup')
P('Fig. {F:platform} shows the test setup on the main FPGA platform. The FPGA board carries the RISC-V processor that '
  'runs the C test program, the memory for frame buffers and queues, two UARTs (one for the console log, one for test '
  'commands), the DMA engine, the switch IP with its ports, and a Gigabit PHY (TI DP83865) on the Ethernet daughter '
  'board. A Linux PC is connected by a UART cable and by Ethernet at 1 Gb/s. On the PC, a Python test agent uses '
  'pyserial for the UART, Scapy to build and send frames, and tshark to capture them; the Linux kernel pktgen generates '
  'high-rate traffic and Wireshark is used for inspection.')
FIG('platform', 6.3, 'Platform setup: the FPGA prototyping board and the Linux PC')

H2('4.6 Technology Stack')
TBL('stack', 'Technology stack', [
    ['Layer', 'Technology'],
    ['Firmware', 'Bare-metal C, CMake build, RISC-V GCC toolchain, a unit-test framework for the C tests'],
    ['Processor', 'RISC-V core inside the FPGA design'],
    ['Link layer', 'Gigabit Ethernet PHY configured over MDIO'],
    ['PC traffic agent', 'Python 3, pyserial, Scapy, tshark'],
    ['Throughput generation', 'Linux kernel pktgen'],
    ['Platforms', 'Two FPGA prototypes, a hardware emulator, a shared FPGA run queue for unattended runs'],
    ['Tracking', 'Test-plan workbook with results per platform'],
    ['Team workflow', 'Git branches, pull requests and code review; issue tracker; team wiki']],
    W(1.8, 6.2), cell_align=['left', 'left'], bold_first_col=True)

# =====================================================================
# CHAPTER 5
# =====================================================================
H1('CHAPTER 5: METHODOLOGY')
H2('5.1 From a Feature to a Test Case')
P('Every feature was validated with the same method (Fig. {F:method_flow}):')
BL(['**Read the register map and the IP manual**, and understand what each bit is for.',
    '**Separate the standard behaviour** (IEEE 802.1Q, general Layer-2 switching) **from the vendor-specific '
    'behaviour**, so that a test checks the standard where the standard applies.',
    '**Follow the path of a frame** and connect the tables (forwarding, VLAN, trap) to the processing steps.',
    '**Write a test case for every step and every combination.** For example, tagged or untagged at ingress, times tag '
    'kept or stripped at egress, gives four test cases.',
    '**Do not think about feasibility while writing test cases.** Thinking about what is easy to test biases the plan '
    'towards tests that are made to pass.',
    '**Give each test an ID, a description of its motive and a pass criterion.** Coding is then the easy part: the '
    'motive, the frame fields and the switch settings are already decided, and only the asserts remain.',
    '**Code the test** in the feature file on the FPGA side and, when the test needs traffic, add its handler to the '
    'PC script.',
    '**Run it on the FPGA, then on the emulator.** If it fails, find the cause (Section 5.4).',
    '**Update the result** in the test plan.'])
FIG('method_flow', 6.3, 'The method used for every feature: from the register map to a result in the test plan')

H2('5.2 Test Plan Structure')
P('The test plan is a workbook with one sheet for the DMA engine and one for the switch. Each sheet starts with a '
  'dashboard: the number of applicable, executed, passed, failed, blocked and not-run tests for each platform, and a '
  'feature-coverage table that maps every feature item to its test IDs and marks it as covered, partially covered, '
  'failed or blocked. Below it, every test case is one row (Table {T:row}).')
TBL('row', 'Columns of a test-plan row', [
    ['Column', 'Content'],
    ['Test ID', 'Unique ID, for example a block prefix and a three-digit number'],
    ['Test name', 'Short name used as the name of the C test, so the log matches the sheet'],
    ['Description', 'The motive: what the test proves and how'],
    ['Pass criterion', 'The exact condition checked by the asserts'],
    ['Result per platform', 'Pass / Fail / Blocked / Not run on each FPGA platform, the emulator and silicon']],
    W(1.8, 6.2), cell_align=['left', 'left'], bold_first_col=True)

H2('5.3 Self-Checking Test Design')
P('A test must decide pass or fail by itself, so that hundreds of tests can run without a person watching. Three '
  'techniques were used throughout:')
BL(['**Counts on both sides.** For a receive test the PC sends a known number of frames and the firmware counts what '
    'reached memory; for a transmit test the firmware sends a known number and the PC capture count comes back over '
    'the UART.',
    '**Counters at each stage.** The switch statistics counters at the receive MAC, the queues and the transmit MAC show '
    'where a missing frame was dropped.',
    '**A negative control in each test.** For example, a trap test also sends a frame that must *not* match the rule '
    'and checks that it is forwarded normally. A test that only checks the positive case can pass for the wrong reason.'])

H2('5.4 Failure Analysis and Issue Reporting')
P('When a test fails, the cause can be in the test, in the driver or in the hardware. I learned to separate them one '
  'layer at a time: first re-check the test against the manual and the standard; then check the register values the '
  'driver wrote; then read the counters and the frame capture to find the stage where the frame went wrong. When the '
  'evidence pointed to the hardware, the design source was read to confirm it. For a confirmed hardware issue, a small '
  '**reproducer test** was written with its own ID, the issue was reported to the IP vendor with a short description '
  'and direct questions, it was added to the team’s list of findings, and the test was re-run on the next release.')

H2('5.5 Development Workflow')
P('All code was developed on Git feature branches and merged through pull requests with code review. The team followed '
  'a common code style: one statement per line, short single-line comments, and register writes split into two '
  'steps (compute the value, then write it). Results and findings were kept in the test plan and on the team wiki.')

# =====================================================================
# CHAPTER 6
# =====================================================================
H1('CHAPTER 6: WORK DONE: IMPLEMENTED SYSTEM')
H2('6.1 Overview of the Work Phases')
P('The work was organised in nine phases (Fig. {F:phases}). Phases 0 to 4 were described in the mid-term report and '
  'are summarised here with the work added since; phases 5 to 8 were done after the mid-term.')
FIG('phases', 6.3, 'The nine work phases; each phase builds on the one before it')
TBL('phases_t', 'Work phases and their main deliverables', [
    ['Phase', 'Focus', 'Main deliverable'],
    ['0', 'PHY bring-up', 'PHY tests: probe, reset, auto-negotiation, link-down detection, status and register access'],
    ['1', 'Command protocol and traffic agent', 'UART protocol and the Python agent used by every later test'],
    ['2', 'DMA engine tests', 'Regression suite for ingress, egress, queues, interrupts and recovery'],
    ['3', 'Layer-2 switch tests', 'FDB, hashing, learning, ageing, flooding, VLAN, trap and forward-mode tests'],
    ['4', 'Receive throughput', 'Frame-size and rate sweep with pktgen'],
    ['5', 'Counters and registers', 'Statistics-counter tests and register tests for every sub-block'],
    ['6', 'Regression at scale', 'Unattended runs and automatic update of the test plan'],
    ['7', 'Multiple platforms', 'Suite running on a second FPGA platform and the hardware emulator'],
    ['8', 'Stream policing (802.1Qci)', 'Test plan of 55 cases and the first tests']],
    W(0.7, 2.6, 4.9), cell_align=['center', 'left', 'left'])

H2('6.2 Phase 0: PHY Bring-up')
P('Before any traffic test, the Ethernet link must be up. The Gigabit PHY on the FPGA daughter board is configured '
  'through the MDIO bus. I wrote tests that probe the PHY, reset it, run auto-negotiation with the PC, detect a link-down '
  'event, report the negotiated speed and duplex, and check read and write access to its registers. These tests were '
  'merged into the main branch and run before every traffic test, so that a cable or PHY problem is never mistaken for '
  'a switch bug.')

H2('6.3 Phase 1: PC–FPGA Command Protocol and Traffic Agent')
P('The key idea of the framework is that the **test on the FPGA is the master** and the PC is a simple traffic agent '
  '(Fig. {F:framework}). The test runner on the RISC-V core writes the console log to UART 0 and sends commands on '
  'UART 1. On the PC, a Python script reads the commands, uses Scapy to send frames on one of two network cards or to '
  'count captured frames, and writes the result back. Switch port 0 and port 1 are connected to the two network cards.')
FIG('framework', 6.3, 'The automated test framework: the FPGA test drives a Python traffic agent on the PC')
P('Fig. {F:protocol} shows the message sequence. In an **egress test**, the board sends the test ID, the PC starts the '
  'capture and replies, the board sends the frames from a DMA queue through a switch port to the PC, asks for the count '
  'on a port, and asserts on the reply. In an **ingress test**, the board sends the test ID and then the port, the number '
  'of frames, the size, the traffic class and the VLAN; the PC sends the frames with Scapy and reports how many it sent; '
  'the board counts what reached memory and asserts. Every test ends with “end test”, and the run ends with “all tests '
  'finished”.')
FIG('protocol', 6.3, 'The command protocol for egress and ingress tests')
P('Two details make the protocol reliable. **Synchronisation:** the capture starts before the board transmits and '
  'stays open for a short settle time after it, so no frame is missed. **Timeouts:** every wait has a bound; if the PC '
  'does not reply, the test fails with a timeout reason instead of hanging the whole run. After the mid-term the '
  'protocol was extended to two ports, so that every request and every count carries the port number. Table {T:before} '
  'compares the situation before and after the framework.')
TBL('before', 'Testing before and after the framework', [
    ['Aspect', 'Before: manual', 'After: automated'],
    ['Egress', 'Frames sent by the FPGA checked by hand on the PC', 'PC counts the frames, board checks the count'],
    ['Ingress', 'Frames crafted and sent by hand for each test', 'Frames for each test defined once in the script'],
    ['Timing', 'Hard to send frames while the FPGA waits', 'Board tells the PC when to send'],
    ['Speed', 'One test at a time', 'Full suite from one command']],
    W(1.2, 3.4, 3.4), cell_align=['left', 'left', 'left'], bold_first_col=True)

H2('6.4 Phase 2: DMA Engine Test Suite')
P('The DMA tests cover both directions and the queue mechanics (Table {T:dma}). They were extended after the mid-term '
  'with all eight traffic classes, halt-and-recovery tests and queue-limit tests.')
TBL('dma', 'DMA engine test coverage', [
    ['Area', 'Tests'],
    ['Transmit (egress)', 'Single frame; frame sizes 64 to 1522 bytes; queue wraparound; disabled queue does not send'],
    ['Transmit recovery', 'Queue halts on an error and recovers; a wrong CPU-port setting drops the frame'],
    ['Receive modes', 'Polling and interrupt modes; all 8 traffic classes'],
    ['Receive data', 'Frame sizes; wraparound; descriptor fields correct; received data matches the frame sent'],
    ['Queue limits', 'Queue full, then recovery when space is freed; disabled queue drops frames'],
    ['Robustness', 'Long-duration receive; transmit and receive together; all ports receiving at the same time']],
    W(1.8, 6.2), cell_align=['left', 'left'], bold_first_col=True)
P('The suite has 28 test cases. It runs end to end in a few minutes with no manual steps, and it found several of '
  'the hardware issues described in Chapter 7, including the queue-reset and interrupt issues.')

H2('6.5 Phase 3: Layer-2 Switching Test Suite')
P('The switch tests follow the frame path of Fig. {F:framepath}.')
H3('6.5.1 Ingress: VLAN check and trap rules')
BL(['**Acceptable frame types:** six tests for tagged-only, untagged-only and admit-all ports with tagged and untagged '
    'frames.',
    '**Port defaults:** untagged frames get the PVID and priority of the port; tagged frames are unchanged; '
    'priority-tagged frames are handled as the standard requires.',
    '**VLAN table:** add, remove and flush entries; VLAN-scoped flooding; a lookup hit with a valid FID and a miss with '
    'an invalid FID.',
    '**Trap rules:** for each rule type (Ethertype, MAC, LLC, VLAN) the capacity, the behaviour on a miss and the removal '
    'of a rule; trap-all per port; untagged frames with different acceptable frame types; the priority between rules '
    'when a frame matches more than one; LLC rules on tagged frames.'])
H3('6.5.2 Lookup: forwarding table, learning, ageing and flooding')
BL(['**Forwarding table:** insertion in bank A, bank B and the CAM; capacity; removal from the tables and the CAM; the '
    'CAM across a bank switch and a flush; exact match when two addresses have the same hash.',
    '**Hashing:** hash generation, a hash-configuration mismatch, and a simple hash mode that ignores the VID-to-FID '
    'mapping.',
    '**Learning:** a learning event for a new source MAC; the fields in the learning FIFO; a full FIFO; a MAC moving to a '
    'new port; no duplicate entries.',
    '**Ageing and bank switching:** the seen bit, ageing with two banks, and the bank-switch operation.',
    '**Forwarding and flooding:** known unicast and multicast; unknown unicast, unknown multicast and broadcast flooding '
    'with port masks; flood disable; the “send to CPU” override for multicast and broadcast.'])
H3('6.5.3 Egress: forward modes, mirroring and VLAN tagging')
BL(['**Forward mode:** store-and-forward and cut-through per traffic class and port, invalid speed settings, and frames '
    'with a bad FCS in both modes.',
    '**Port disable:** forwarding disabled for non-CPU traffic, and CPU traffic bypassing it.',
    '**Mirroring:** receive and transmit mirroring of one or more ports, combined mirroring, rotation of the mirror '
    'destination, frame integrity, and the interaction of mirroring with cut-through and with disabled ports.',
    '**Egress tagging:** tagged, priority-tagged and untagged egress modes; native VID stripping; PVID insertion; '
    'forwarding to member ports and dropping at non-member ports.'])

H2('6.6 Phase 4: Receive Throughput Measurement')
P('Functional tests send a handful of frames; the throughput test sends millions. Linux pktgen on the PC generates '
  'frames at a set rate; they pass through the network card, a switch port and the CPU port to the DMA engine, which '
  'writes them to memory, where firmware counters measure frames and bytes per second (Fig. {F:tp_pipeline}). One '
  'script runs the whole sweep – frame sizes of 64, 128, 256, 512, 1024 and 1518 bytes, with the offered rate stepped up '
  'to line rate for a fixed time per step – and writes the results table.')
FIG('tp_pipeline', 6.3, 'Receive throughput measurement pipeline')
P('The maximum frame rate on a link of capacity C for frames of L bytes includes the 8-byte preamble and the 12-byte '
  'inter-frame gap:')
EQ(msub(mt('R', False), mt('max', True)) + mt(' = ') + frac(mt('C', False), mt('8 ') + paren(mt('L', False) + mt(' + 20'))), 'rate')
P('For example, at 1 Gb/s this gives about 1.49 million frames per second for 64-byte frames, but only about 81 000 '
  'frames per second for 1518-byte frames. The sweep therefore shows whether the receive path is limited by **frames '
  'per second** – the work done per frame by the CPU and the queue handling – or by **bytes per second**, the bus '
  'bandwidth. In the measurements, large frames came close to line rate on the test link, while small frames were '
  'limited by the per-frame work. This told the driver team where optimisation would help.')

H2('6.7 Phase 5: Statistics Counters and Register Validation')
P('**Statistics counters** are the only view inside the switch, so they must be correct themselves. Tests were written '
  'for the receive counters (clear, bytes, unicast, multicast, broadcast, drops, undersize and oversize frames), the '
  'transmit counters (clear, bytes, unicast, multicast, broadcast, flooded frames, filtered frames not counted) and the '
  'queue counters (clear, enqueue and dequeue per traffic class, DMA queues, flooding, drops), for Ethernet ports and '
  'the CPU port separately.')
P('**Register tests** check the registers themselves before any behaviour is tested: reset default values, read and '
  'write access, read-only and write-only fields, strobe bits that clear themselves, and reserved fields. They were '
  'done for every sub-block of the switch – the parser, the lookup engines, policing, gates, queues, shapers, the frame '
  'buffer, the port layers, the statistics blocks and the time-synchronisation block. A register audit on a new '
  'release found fields whose real access type did not match the documentation and registers that had moved address.')

H2('6.8 Phase 6: Regression at Scale')
P('With more than a hundred tests, running them by hand was no longer possible. The suite was made to run unattended '
  'through a shared FPGA run queue (Fig. {F:regression}): the test image is built, queued on a shared FPGA board, run '
  'with the PC agent, and the UART log with a pass or fail line per test is collected. A script then reads the log and '
  'writes the result of every test into the test-plan workbook, matching tests by name. One shared PC script works for '
  'every board host. A full regression could now be started with one command and checked the next morning.')
FIG('regression', 6.3, 'Regression at scale: from the build to the updated test plan')

H2('6.9 Phase 7: Multi-Platform Validation and Emulator Bring-up')
P('The IP vendor delivered **three RTL releases and three driver releases** during the internship, and the full suite '
  'was re-run on each of them. The suite was also brought up on a **second FPGA platform** with a different SoC '
  'configuration, and on the **hardware emulator**. The emulator brought new problems, summarised in Table {T:emu}.')
TBL('emu', 'Problems solved while bringing the suite up on the emulator', [
    ['Problem', 'Cause', 'Solution'],
    ['PHY probe failed', 'The PHYs sit at different MDIO addresses on the emulator', 'Board configuration made per platform'],
    ['Test image did not fit', 'Image larger than the emulator memory', 'Buffers moved and resized; image trimmed'],
    ['Lost frames in bursts', 'A receive queue at the hardware drop threshold', 'Larger receive queues'],
    ['Short counts', 'The emulator is 10 to 100 times slower', 'Waits and timeouts raised'],
    ['Run end not detected', 'No clear end marker in the log', 'Firmware prints a “done” marker at the end']],
    W(2.0, 3.0, 3.0), cell_align=['left', 'left', 'left'], bold_first_col=True)
P('The PC traffic agent was set up to run next to the emulator, so the same tests run unchanged on all three platforms.')

H2('6.10 Phase 8: Per-Stream Filtering and Policing (802.1Qci)')
P('In the last phase I started on the first advanced TSN feature. Following the method of Chapter 5, I first studied '
  'the register map of the stream-identification, policing, stream-instance, gate and filter-statistics blocks and '
  'separated the standard behaviour from the vendor-specific behaviour. I then wrote a **test plan of 55 new test '
  'cases** (Table {T:psfp}).')
TBL('psfp', 'Test plan for per-stream filtering and policing', [
    ['Group', 'Tests', 'What is checked'],
    ['Stream identification', '9', 'Hash generation, match masks, insert and remove in the hash tables and the CAM, capacity'],
    ['Stream table', '4', 'Insert, capacity, remove, valid flag of the stream-filter ID'],
    ['Policing control', '4', 'Policing enable; trapped frames and CPU-port frames exempt'],
    ['Stream filter', '7', 'Insert, capacity, remove, gate and meter selection, meter enable, blocking on oversize'],
    ['Flow meter', '13', 'CBS and EBS limits, CIR and EIR rates, drop on yellow, coupling flag, colour-aware mode, DEI marking'],
    ['Stream gate', '12', 'Static state, closed-gate drops, priority change, gate control list, cycle and base time errors'],
    ['Filter statistics', '6', 'Matched, size pass and drop, gate pass and drop, meter drop']],
    W(1.9, 0.7, 5.4), cell_align=['left', 'center', 'left'], bold_first_col=True)
P('The first tests were coded and run. Where the manual was unclear – for example, how the incoming colour is set in '
  'colour-aware mode, which priority is used for the traffic-class mapping, and what the cycle time is when the gate '
  'entries do not add up to it – I read the design source and sent direct questions to the IP vendor. The remaining '
  'tests are listed in the handover for the team.')

H2('6.11 Documentation and Knowledge Transfer')
P('Validation knowledge is only useful if others can use it. I wrote technical documents for the team on: Layer-2 '
  'switch fundamentals; the forwarding-table design (banks, CAM, hashing, learning and ageing); VLAN handling; the DMA '
  'engine (descriptor format, queues and driver flow); forward modes and mirroring; the statistics counters; the '
  'hardware issues found during validation; the emulator bring-up and configuration; and the PC-side automation scripts. '
  'At the end of the internship I gave a **knowledge-transfer session** to the team covering the open branches, the '
  'open issues, the method from test plan to code, the test plan itself, and a roadmap of the next nine TSN features.')

# =====================================================================
# CHAPTER 7
# =====================================================================
H1('CHAPTER 7: RESULTS AND DISCUSSION')
H2('7.1 Test Coverage and Execution Summary')
P('Table {T:exec} and Fig. {F:results_chart} summarise the execution of the DMA engine and switch tests. The test plan '
  'has **223 test cases** in total: 28 for the DMA engine, 134 for the Layer-2 switch, 55 for per-stream policing and 6 '
  'throughput benchmarks.')
TBL('exec', 'Test execution summary (DMA engine and switch)', [
    ['Platform', 'Executed', 'Passed', 'Failed', 'Pass rate'],
    ['FPGA prototype 1', '147', '130', '17', '88 %'],
    ['FPGA prototype 2', '78', '71', '7', '91 %'],
    ['Hardware emulator', '127', '115', '12', '91 %']],
    W(2.4, 1.4, 1.4, 1.4, 1.4), center_all=True)
FIG('results_chart', 6.0, 'Test cases executed and passed on each platform')
P('Most failures are caused by confirmed hardware issues (Section 7.2), not by test bugs: a failing test stays in the '
  'suite as evidence until the vendor fixes the issue. A further group of tests was **blocked** by a known link-speed '
  'limit of the main FPGA board, and the policing and benchmark tests were still being coded at the end of the '
  'internship. Fig. {F:progress_chart} compares the main FPGA platform at the mid-term and at the end-term: the test '
  'plan grew from 138 to 223 test cases, and the number of passing tests from 101 to 130.')
FIG('progress_chart', 6.0, 'Progress from the mid-term to the end-term on the main FPGA platform')

H2('7.2 Issues Found and Reported')
P('More than ten hardware issues were found, reproduced with small tests and reported to the IP vendor. Table '
  '{T:issues} lists the kinds of issues found; vendor names, release numbers and ticket numbers are left out. Most of '
  'them were fixed in later releases, and each fix was confirmed by re-running the suite.')
TBL('issues', 'Kinds of hardware issues found', [
    ['Area', 'Kind of issue'],
    ['DMA receive queues', 'A disabled queue still accepted frames; the first frame after a queue reset had a corrupted header'],
    ['DMA interrupts', 'The receive interrupt is a one-clock pulse, missed by a level-triggered interrupt setting'],
    ['Forwarding table', 'The lookup read only one table bank'],
    ['Trap rules', 'One rule slot was never evaluated; rule priority not followed; tagged frames not matched'],
    ['VLAN', 'Priority-tagged frames kept VLAN 0 instead of the port default (a deviation from 802.1Q)'],
    ['Flooding to the CPU', 'The “send to CPU” option reached only one of the two CPU ports'],
    ['Port disable', 'The CPU-traffic exemption worked for only one DMA port'],
    ['Statistics', 'Multicast and broadcast frames on the CPU port counted as unicast'],
    ['Cut-through mode', 'Frame corruption at one port-speed combination']],
    W(2.0, 6.0), cell_align=['left', 'left'], bold_first_col=True)

H2('7.3 Case Study: The Missing Receive Interrupt')
P('One issue shows well how a hardware-in-the-loop failure is analysed. The receive tests passed in polling mode but '
  'sometimes hung in interrupt mode. Since the same frames reached memory in both modes, the DMA itself worked; only '
  'the interrupt was missing. Reading the interrupt status in a loop and then reading the design source showed that the '
  'DMA drives its interrupt line high for **only one clock cycle** for every frame written (Fig. {F:irq_wave}). The '
  'interrupt controller was set to **level-triggered**, so it could miss such a short pulse. Setting it to '
  '**edge-triggered** made the interrupt-mode tests pass every time. The finding and the correct setting were '
  'documented for the driver team.')
FIG('irq_wave', 6.3, 'Case study: a one-clock interrupt pulse is missed by a level-triggered controller and caught by an edge-triggered one')

H2('7.4 Throughput Results')
P('The throughput sweep (Section 6.6) showed the expected shape: for large frames the receive path came close to the '
  'line rate of the test link, and for small frames it was limited by the work done per frame rather than by the bus '
  'bandwidth. The sweep is now a repeatable method: the same script can be re-run after every driver change to show '
  'whether the per-frame cost went up or down.')

H2('7.5 Discussion')
BL(['**Comparison with the standards.** Most of the switch behaviour matched IEEE 802.1Q and the general Layer-2 '
    'behaviour of Chapter 3. The deviations found – such as priority-tagged frames keeping VLAN 0 – are exactly the kind '
    'of difference that would be very costly to find after silicon.',
    '**Value of automation.** Because the suite runs unattended, each of the three hardware releases and three driver '
    'releases could be checked completely. Manual testing would have covered only a small part on each release.',
    '**Value of several platforms.** Some issues appeared only on one platform – for example, a queue size that worked '
    'on the FPGA lost frames on the emulator. Running the same tests everywhere separated platform problems from IP '
    'problems.',
    '**Limitations.** Some link speeds did not work on the main FPGA board, so a few tests were blocked; the emulator is '
    'slow, so long tests were run there only selectively; and the policing tests were not finished.'])

# =====================================================================
# CHAPTER 8
# =====================================================================
H1('CHAPTER 8: LEARNING OUTCOMES')
H2('8.1 Technical Skills Gained')
BL(['How a TSN switch handles a frame, step by step: VLAN check, trap, lookup, learning, ageing, forwarding, mirroring, '
    'tagging, counters and policing.',
    'DMA engines, ring buffers, descriptors and interrupts at the register level, including level- and edge-triggered '
    'interrupts.',
    'Bare-metal C on a RISC-V processor, CMake builds and the FPGA tool flow.',
    'Hardware-in-the-loop test automation with Python, Scapy, tshark and pktgen, including synchronisation and timeouts.',
    'Test design: one test per step of the frame path, with a motive, a pass criterion and a negative control.',
    'Register-level validation, and reading the hardware design source when the documentation and the hardware disagree.',
    'Working with three pre-silicon platforms, including a hardware emulator.'])
H2('8.2 Soft Skills Gained')
BL(['**Problem solving:** separating test, driver and hardware bugs, and tracking intermittent failures to a root cause.',
    '**Communication:** writing short, specific issue reports that a vendor can reproduce, and asking direct questions.',
    '**Technical writing:** documents, a test plan and a handover that others can use without me.',
    '**Teamwork:** code reviews, pull requests and a knowledge-transfer session.'])
H2('8.3 Challenges Faced')
TBL('chal', 'Challenges and how they were handled', [
    ['Challenge', 'How it was handled'],
    ['New to embedded systems and Ethernet at the start', 'Studied the IP manual, the driver code and the standards; built small tests first'],
    ['No view inside the hardware', 'Used counters, frame captures and register dumps; added negative controls to tests'],
    ['The IP changed during the project', 'Automated the full suite so every release could be re-checked'],
    ['Gaps in the documentation', 'Read the design source and asked the vendor direct questions'],
    ['Slow and shared platforms', 'Unattended runs through the shared run queue; selective long tests on the emulator'],
    ['Board limits on some link speeds', 'Marked the affected tests as blocked and analysed the limit separately']],
    W(3.2, 4.8), cell_align=['left', 'left'], bold_first_col=True)

# =====================================================================
# CHAPTER 9
# =====================================================================
H1('CHAPTER 9: CONCLUSION AND FUTURE SCOPE')
H2('9.1 Conclusion')
P('This report presented my internship in the networking team at GlobalFoundries, where I worked on the pre-silicon '
  'validation of the TSN Ethernet switch and its DMA engine inside an automotive MCU. The main outcomes are:')
BL(['An **automated test framework** in which the test on the FPGA drives a Python traffic agent on the PC, so the full '
    'suite runs from one command without a person watching.',
    'A **test plan of 223 test cases** and the test code for the DMA engine, the Layer-2 switch, the statistics '
    'counters, the registers, throughput and per-stream policing.',
    'Validation on **three pre-silicon platforms** and across **three hardware and three driver releases**, with 130 '
    'tests passing on the main FPGA platform and 115 on the emulator.',
    '**More than ten hardware issues** found and reported before silicon, most of them fixed by the vendor.',
    '**Documents and a knowledge-transfer session** so that the team can continue the work.'])
P('Back to the question at the start: the switch was proven to work before the chip exists by testing every step of '
  'the frame path, automatically, on every platform and on every release. Beyond the technical work, the internship '
  'taught me how a real validation team works, and gave me a strong foundation for a career in embedded systems and '
  'hardware validation.')
H2('9.2 Future Scope')
BL(['Finish the per-stream filtering and policing tests (802.1Qci).',
    'Traffic classes and queue scheduling (strict priority and ETS).',
    'Credit-based shaper (802.1Qav).',
    'Time synchronisation (PTP), then the time-aware shaper (802.1Qbv).',
    'Frame replication and elimination (802.1CB).',
    'Congestion management and frame preemption (802.1Qbu).',
    'Run the full suite on the emulator, and then on the first silicon.'])

# =====================================================================
H1('REFERENCES')
refs = ['IEEE Std 802.1Q-2022, *IEEE Standard for Local and Metropolitan Area Networks – Bridges and Bridged Networks*, '
        'IEEE, 2022 (includes the 802.1Qci, 802.1Qav, 802.1Qbv and 802.1Qbu amendments).',
        'IEEE Std 802.3-2022, *IEEE Standard for Ethernet*, IEEE, 2022.',
        'IEEE Std 802.1CB-2017, *Frame Replication and Elimination for Reliability*, IEEE, 2017.',
        'A. S. Tanenbaum, N. Feamster and D. Wetherall, *Computer Networks*, 6th ed., Pearson, 2021.',
        'L. Lo Bello and W. Steiner, “A Perspective on IEEE Time-Sensitive Networking for Industrial Communication and '
        'Automation Systems,” *Proceedings of the IEEE*, vol. 107, no. 6, pp. 1094–1120, 2019.',
        'MEF 10.3, *Ethernet Services Attributes Phase 3*, Metro Ethernet Forum, 2013.',
        'Texas Instruments, *DP83865 Gig PHYTER V 10/100/1000 Ethernet Physical Layer* datasheet, and AN-1263 design guide.',
        'A. Waterman and K. Asanović (eds.), *The RISC-V Instruction Set Manual*, RISC-V International.',
        'Scapy project documentation, https://scapy.readthedocs.io/',
        'The Linux kernel documentation, “HOWTO for the Linux packet generator (pktgen)”, https://docs.kernel.org/']
for k, r in enumerate(refs, 1):
    add(para(run(f'[{k}]\t') + rich(r), ind_left=567, hanging=567, align='left', after=5, line=1.15))

H1('APPENDIX A: COMMAND PROTOCOL')
TBL('cmds', 'Messages of the PC–FPGA command protocol', [
    ['Message', 'Direction', 'Meaning'],
    ['start automation / started', 'Board → PC / PC → Board', 'Handshake at the start of a run'],
    ['<test ID>', 'Board → PC', 'Selects the test; the PC prepares capture or traffic'],
    ['capture started / ready', 'PC → Board', 'The PC is ready'],
    ['<port>, <frames>, <size>, <class>, <VLAN>', 'Board → PC', 'Frames the PC must send for an ingress test'],
    ['return count, <port>', 'Board → PC', 'Asks how many frames were captured on a port'],
    ['<count>', 'PC → Board', 'Result line the test asserts on'],
    ['end test / <test ID> done', 'Board → PC / PC → Board', 'Releases the resources of the test'],
    ['all tests finished', 'Board → PC', 'End of the run; the PC waits for the next run']],
    W(3.2, 2.0, 3.0), cell_align=['left', 'center', 'left'])

H1('APPENDIX B: EXAMPLE TEST CASE')
P('The example below shows how one row of the test plan becomes a test. The names are generic.')
TBL('example', 'Example test-plan row', [
    ['Field', 'Value'],
    ['Test ID', 'SWITCH_VLAN_xx'],
    ['Test name', 'vlan_untagged_assigned_port_defaults'],
    ['Description', 'An untagged frame received on a port gets the port VLAN ID and the port default priority, and is '
                    'forwarded only within that VLAN.'],
    ['Pass criterion', 'The frame captured at the egress port carries VID = PVID and PCP = port default priority; no copy '
                       'appears on a non-member port.']],
    W(1.8, 6.2), cell_align=['left', 'left'], bold_first_col=True)
code = ['TEST(vlan, vlan_untagged_assigned_port_defaults)', '{',
        '    /* 1. Set PVID and default priority on the ingress port */',
        '    /* 2. Make port 1 a tagged member of the VLAN */',
        '    /* 3. Ask the PC to send N untagged frames on port 0 */',
        '    /* 4. Ask the PC for the frames captured on port 1 */',
        '    /* 5. Assert count == N, VID == PVID, PCP == default */',
        '}']
for ln in code:
    add(para(run(ln, font='Consolas', sz=10), align='left', before=0, after=0, line=1.0, ind_left=567))

d.save(OUT, [(SEC_COVER, None, 1), (SEC_FRONT, 'lowerRoman', 1), (len(d.body), 'decimal', 1)])
print('saved', OUT)
