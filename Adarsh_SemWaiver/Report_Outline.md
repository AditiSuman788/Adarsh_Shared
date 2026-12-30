# End-Term Report Outline

**Title:** Pre-Silicon Validation of an Automotive TSN Ethernet Switch with an Automated Test Framework
**Type:** Training Seminar Report, Summer and Semester Internship at GlobalFoundries
**Author:** Adarsh Kumar Malviya (2023UEE1046), Department of Electrical Engineering, MNIT Jaipur
**Submitted to:** Dr. Anil Swarnkar
**Format:** Times New Roman 12, 1.5 line spacing (college guidelines). Preliminary pages in roman numerals, main body in arabic numerals.
**Target length:** about 30 to 35 pages of main body (the mid-term report had 18 pages)

---

## How this report relates to the mid-term report and the presentation

- The mid-term report had 6 chapters: Introduction, Company and Architecture, Work Done in 4 phases, Engineering Concepts, Results and Learning, Conclusion.
- This report keeps that structure, so the evaluator can see the progress. It adds:
  - a **Background and Literature** chapter (the guidelines ask for one): Ethernet switching, IEEE 802.1Q, TSN and pre-silicon validation.
  - a **Methodology** chapter: how a feature becomes a test.
  - the work done **after the mid-term**: statistics, forward modes, register tests, regression at scale, the second FPGA platform, the emulator, stream filtering and policing (802.1Qci), issues found, documentation and handover.
  - **References** and **Appendices**.
- The chapter order follows the same story as `Presentation_Outline.md`: understand → build the tool → validate → scale → go further and hand over.
- Use the same confidentiality rules as the presentation (Part D of `Presentation_Outline.md`): no vendor name, no SoC code name, no platform code names, no release numbers, no ticket or page names.
- **Fix from the mid-term report:** section 5.1 of the mid-term report says "R-SoC FPGA platform". Write "FPGA prototype platform" in this report.

---

## Preliminary pages

| Page | Content |
|---|---|
| Title page | Same as the mid-term report. Update the title. |
| Offer letter / internship certificate | Use the completion certificate if you have it; otherwise the offer letter. |
| Candidate declaration | From `Report format.docx`, changed to a single author. The mid-term report did not have this page; the guidelines ask for it. |
| Acknowledgements | Reuse the mid-term text. Add thanks for the KT session and the team support during the emulator and TSN work. |
| Abstract | One paragraph: the problem, the method (framework + test plan + three platforms), the main findings (test counts, issues found), the conclusion. |
| List of contents | |
| List of figures | |
| List of tables | |
| List of abbreviations | TSN, PSFP, DMA, SDMA, FDB, CAM, VLAN, PVID, PCP, MAC, PHY, MDIO, RGMII, SGMII, UART, FPGA, RTL, SoC, ECU, CTF, FMR, FRER, CBS, TAS, PTP, KT and others |

---

## Chapter 1: Introduction

**1.1 Background**
What an Ethernet switch and its DMA engine do, in short. The move of cars from CAN to Ethernet, and why a car needs predictable latency. Why a chip is validated before silicon. Reuse and extend mid-term section 1.1.

**1.2 Problem Statement**
At the start, testing needed a person at the PC: no test plan, no automation and no results tracking. The IP came from a third party, so its behaviour had to be checked against its manual and the IEEE standards.

**1.3 Objectives of the Internship**
The six objectives from presentation slide 7: link bring-up, test plan, framework, validation (DMA, switch, TSN), scaling to platforms and releases, reporting and documentation.

**1.4 Scope of the Work**
What is in scope: the DMA engine, Layer-2 switching, statistics, registers, throughput, stream filtering and policing. What is not in scope: the other TSN features (shapers, time sync, FRER, preemption), which are listed as future work.

**1.5 Organisation of the Report**
One line per chapter. The guidelines ask for a chapter outline in the introduction.

---

## Chapter 2: Company and Internship Overview

**2.1 Company Overview**
Reuse mid-term section 2.1 (MIPS, a GlobalFoundries company; processor IP and custom silicon).

**2.2 Team and Role**
The company was developing an automotive MCU with many IPs; the networking team was in charge of the Ethernet switch IP. My role: an Embedded Systems Intern in the networking team, working on the validation of the switch and its DMA engine under the guidance of my mentor and manager.

**2.3 Internship Timeline**
A month-by-month table from June to December (presentation slide 11). Add a figure: a Gantt-style timeline.

---

## Chapter 3: Background and Literature Review

This chapter is new. It gives the theory that the evaluator needs to follow chapters 5 to 7.

