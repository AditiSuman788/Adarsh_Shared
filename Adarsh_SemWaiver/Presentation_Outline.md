# End-Term Presentation Outline

**Title:** Pre-Silicon Validation of an Automotive TSN Ethernet Switch with an Automated Test Framework
**Presenter:** Adarsh Kumar Malviya | 2023UEE1046 | MNIT Jaipur
**Internship:** GlobalFoundries | 8 June 2026 to 31 December 2026
**Template:** same as Sample 1 (title bar, running header with the project title, slide number, two logos)
**Length of the deck:** 21 slides + backup slides, about 20 to 22 minutes (see A.3)

---

## 0. How to use this file

- Part A is the story and the time plan.
- Part A.3 is the list of slides that go into the actual deck. Slides marked **Not in the deck** in Part B stay in this file as material for the report and for questions.
- Part B has the text for every slide. Text under **On slide** goes on the slide. Text under **Say** is for you to speak; do not put it on the slide.
- **Diagram** says which Sample 1 or Sample 2 slide to reuse and what to remove.
- Part C lists all of your work, including internal names. **Part C is only for you. Do not put Part C on any slide.**
- Part D is the list of words to remove from the Sample 2 diagrams before you reuse them.

---

## Part A: The story

### A.1 The story for the new panel

The mid-term panel heard "I built a test framework and tested a switch". The new panel has not seen that talk, so tell a bigger story with a clear question at the start:

> **"How do you prove that the network switch inside a car chip works, before the chip exists?"**

The talk then follows the six months as a journey in five steps:

1. **Understand**: what the switch is, why cars need TSN, why we test before silicon.
2. **Build the tool**: no automation existed, so I built a framework where the FPGA test drives a PC traffic agent.
3. **Validate the basics**: the DMA engine and the Layer-2 switch, step by step along the frame path.
4. **Scale it**: hundreds of tests, three hardware platforms, new IP releases, unattended regression runs, throughput measurement.
5. **Go further and hand over**: advanced TSN features (per-stream filtering and policing), hardware issues found, documentation and knowledge transfer.

Mid-term topics (Sample 1) stay in the talk. Sample 2 adds the detailed diagrams, the results, the issues, the multi-platform work and the December work (TSN policing, emulator, KT).

### A.2 Time plan (deck)

| Section | Deck slides | Time |
|---|---|---|
| Opening (title, contents, aim of the internship) | 1, 2, 3.2 | 2 min |
| Background (Ethernet, TSN, pre-silicon validation) | 4, 5, 6 | 3 min |
| Problem and platform setup | 7, 10 | 2 min |
| Automated test framework | 13, 14, 15 | 4 min |
| DMA engine validation | 16, 17 | 2 min |
| Switch validation along the frame path | 18, 19, 20 | 3 min |
| Throughput and advanced TSN | 23, 25 | 3 min |
| Results at a glance | 26.1 | 1 min |
| Learnings and the way forward, thank you | 30.1, 34 | 1 to 2 min |
| **Total** | **21 slides** | **about 20 to 22 min** |

### A.3 Slides in the actual deck

| Deck no. | Outline slide | Title |
|---|---|---|
| 1 | 1 | Title |
| 2 | 2 | Contents (deck version) |
| 3 | 3.2 | Aim of the internship |
| 4 | 4 | Introduction: Ethernet and the switch |
| 5 | 5 | Why cars need TSN |
| 6 | 6 | Why validate before silicon |
| 7 | 7 | Problem statement and objectives |
| 8 | 10 | Platform setup |
| 9 | 13 | Automated test framework: how it works |
| 10 | 14 | The command protocol |
| 11 | 15 | Why the framework was needed, and how it scaled |
| 12 | 16 | How the DMA engine moves frames |
| 13 | 17 | DMA engine: what was validated |
| 14 | 18 | The switch frame path: one picture |
| 15 | 19 | Ingress: VLAN check and trap rules |
| 16 | 20 | Lookup: forwarding table, learning, aging and flooding |
| 17 | 23 | Receive throughput measurement |
| 18 | 25 | Advanced TSN: per-stream filtering and policing |
| 19 | 26.1 | Results at a glance |
| 20 | 30.1 | Learnings and the way forward |
| 21 | 34 | Thank you |

Not in the deck (kept for the report and for questions): 3.1, 8, 9, 11, 12, 21, 22, 24, 26, 27, 28, 29, 30, 31, 32, 33.

---

## Part B: Slide-by-slide content

### Slide 1: Title

**On slide**
- Pre-Silicon Validation of an Automotive TSN Ethernet Switch
- with an Automated Test Framework
- Internship Project Presentation (End-Term Evaluation)
- Adarsh Kumar Malviya | 2023UEE1046
- Malaviya National Institute of Technology, Jaipur
- Internship at GlobalFoundries | 8 June 2026 to 31 December 2026

**Say:** "Good morning. My internship was in embedded validation. My work answered one question: how do you prove that the network switch inside a car chip works before the chip is made?"

---

### Slide 2: Contents

**On slide** (deck version)
01 Aim of the internship
02 Background: Ethernet, TSN and pre-silicon validation
03 Problem statement and objectives
04 Platform setup
05 Automated test framework
06 DMA engine validation
07 Switch validation along the frame path
08 Throughput and advanced TSN
09 Results
10 Learnings and the way forward