**3.1 Ethernet Frames and the OSI Model**
Layers 1 and 2, frame format (destination MAC, source MAC, Ethertype, payload, FCS), frame sizes from 64 to 1522 bytes.

**3.2 Layer-2 Switching**
Based on the team's "L2 Switch Fundamentals" document (concepts only, no internal details):
- 3.2.1 The three basic operations of a switch: address learning, L2 forwarding, address ageing
- 3.2.2 Address learning: the forwarding table (FDB / ARL) is built from source MAC addresses (MAC, port, timestamp)
- 3.2.3 Forwarding decision: lookup hit (forward to one port, discard if it is the ingress port) and lookup miss (unknown unicast flooding)
- 3.2.4 Worked example: station A sends to station B (learn + flood), B replies (learn + forward)
- 3.2.5 Devices that never transmit (sensors, receive-only devices) and static entries
- 3.2.6 Address ageing: timestamps, the ageing task, a typical 300 s timeout, the device-move example
- 3.2.7 Store-and-forward and cut-through modes

**3.3 VLANs and IEEE 802.1Q**
The VLAN tag (TPID, PCP, DEI, VID), acceptable frame types, port default VLAN (PVID), priority-tagged frames, egress tag handling.

**3.4 Time-Sensitive Networking**
Why best-effort Ethernet is not enough for a car. A table of the TSN standards: 802.1Qci, Qav, Qbv, CB, Qbu, and PTP for time synchronisation.

**3.5 Per-Stream Filtering and Policing (802.1Qci)**
Stream identification, stream filters, stream gates, flow meters with two token buckets and green / yellow / red colour marking.

**3.6 DMA and Descriptor Rings**
Ring buffers, read and write pointers, descriptors, polling and interrupts, level-triggered and edge-triggered interrupts.

**3.7 Pre-Silicon Validation**
RTL, FPGA prototyping and hardware emulation: their speed, their accuracy and what each one is used for. Hardware-in-the-loop testing.

**3.8 Summary of the Literature**
Why the chosen problem is important: TSN switches are safety-relevant, so their behaviour must be proven against the standards before silicon.

---

## Chapter 4: Platform and System Architecture

**4.1 The Automotive SoC and the Switch Subsystem**
Where the switch sits in the SoC (presentation slide 8), the blocks of the switch subsystem (slide 9).

**4.2 Inside the Switch**
The frame path through the switch: parser, VLAN check, trap, lookup, forward mode resolution, queues, scheduler, egress tagging, statistics (slide 18). Figure from Sample 2, slide 27.

**4.3 The DMA Engine**
Queues, ring buffers, descriptor format, ingress and egress datapaths, queue state (slide 16).

**4.4 Validation Platforms**
FPGA prototype 1, FPGA prototype 2 and the hardware emulator. A table that compares their clock speed, Ethernet interface and use.

**4.5 Test Setup**
The FPGA board, the Linux PC, the UART and Ethernet links, the Gigabit PHY (slide 10). Reuse and extend mid-term section 2.3 and figure 2.2.

**4.6 Technology Stack**
Reuse mid-term section 2.4. Add the test-plan workbook, the shared FPGA run queue and the emulator tools.

---

## Chapter 5: Methodology

This chapter is new. It explains how the work was done, before chapter 6 explains what was done.

**5.1 From a Feature to a Test Case**
The 9-step method from presentation slide 12: read the register map, separate standard from vendor behaviour, follow the frame path, write every combination, give each test an ID, a motive and a pass criterion.

**5.2 Test Plan Structure**
The columns of a test plan row, the feature groups, the coverage dashboard, the result columns per platform.

**5.3 Self-Checking Test Design**
How a test checks itself: counts at the PC and at the board, counters at each stage, a negative control in each test.

**5.4 Failure Analysis and Issue Reporting**
How to decide between a test bug, a driver bug and a hardware bug. The minimal reproducer, the report to the vendor, the re-test on the next release.

**5.5 Development Workflow**
Git branches, pull requests, code review, code style rules.

---

## Chapter 6: Work Done: Implemented System

The mid-term report had phases 1 to 4. This chapter keeps them and adds phases 5 to 8 for the work done after the mid-term.

**6.1 Overview of the Work Phases**
A figure with all eight phases and a table with the focus and the main deliverable of each phase.

**6.2 Phase 0: PHY Bring-up**
MDIO configuration, auto-negotiation, link-down detection, status and register tests.