**Full version (not in the deck)**
01 Internship at a glance
02 Background: Ethernet, TSN and pre-silicon validation
03 Problem statement and objectives
04 Platform and the plan of work
05 Automated test framework
06 DMA engine validation
07 Switch validation along the frame path
08 Scaling up: throughput, platforms, emulator
09 Advanced TSN: per-stream filtering and policing
10 Results and issues found
11 Documentation and knowledge transfer
12 Learnings, future work and conclusion

---

### Slide 3.1: Internship at a glance (detailed)

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
- **Organisation:** GlobalFoundries, embedded software team for an automotive SoC
- **Role:** Embedded Systems Intern, validation of networking hardware
- **Duration:** 8 June 2026 to 31 December 2026 (about 7 months)
- **What I owned:** the validation of the Ethernet switch and its DMA engine, from test plan to test code, test runs and issue reports
- **Tools:** bare-metal C on RISC-V, CMake, GCC toolchain, Python 3, Scapy, Wireshark, pktgen, Git, FPGA tool flow

Four numbers (put in four boxes):
- **220+** test cases planned
- **3** hardware platforms
- **10+** hardware issues reported to the IP vendor
- **8+** technical documents written

**Say:** "I was the owner of one block of the chip, the Ethernet switch. These four numbers are what you will see at the end of this talk."

---

### Slide 3.2: Aim of the internship

> **In the deck.** This replaces slide 3.1 in the deck.

**On slide**

Top: a simple block diagram of the MCU with its IPs. Highlight the Ethernet switch box.

```
+---------------------------- Automotive MCU (SoC) ----------------------------+
|  RISC-V cores   On-chip memory (SRAM, MRAM)   Clocks, timers, watchdog        |
|  UART   SPI   I2C   GPIO   CAN / CAN-FD   PWM   ADC   DMA                     |
|  [ Ethernet Switch IP (TSN) + DMA ]  <-- Networking team  <-- my work         |
+------------------------------------------------------------------------------+
```

- **The project:** my company was developing an **automotive microcontroller (MCU)**. It has many IPs: RISC-V processor cores, memories, UART, SPI, I2C, CAN, timers, DMA and an **Ethernet switch IP**.
- **Many IPs come from third-party vendors.** Each IP must be proven to work inside the full chip, with its driver, before the chip is made.
- **My team:** the **networking team** was in charge of the Ethernet switch IP: its integration into the MCU, its software driver and its validation.
- **My aim:** to **validate the Ethernet switch and its DMA engine before silicon**: write the test plan, build the test automation, run the tests on the pre-silicon platforms and report the issues found.
- **Duration and role:** 8 June 2026 to 31 December 2026, Embedded Systems Intern.

**Say:** "A car MCU is like a small city of IPs. My team owned one building in that city, the Ethernet switch. My job was to prove that this building works before the city is built in silicon."

---

### Slide 4: Introduction: Ethernet and the switch

**On slide**
Left column: OSI model, layers 7 to 1. Highlight layers 1 and 2.
"This work lives in layers 1 and 2: PHY and Ethernet switch."

- **Ethernet switch:** receives a frame on one port, looks up the destination MAC address in its forwarding table and sends it out of the right port. Unknown destinations are flooded to all ports.
- **DMA engine:** the link between the switch and the on-chip processor. Received frames are written into memory (ingress). Frames built by software are transmitted (egress).
- **PHY:** the chip that puts bits on the copper wire. The switch talks to it over MDIO.

**Diagram:** reuse Sample 1, slide 3 (OSI model column).

**Say:** Keep this short. The panel may be from any branch, so explain a frame, a port and a MAC address in one sentence each.

---

### Slide 5: Why cars need Time-Sensitive Networking (TSN)

**On slide**
- A modern car has many ECUs: cameras, radar, brakes, steering, infotainment. They are moving from CAN to Ethernet for more bandwidth.
- Normal Ethernet is "best effort". A brake command can wait behind a video frame.
- **TSN** is a set of IEEE 802.1 standards that give Ethernet guaranteed, predictable latency:

| Standard | What it does |
|---|---|
| 802.1Q (VLAN) | separates traffic into virtual networks with priorities |
| 802.1Qci | per-stream filtering and policing: block a stream that misbehaves |
| 802.1Qav | credit-based shaper: limits the bandwidth of a traffic class |
| 802.1Qbv | time-aware shaper: opens and closes queues on a fixed time schedule |
| 802.1CB | frame replication and elimination: sends a frame on two paths for safety |
| 802.1Qbu | frame preemption: an urgent frame interrupts a long frame |

- The switch I validated is a **1 Gb/s TSN switch** inside an **automotive SoC**, with a CAN gateway and two DMA ports to the processor.

**Diagram:** reuse Sample 2, slide 6 (text only, remove the vendor name).

---

### Slide 6: Why validate before silicon

**On slide** (key points only, no sentences)

Top: four chevrons. The middle two are dark, with a line under them: "my tests ran here".
```
RTL design  →  FPGA prototype  →  Emulator  →  Silicon
hardware as code   real traffic      full chip     final chip
```

Bottom left, **Why test before silicon:**
- Making a chip: months, high cost
- Late bug: new silicon spin
- Same tests reused on silicon

Bottom right, two small boxes:
- **FPGA prototype:** fast; real Ethernet cables
- **Emulator:** exact full chip; slow

Bottom line: **Bug before silicon** → a bug report  |  **Bug after silicon** → a new chip

**Say:** "Making a chip takes months and costs a lot, so the design is first run on an FPGA and on an emulator. The FPGA is fast and has real cables; the emulator is the exact chip, but slow. Finding a bug at this stage costs a bug report. Finding it after silicon can cost a new chip."

---

### Slide 7: Problem statement and objectives

**On slide**

**Problem**
The switch and DMA engine ran on the FPGA, but every test needed a person to send traffic from a PC, read the console and judge the result by hand. No test plan, no repeatable end-to-end automation and no results tracking existed. The IP also came from a third-party vendor, so its behaviour had to be checked against its manual and the IEEE standards.

**Objectives**
01 **Bring up the link:** configure the Gigabit PHY over MDIO, auto-negotiate with the PC.
02 **Write the test plan:** every feature of the DMA engine and the switch as a test case with a clear pass criterion.
03 **Build the framework:** a test on the FPGA asks the PC to send or capture traffic and gets the result back.
04 **Validate:** DMA engine, Layer-2 switching, statistics, then advanced TSN features.
05 **Scale:** run the full suite unattended on three platforms and on every new IP release.
06 **Report:** issues to the IP vendor, results in the test plan, documents for the team.

**Diagram:** reuse Sample 1, slide 4 and add objectives 02, 05 and 06.

---

### Slide 8: Where the switch sits in the SoC

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
- The switch is in the **connectivity block** of the SoC, next to UART, SPI and CAN-FD.
- Its two DMA ports connect the switch to the SoC memory.
- The RISC-V processor configures the switch over a register bus.

**Diagram:** reuse Sample 2, slide 4. Remove the SoC code name and the vendor name. Call it "Automotive SoC" and "TSN Switch Subsystem".

---

### Slide 9: Inside the TSN switch subsystem

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
- **Register interface:** the CPU configures everything through registers.
- **Two stream DMA engines:** move frames between the switch and CPU memory.
- **Switch core:** parsing, lookup, VLAN, policing, queues and scheduling.
- **Three Ethernet MACs:** each with a converter to the PHY interface (RGMII / SGMII).
- **MDIO:** manages the PHYs.
- **CAN gateway:** carries CAN traffic over Ethernet.

**Diagram:** reuse Sample 2, slide 5 (subsystem block diagram). Optional: Sample 2, slide 27 (inside the switch IP) as a backup slide. Remove the vendor manual number in the footer of slide 27.

**Say:** "Each box here is one area of my test plan."

---

### Slide 10: Platform setup

**On slide**
FPGA prototyping board:
- RISC-V processor: runs the C test program
- Memory: frame buffers and queue entries
- UART 0: console log; UART 1: test commands
- DMA engine, switch IP, ports 0 to 3, Gigabit PHY (TI DP83865)

Linux PC:
- Python test agent: pyserial, Scapy, tshark
- pktgen: kernel traffic generator
- Wireshark: capture and inspection

Links: UART cable, Ethernet at 1 Gb/s.
"FPGA side: bare-metal C, CMake, RISC-V GCC. PC side: Python 3."

**Diagram:** reuse Sample 1, slide 5 (platform diagram). It is already safe.

---

### Slide 11: Plan of work: six months on one page

> **Not in the deck. Keep this content for the report and for questions.**

**On slide** (timeline, left to right)

| Period | Work |
|---|---|
| June to July | Ramp-up: IP manuals, driver code, bare-metal C on RISC-V, FPGA flow. PHY bring-up and PHY tests. |
| July to August | Test plan for the DMA engine and the switch. UART command protocol and PC traffic agent. |
| August to September | DMA engine tests: ingress, egress, queues, interrupts, recovery. |
| September to October | Layer-2 switch tests: forwarding table, learning, aging, flooding, VLAN, trap rules. First issues reported. New IP releases. |
| November | Forwarding modes, mirroring, statistics counters, register tests, throughput, unattended regression. Second FPGA platform. |
| December | Hardware emulator bring-up, advanced TSN (stream filtering and policing) test plan and tests, documentation, knowledge transfer. |

**Say:** Check the months against your own memory before the talk. The order is right; the exact month borders are approximate.

---

### Slide 12: How I worked: from a feature to a test

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
1. Read the register map and the IP manual. Understand what each bit is for.
2. Separate the **standard behaviour** (IEEE 802.1Q, general L2 switching) from the **vendor-specific behaviour**.
3. Follow the path of a frame through the switch and connect the tables (forwarding, VLAN, trap) to the steps.
4. Write a test case for each step and each combination. Example: tagged or untagged at ingress × tag kept or stripped at egress = 4 test cases.
5. **Do not think about feasibility while writing test cases.** That biases you towards tests made to pass.
6. Give each test an ID, a description of its motive and a pass criterion.
7. Code the test, run it on FPGA, then on the emulator.
8. On a failure, decide: test bug, driver bug or hardware bug? For a hardware bug, write a small reproducer and report it.
9. Update the result in the test plan.

**Say:** "This is the method I used for every feature. It is also what I handed over to the team at the end."