**6.3 Phase 1: PC–FPGA Command Protocol and Traffic Agent**
Reuse mid-term section 3.2. Add the dual-port protocol, the two UARTs and the ingress and egress sequence figures (Sample 2, slides 14 and 15).

**6.4 Phase 2: DMA Engine Test Suite**
Reuse mid-term section 3.3. Add the 8 traffic classes, the halt and recovery tests and the queue-limit tests.

**6.5 Phase 3: Layer-2 Switching Test Suite**
Reuse mid-term section 3.4 and extend it along the frame path:
- 6.5.1 Ingress: VLAN check and trap rules
- 6.5.2 Lookup: forwarding table, hashing, learning, aging and flooding
- 6.5.3 Egress: forward modes, port disable, mirroring and VLAN tagging

**6.6 Phase 4: Receive Throughput Measurement**
Reuse mid-term section 3.5. Add the measured results table and a chart of throughput against frame size.

**6.7 Phase 5: Statistics Counters and Register Validation**
Receive, queue and transmit counters, drop categories, clear operations. Register tests (reset values, access types, strobe bits, reserved fields) for every sub-block, and the register audit on a new release.

**6.8 Phase 6: Regression at Scale**
Unattended runs through the shared FPGA run queue, results written into the test plan from the run log, one shared PC script for all board hosts (Sample 2, slide 25).

**6.9 Phase 7: Multi-Platform Validation and Emulator Bring-up**
The second FPGA platform, the hardware emulator, re-runs on every RTL and driver release. The problems found while bringing the suite up on the emulator and how they were solved.

**6.10 Phase 8: Per-Stream Filtering and Policing (802.1Qci)**
The 55-test plan for this feature: stream identification, policing enable, stream filters, flow meters, stream gates and gate control lists, per-filter counters. The tests coded so far and the questions sent to the vendor.

---

## Chapter 7: Results and Discussion

**7.1 Test Coverage and Execution Summary**
A table per block and per platform: planned, executed, passed, failed, blocked. Compare with the mid-term numbers (138 planned, 107 executed, 101 passed) to show the progress.

**7.2 Issues Found and Reported**
The issue categories from presentation slide 27, with no release names or ticket numbers. How many were fixed in later releases.

**7.3 Case Study: The Missing Receive Interrupt**
The level-triggered and edge-triggered interrupt bug from symptom to root cause (presentation slide 28).

**7.4 Throughput Results**
The measured results and what they show about the receive path (frame-rate limit or bandwidth limit).

**7.5 Discussion**
What the results mean, compared with the standards in chapter 3. Which behaviour follows 802.1Q and where the IP deviates. The value of automation across releases. The limits of the work: the link-speed limits of the board, the blocked tests, the emulator speed.

**7.6 Documentation and Knowledge Transfer**
The documents written for the team (presentation slide 29), the KT session and the handover guide.

---

## Chapter 8: Learning Outcomes

**8.1 Technical Skills Gained**
Reuse mid-term section 5.2. Add TSN, 802.1Qci, register-level validation, emulator work and reading the hardware design source.

**8.2 Soft Skills Gained**
Reuse mid-term section 5.3. Add vendor communication, technical writing and knowledge transfer.

**8.3 Challenges Faced**
Presentation slide 30: ramp-up, no view inside the hardware, IP changes during the project, documentation gaps, slow and shared platforms, board limits.

---

## Chapter 9: Conclusion and Future Scope

**9.1 Conclusion**
The main findings and contributions in one page (presentation slide 33).

**9.2 Future Scope**
Finish 802.1Qci, then traffic classes and scheduling, Qav, PTP and Qbv, 802.1CB, congestion management and Qbu, the full suite on the emulator and then on silicon (presentation slide 32).

---

## References

One list, in the order of citation in the text (as the guidelines ask). Suggested sources, all public:
- IEEE 802.1Q (Bridges and Bridged Networks), including the Qci, Qav, Qbv and Qbu amendments
- IEEE 802.1CB (Frame Replication and Elimination for Reliability)
- IEEE 802.3 (Ethernet)
- MEF 10.3 (two-rate, three-colour flow meter)
- TI DP83865 datasheet and the TI AN-1263 design guide
- The RISC-V instruction set and privileged specifications
- Scapy, tshark and Linux pktgen documentation
- A textbook or survey paper on TSN for automotive networks

---

## Appendices

- **Appendix A:** Full list of test cases by feature (ID, name, motive in one line). Use generic IDs, not the internal ones.
- **Appendix B:** The command protocol: all commands and replies.
- **Appendix C:** One example test case: the test plan row and the C code it became.
- **Appendix D:** The full throughput sweep table.