---

### Slide 13: Automated test framework: how it works

**On slide**
- The test on the FPGA is the **master**. It tells the PC what traffic to send or capture, then checks the result itself.
- The PC is a simple **traffic agent**. It builds frames with Scapy and counts frames on its network cards.
- Two UARTs: one for the console log, one for commands. Two Ethernet links to two switch ports.

**Diagram:** reuse Sample 2, slide 14 (board + PC diagram). Rename "R-SoC" to "FPGA board" and "AVV Test Runner" to "Test runner".

---

### Slide 14: The command protocol

**On slide**
Two flows side by side:

**Egress test (board sends)**
Board: `<test ID>` → PC: `capture started` → frames: DMA queue → switch port → PC network card → Board: `return count, <port>` → PC: `<frames captured>` → Board: `end test` → PC: `<test ID> done`

**Ingress test (PC sends)**
Board: `<test ID>` → PC: `ready` → Board: `<port>, <frames>, <size>, <class>, <VLAN>` → PC sends frames with Scapy → PC: `<frames sent>` → Board counts frames in memory and asserts

- **Synchronisation:** capture starts before transmit and settles before stop, so no frame is missed.
- **Timeouts:** every wait is bounded. If the PC does not reply, the test fails cleanly and the run continues.
- **Dual port:** every request and count carries the port number.

**Diagram:** reuse Sample 2, slide 15 (protocol sequence). It is safe after the rename.

---

### Slide 15: Why the framework was needed, and how it scaled

**On slide**

| | Before: manual | After: automated |
|---|---|---|
| Egress | frames from the FPGA checked by hand on the PC | PC counts frames, board checks the count |
| Ingress | frames crafted and sent by hand for each test | frames for each test defined once in the script |
| Timing | hard to send frames while the FPGA waits | board tells the PC when to send |
| Speed | one test at a time | full suite from one command |

Regression flow (bottom of the slide):
```
Build test image → Queue on shared FPGA → Run (board + PC agent) → UART log with pass/fail → Results written into the test plan
```
- One shared PC script for every board host.
- Results go into the test plan sheet from the run log, with a script.

**Diagram:** combine Sample 2, slide 16 (before/after table) and slide 25 (regression pipeline). Remove "FRQ", "tests_avv", "R-SoC".

---

### Slide 16: How the DMA engine moves frames

**On slide**
- Memory holds one **ring buffer per queue** (receive queues and transmit queues).
- **Ingress:** switch → memory. The DMA adds a descriptor, then the frame.
- **Egress:** memory → switch. The DMA reads the descriptor, then the frame.
- **Queue state:** base, size, read and write pointers, ready flag, per queue.
- The CPU sets up the queues, gets the receive interrupt and reads or writes frames in memory.
- One receive queue: `desc | frame 1 | desc | frame 2 | desc = 0 (end marker) | free`

**Diagram:** reuse Sample 2, slide 10 (SDMA diagram). Rename "SDMA" to "Stream DMA". Remove memory names (SRAM / UTCM / DTCM) or write "on-chip memory".

---

### Slide 17: DMA engine: what was validated

**On slide**

| Area | Tests |
|---|---|
| Transmit (egress) | single frame, sizes 64 to 1522 bytes, queue wraparound, disabled queue |
| Transmit recovery | queue halt on error and recovery, wrong CPU-port setting drops the frame |
| Receive modes | polling and interrupt modes, all 8 traffic classes |
| Receive data | frame sizes, queue wraparound, descriptor correctness, data matches what was sent |
| Queue limits | queue full and recovery, disabled queue drops frames |
| Robustness | long-duration receive, long-duration transmit and receive, all ports at the same time |

- **28 test cases**, about **90%** passed on FPGA.
- **How a test checks itself:** receive: PC sends N frames, firmware counts what reached memory. Transmit: firmware sends N, PC capture count comes back over UART.

**Diagram:** merge Sample 1, slide 8 and Sample 2, slide 9.

---

### Slide 18: The switch frame path: one picture

**On slide**
```
Port N in → Parser → VLAN check → Trap rules → Forwarding table lookup → Forward mode / mirror → Queues → Scheduler → VLAN tag on egress → Port M out
                                                   ↑ learning and aging                         statistics at every stage
```
- I followed this path and wrote tests for every step.
- The next two slides go through **ingress** and **lookup**. Egress (forward modes, mirroring, tagging, counters) is covered in one sentence when you speak.

**Say:** "This is the map of the switch section. Every test in the next slides sits at one box here."

---

### Slide 19: Ingress: VLAN check and trap rules

**On slide**
- **VLAN check:** each port accepts tagged only, untagged only or both. Untagged frames get the port default VLAN (PVID) and priority. A frame that is not accepted is dropped.
- **VLAN to FID:** the VLAN ID selects the forwarding database the lookup uses.
- **Trap rules (in priority order):** Ethertype, MAC address, LLC, VLAN. A match sends the frame to the trap destination (for example the CPU) and skips the lookup.

Tests: acceptable frame types (6 combinations), port defaults, priority-tagged frames, VLAN table add / remove / flush, trap rule capacity, miss, remove, trap-all per port, multiple rule match priority.

**Diagram:** reuse Sample 2, slide 12. It is safe.

---

### Slide 20: Lookup: forwarding table, learning, aging and flooding

**On slide**
- **Forwarding table (FDB):** the destination MAC is hashed into two tables, with a small CAM for collisions. Two banks (A and B) allow updates while the switch runs.
- **Hit:** forward to the entry's ports. **Miss:** flood, or drop if flooding is off.
- **Learning:** a new source MAC goes into a learning FIFO; the CPU adds the entry. A known MAC on a new port moves the entry.
- **Aging:** every period, entries not seen recently are removed. Static entries stay.
- **Flooding:** separate controls for unknown unicast, unknown multicast and broadcast, per port and per VLAN.

Tests: insert and remove in tables and CAM, capacity, hash collisions, hash setup, learning FIFO fields and full FIFO, MAC move, duplicates, aging, bank switch, known and unknown forwarding, flood masks, VLAN-scoped flooding.

**Diagram:** reuse Sample 2, slide 13. It is safe.

---

### Slide 21: Egress: forward modes, mirroring, VLAN tag and statistics

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
- **Forward mode:** store-and-forward (check the full frame first) or cut-through (start sending early for lower latency).
- **Port disable:** drop frames on a port; CPU frames can bypass.
- **Mirroring:** copy receive or transmit traffic of a port to a monitor port.
- **VLAN tag on egress:** keep, strip or insert the tag per port; priority-tagged mode.
- **Statistics counters:** at three places: receive MAC (bytes, unicast, multicast, broadcast, errors, drops), queues (enqueued, dropped, sent), transmit MAC.

**Diagram:** reuse Sample 2, slide 31. It is safe.

---

### Slide 22: Register-level validation

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
- Before testing behaviour, check the registers themselves:
  - reset default values
  - read / write access
  - write-only and read-only fields
  - strobe bits that clear themselves
  - reserved fields
- Done for every sub-block of the switch (about 25 blocks: parser, lookup, policing, gates, queues, shapers, statistics, time sync and more).
- A register audit on a new IP release found fields whose real access type did not match the documentation, and registers that had moved address.

**Diagram:** reuse Sample 2, slide 26 (grid of sub-blocks).

---

### Slide 23: Receive throughput measurement

**On slide**
- **Goal:** how much receive traffic the DMA engine can move into memory without dropping frames, and how that depends on frame size.
- Pipeline: `pktgen on PC → network card → switch port → CPU port → DMA engine → firmware counters`
- Sweep: frame sizes 64, 128, 256, 512, 1024, 1518 bytes; offered rate stepped up to line rate; fixed time per step; one script runs the whole sweep and writes the table.
- **What it shows:** whether the receive path is limited by frames per second (CPU and queue handling) or by bytes per second (bus bandwidth). Large frames reached close to line rate on the test link; small frames are limited by per-frame processing.

**Diagram:** reuse Sample 1, slide 10 (pipeline and sweep table).

**Say:** Check your own sweep numbers before the talk. You told me large frames reached about 97 Mb/s on a 100 Mb/s link with the earlier code; use your measured table if you have it.

---

### Slide 24: Three platforms and many releases

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
Platforms:
- **FPGA prototype 1** (main platform, real PHYs and cables)
- **FPGA prototype 2** (a second SoC configuration)
- **Hardware emulator** (full chip, cycle-exact, very slow)

The IP vendor delivered **three RTL releases** and **three driver releases** during the internship. The full suite was re-run on every release.

Bringing the suite up on the emulator:
- PHY addresses on the emulator were different: the PHY probe failed until the board configuration was fixed.
- The test image was larger than the emulator memory: buffers were moved and resized.
- The emulator is about 10 to 100 times slower: waits and timeouts had to be raised.
- The PC traffic agent was set up to run next to the emulator, so the same tests run unchanged.

**Diagram:** reuse Sample 2, slide 29. Replace platform names and release numbers with "Release 1, 2, 3".

---

### Slide 25: Advanced TSN: per-stream filtering and policing (802.1Qci)

**On slide**
- **Why:** in a car, one faulty ECU can flood the network. Per-stream policing stops one bad stream from hurting the others.
- **Path of a frame:**
```
Stream identification → Stream filter → Stream gate → Flow meter → forward or drop
(which stream is this?)  (max frame size) (open or closed now?) (rate within limit?)
```
- **Stream identification:** match rules on MAC, VLAN and priority give the frame a stream handle.
- **Stream filter:** maximum frame size, selects a gate and a meter.
- **Stream gate:** opens and closes on a time schedule (gate control list); can change the frame priority.
- **Flow meter:** two token buckets (committed and excess rate). Frames are marked green, yellow or red; red is dropped.
- **Per-filter counters:** matched, passed and dropped at each stage.
- **Work done:** a test plan of **55 new test cases** for this feature, tests coded and run for the first part, and questions on unclear behaviour sent to the IP vendor.

**Say:** "This was my December work. It is a step from 'does the switch forward a frame' to 'does the switch protect the network'."

---

### Slide 26.1: Results at a glance

> **In the deck.** This one slide replaces slides 26 to 29 in the deck.

**On slide** (four boxes, one number and one line each)

| | |
|---|---|
| **220+ test cases planned** | DMA engine, Layer-2 switch, statistics, registers, TSN policing and throughput |
| **140+ executed, 130 passed on FPGA** | the same suite also ran on a second FPGA platform and on the hardware emulator |
| **10+ hardware issues reported** | to the IP vendor, with a small test that shows each issue; most were fixed in later releases |
| **8+ technical documents** | switch fundamentals, DMA, VLAN, statistics, emulator setup, automation guide, plus a knowledge-transfer session for the team |

**Say:** "These are the results in one page. I can give the details of any box if you ask." Keep the details of slides 26 to 29 ready for questions.

---

### Slide 26: Results: test execution summary

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**

| Block | Test cases planned | Passed on FPGA | Passed on emulator |
|---|---|---|---|
| DMA engine | 28 | 25 | 21 |
| Switch (L2, VLAN, trap, forward modes, statistics, registers) | 134 | 105 | 94 |
| Advanced TSN (stream filtering and policing) | 55 | in progress | not started |
| Throughput benchmarks | 6 | in progress | not started |
| **Total** | **220+** | **130** | **115** |

- Failures are mostly from confirmed hardware issues (next slide), not from test bugs.
- Some tests are blocked by a known link-speed limit of the FPGA board.

**Say:** If you want to show fewer exact numbers, change the table to percentages: "about 90% pass on FPGA for the planned basic features".

---

### Slide 27: Issues found and reported

> **Not in the deck. Keep this content for the report and for questions.**

**On slide** (categories only, no release names or IDs)

| Area | Kind of issue found |
|---|---|
| DMA receive queues | a disabled queue still accepted frames; a frame after a queue reset had a corrupted header |
| DMA interrupts | the receive interrupt is a short pulse, so a level-triggered interrupt setting misses it |
| Forwarding table | the lookup read only one table bank |
| Trap rules | one rule slot was never evaluated; rule priority not followed; tagged frames not matched |
| VLAN | priority-tagged frames kept VLAN 0 instead of the port default (deviation from 802.1Q) |
| Flooding to CPU | the "send to CPU" option reached only one of the two CPU ports |
| Statistics | multicast and broadcast frames on the CPU port were counted as unicast |
| Cut-through mode | frame corruption at one port speed combination |

- **10+ issues** reported to the IP vendor with a small reproducer test.
- **Most were fixed** in the next IP releases, and the fix was confirmed by re-running the suite.

**Say:** Describe these as "kinds of issues". Do not name the vendor, the release or the ticket numbers.

---

### Slide 28: Case study: one bug from symptom to root cause

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
1. **Symptom:** receive tests passed in polling mode but sometimes hung in interrupt mode.
2. **First question:** test, driver or hardware? The same frame reached memory, so the DMA worked. Only the interrupt was missing.
3. **Look closer:** read the interrupt status register in a loop and read the hardware design. The DMA drives the interrupt line high for only **one clock cycle** per frame.
4. **Root cause:** the interrupt controller was set to **level-triggered**, so it can miss a one-cycle pulse.
5. **Fix:** set it to **edge-triggered**. Interrupt-mode tests passed every time.
6. **Result:** documented the finding and the correct setting for the driver team.

**Say:** "Hardware in the loop means the console is your only window. This bug taught me to isolate one layer at a time."

---

### Slide 29: Documentation and knowledge transfer

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
Documents written for the team:
- L2 switch fundamentals: learning, flooding and forwarding, step by step
- Forwarding table design: two banks, CAM, hashing, learning and aging
- VLAN handling in the switch
- DMA engine: descriptor format, queues, driver flow
- Forward modes and mirroring
- Statistics counters
- Hardware issues found during validation
- Emulator bring-up, configuration and known issues
- PC-side automation scripts: overview and setup

Knowledge transfer:
- A KT session for the team: open work, code flow, test plan, method, where to start, roadmap.
- A step-by-step guide "from a feature to a test" (slide 12).

**Diagram:** reuse the documentation half of Sample 2, slide 18.

---

### Slide 30.1: Learnings and the way forward

> **In the deck.** This one slide replaces slides 30 to 33 in the deck.

**On slide** (three columns, three short points each, one line at the bottom)

| Challenges | Learnings | Future work |
|---|---|---|
| New to embedded and to Ethernet at the start | How a TSN switch handles a frame, step by step | Finish stream filtering and policing (802.1Qci) |
| No view inside the hardware: only counters and captures | Automate early: it pays back on every new release | Shapers and time-aware scheduling (802.1Qav, Qbv), with time sync (PTP) |
| The IP changed during the project: three hardware releases | Separate test, driver and hardware bugs; report them so others can reproduce them | Run the full suite on the emulator, then on the first silicon |

Bottom line: "The switch was tested automatically, step by step along the frame path, on every platform and on every release, before silicon."

**Say:** Spend about one minute on this slide. The details are in slides 30 to 33 if the panel asks.

---

### Slide 30: Challenges

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
- **Ramp-up:** new to embedded. First weeks on IP manuals, driver code, bare-metal C on RISC-V, the serial console and the FPGA tool flow.
- **No view inside the hardware:** only counters, frame captures and register dumps. A failure may be hardware, driver or test.
- **A moving target:** the IP changed during the project: three hardware releases and three driver releases. Every release needed a full re-run.
- **Documentation gaps:** when the manual and the hardware did not agree, I had to read the hardware design source to find the truth.
- **Slow and shared platforms:** shared FPGA boards with a booking queue, and an emulator that runs at a small fraction of real speed.
- **Board limits:** some link speeds did not work on the FPGA board, so some tests were blocked.

---

### Slide 31: Learnings

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**

Technical
- How a TSN switch handles a frame: VLAN check, trap, lookup, learning, aging, forwarding, mirroring, tagging, counters, policing.
- DMA, descriptor rings and interrupts at the register level.
- Test design: one test per step of the frame path, a clear motive and a pass criterion for each.
- Automation early pays back on every new release.
- Read the design source when the documentation and the hardware disagree.

Professional
- Git branches, pull requests and code review.
- Bug reports that the vendor can reproduce: short, specific, with a reproducer.
- Writing documents and handing over work so that others can continue it.

**Diagram:** reuse the learnings column of Sample 1, slide 11 and Sample 2, slide 21.

---

### Slide 32: Future work

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
01 Finish per-stream filtering and policing tests (802.1Qci)
02 Traffic classes and queue scheduling (strict priority, ETS)
03 Credit-based shaper (802.1Qav)
04 Time synchronisation (PTP), then the time-aware shaper (802.1Qbv)
05 Frame replication and elimination (802.1CB)
06 Congestion management and frame preemption (802.1Qbu)
07 Run the full suite on the emulator, then on the first silicon

**Diagram:** reuse Sample 2, slide 23.

---

### Slide 33: Conclusion

> **Not in the deck. Keep this content for the report and for questions.**

**On slide**
- Built an **automated test framework** where a test on the FPGA drives a PC traffic agent. The full suite runs from one command, unattended.
- Wrote and ran a **test plan of 220+ test cases** for the DMA engine and the TSN switch.
- Validated the design on **three pre-silicon platforms** and across **three hardware releases**.
- Found and reported **10+ hardware issues** before silicon. Most were fixed by the vendor.
- Started validation of **advanced TSN features**, and **handed over** the work with documents and a KT session.

**Say:** "Back to the question at the start: you prove the switch works before the chip exists by testing every step of the frame path, on every platform, automatically, and on every new release."

---

### Slide 34: Thank you

**On slide**
- Thank you
- Questions
- Adarsh Kumar Malviya | 2023UEE1046 | MNIT Jaipur

---

### Backup slides (show only if asked)

- **B1: Inside the switch IP** (Sample 2, slide 27, without the vendor manual number)
- **B2: Full list of switch features validated** (Sample 2, slide 11 table: FDB, hashing, learning, aging, forwarding, VLAN, trap, FMR, statistics)
- **B3: PHY bring-up:** MDIO configuration, auto-negotiation, link-down detection, status and register access tests
- **B4: Example test case:** one row of the test plan (ID, name, motive, pass criterion) and the short C test it became

### Likely questions and short answers

- **Why not test in simulation only?** Simulation is too slow for millions of frames and has no real PHY or cable. FPGA gives real traffic; the emulator gives the exact full chip.
- **How do you know a failure is a hardware bug?** Reproduce with a minimal test, check the counters at each stage, compare with the standard and the design source, then report.
- **What is your own code?** The test plan, the FPGA test code for the DMA and switch, the PC traffic agent, the regression and results scripts, the documents.
- **What is TSN used for in a car?** Cameras, radar, brakes and steering share one network; TSN keeps the critical traffic on time.
- **Why RISC-V?** It is the processor in this SoC; the tests run bare-metal on it.

---

## Part C: Full list of your work (for you only, not for slides)

This list uses internal names. Use it to prepare and to answer questions. Do not show it.

### C.1 PHY bring-up
- PHY tests in `tests/tests_baremetal/src/test_phy.c` and `test_phy_bringup.c`: probe, reset, auto-negotiation, link-down detection, status and configuration reporting, register access. Merged to `dev`.
- TI DP83865 on the proFPGA Ethernet daughterboard: MDIO, strapping, RGMII/GMII behaviour.
- Fix in review: AVV-only PHY driver set moved out of shared `cco_config.h` defaults into the AVV CMake target (`cco874_baremetal`).

### C.2 Test plan (BB_SDK_AVV.xlsx)
- Authored the SDMA sheet (28 tests, SDMA_AVV_000 to 027) and the TSN Switch sheet (SWITCH_AVV_000 to 188 + SWITCH_BENCH_001 to 006, 195 entries).
- Dashboards per platform (P-SoC FPGA, R-SoC FPGA, ZeBu, Silicon) and feature coverage table.
- Current counts: SDMA R-SoC 25/28 pass, ZeBu 21 pass. Switch R-SoC 105 pass, 16 fail, 11 blocked; ZeBu 94 pass, 12 fail; P-SoC 51 pass, 6 fail.
- `/update-test-plan` skill: fills the R-SoC column from an FRQ run's UART log.

### C.3 Automated test framework
- `tests/tests_avv/scripts/test_automation.py` and `test_automation.sh`: Scapy, pyserial, tshark; two UARTs; dual-port requests (`return count,<port>`).
- FRQ (FPGA Run Queue) runs on btc804 / btc805; fast SRAM load via JTAG-AXI.
- Confluence page "AVV PC-side automation scripts: Overview and Setup".

### C.4 SDMA tests
- `avv_sdma_ingress.c`, `avv_sdma_egress.c`: egress single / sizes / wraparound / disabled / halt-recovery / CPU-port misconfig; ingress polling and interrupt, 8 TCs, sizes, wraparound, descriptors, exhaustion and recovery, disabled queue, long-duration RX and TX+RX, all ports.

### C.5 Switch tests
- `avv_fdb.c`, `avv_learning.c`, `avv_vlan.c`, `avv_trap.c`, `avv_fmr.c`, `avv_statistics.c`: FDB banks A/B, CAM, flush, hash collisions, hashing, VID2FID, learning FIFO, MAC move, aging, bank switch, forwarding, flooding, to-CPU override, VLAN ingress/egress (AFT, PVID, priority tags, keep/strip/insert, membership), trap rules (Ethertype, MAC, LLC, VLAN, trap-all, priority, tagged LLC), FMR (CTF, port disable, CPU bypass, RX/TX mirroring), statistics (11 drop categories, ingress/egress/queue counters).
- Register tests SWITCH_AVV_000 to 003 (reset, R/W, strobe, reserved) across all submodules; register audit branch `test/reg-audit-723_0_005`.
- `switch_benchmark.c`: RX throughput sweep with pktgen.

### C.6 Issues found (Comcores Jiras and AVV Findings page)
- SDMA: disabled ingress queue does not drop; ingress needs 8 KB free (queue must exceed 8 KB); header corrupted after queue reset; ingress IRQ is a one-clock pulse (needs EDGE_RISING on APLIC); SW_READ_PTR end-of-frame issue on 722.
- Switch: FDB lookup ignores BANK_B (722); FDB flush does not clear CAM; TRAP_LLC_2 never evaluated; Ethertype trap on tagged frame also goes to FDB destination; LLC trap misses tagged frames; VLAN trap beats higher-priority Ethertype rule; MC/BC to-CPU override goes to port 5 only; PORT_STATE CPU exemption only for SDMA 1; priority-tagged frame keeps VID 0; CAN gateway echoes multicast; CPU-port MC/BC counted as unicast; CTF corruption at 100M to 100M.
- PSFP questions filed (Dec 22): CB BANK_SWITCH purpose, flow meter colour / DEI, PCP2TC source PCP, fmi_drop conditions. Pending: GCL cycle-time mismatch, coupling flag only in colour-aware mode, QCI STI delete and match_rule_remove. RTL reads: SFI pass counters, CB sub-hash table-0 only.

### C.7 Platforms and releases
- R-SoC FPGA (btc804 / btc805), P-SoC FPGA (006 bitfile, RGMII / GMII), ZeBu (mipseph802, emu_run.sh, RGMII 100).
- RTL drops 722_0_003, 723_0_005, 723_0_006 (007 pending); driver drops 874_3_006, 874_3_007, 874_0_007.
- 100M investigation on R-SoC: clock tree, xMII converter, TX/RX speed matrix (RGMII: 100M both ways, 1G RX only, 10M TX only).
- ZeBu bring-up: MDIO addresses {0,1,2}, image over the 512 KB SRAM limit, SRAM_1 power rule, longer waits, `FW DONE` marker, PC listener modes. Branch `feat/zebu-networking-bringup`.

### C.8 PSFP (802.1Qci) work, December
- Test plan SWITCH_AVV_134 to 188: CB lookup hashing and insert/remove, QCI STI, TPU enable and exemptions, SFI, FMI (CBS/EBS, CIR/EIR, MAFRE, DOY, CF, CM, DEI marking), SGI and stream gate GCL, SFI statistics.
- RTL reading of TPU enable, CIR/EIR units, TSS 96b / 16b ToD trackers.
- PSFP document draft for the team.

### C.9 Documents and handover
- Confluence: L2 Switch Fundamentals, FDB Design, VLAN Handling, SDMA, FMR, Statistics Counters, AVV Findings, Comcores Jira Responses, ZeBu bring-up, Networking test logs, automation scripts README, bitfile releases row.
- KT plan and KT session (Dec 15): `kt.md` with branches, open issues, method, roadmap of 9 TSN features.
- Code clean-up for review (statement style, comments, TEST_LOG_INFO), PRs into `dev`, cherry-picks and rebases.
- Final internship presentation at the company (Sample 2).

---

## Part D: Words to remove before reusing Sample 2 diagrams

| In Sample 2 | Use in college deck |
|---|---|
| Comcores, cco874, 874-00028 | the IP vendor / switch IP (or remove) |
| BumbleBee, BB1.0, BB2.0 | automotive SoC / later release |
| R-SoC, P-SoC | FPGA prototype 1 / FPGA prototype 2 |
| ZeBu | hardware emulator |
| 722_0_003, 723_0_005, 874_3_006 and similar | Release 1, 2, 3 |
| BB_SDK_AVV.xlsx, AVV, FRQ, tests_avv | test plan, test suite, FPGA run queue |
| Confluence, Jira | team documents, issue reports |
| Mentor name | keep only if your college asks for it |
| SRAM / UTCM / DTCM | on-chip memory |

Exact test counts and pass counts are in slides 3, 17 and 26. If you think these are internal, change them to rounded numbers or percentages.
