# Compact summary: Adarsh Kumar Malviya's internship (MIPS, a GlobalFoundries company, 2026)
scope: self-contained summary for small models; enough context to answer most questions, write a resume or CV, or draft KT without other files
see_also: 00_INDEX.md (full record in this folder), 13_achievements_metrics_skills.md, 08_findings_rtl_bugs_catalog.md, 14_open_items_handover.md

## 1. Profile
- Name: Adarsh Kumar Malviya. B.Tech Electrical Engineering (minor CSE), MNIT Jaipur (Malaviya National Institute of Technology), roll no. 2023UEE1046, CGPA 8.45. Competitive programming: LeetCode 2000+ (Knight), Codeforces 1400+ (Specialist), IICPC rank 947/13000+.
- Internship: 2026-06-08 to 2026-12-31, embedded software / pre-silicon validation intern, MSP networking team, MIPS (a GlobalFoundries company), Bangalore. Git activity 2026-06-29 to 2026-12-30.
- Mentor: Swapnil Agrawal (reviewed PRs, assigned tasks, asked for the KT plan). Manager: Prasad Jondhale. IP vendor contacts at Comcores (Denmark): Christopher, Carlo, Javier (they answered Jira tickets). The FPGA team (e.g. Vedant) owned the bitfiles; Charan supplied the ZeBu scripts.
- Personal projects (pre-internship, from resume): secure e-commerce platform (JWT, RBAC), travel recommendation system (TF-IDF + cosine), RideFlow C++ ride-hailing clone.

## 2. Context (what the product was)
- Code base: RavenDrive / RISC-V SDK repo (`~/work`, GitHub org MIPS). Target SoC: BumbleBee (automotive). Platforms: P-SoC (pseudo-SoC FPGA, board btc804), R-SoC (BumbleBee RTL on proFPGA VU19P, board btc805, 8 then 10 MHz core, UART 9600 baud), ZeBu EP1 emulator (btc803 / mipseph803).
- IP under test: Comcores 1G TSN Ethernet Switch Subsystem (modules `d74_*`: frame parser, FDB/CB/QCI lookup engines, traffic policing (TPU/PSFP), frame classification, congestion management, FMR (forwarding mode resolution), ETS, statistics, TX/RX MAC, FBS) and the Stream DMA `d89` (SDMA, the CPU's path to the switch). PHY: TI DP83865 over MDIO. The port map on the boards: ports 0-2 Ethernet (2 PHYs used), port 3 the p8 CAN gateway, ports 4/5 the CPU ports (SDMA 0 / SDMA 1).
- RTL releases: 722_0_003 (old), 723_0_004, 723_0_005 (main board bitfile from 2026-10-26), 723_0_006, 723_0_007 (announced fixes). Driver/SW releases from Comcores: 874_3_006, 874_3_007, 874_3_008.
- Toolchain: riscv32-mti-elf GCC 15.2.0, CMake presets, Unity test framework, bare-metal plus Comcores `cco` driver API; FreeRTOS + lwIP for the apps. Tests run through FRQ (FPGA Run Queue, a REST service at mipsbtc805:8000) or by direct JTAG load with Vivado Lab.
- AVV = Architecture Validation & Verification: system-level software tests that exercise the IP on pre-silicon platforms.

## 3. Work by phase
### Phase 1: Jul-Sep 2026, ramp-up and register-level testing
- Bare-metal bring-up: code run from SRAM (linker/map work), MDIO PHY register access written from scratch, trap and mcause debugging (store fault at 0xac7000, gbl init needed for MDC).
- DP83865 PHY test suite: probe, reset (BMCR 0x8000 → 0x1140), auto-negotiation, link status, loopback, forced speed, link-down manual tests.
- Register read/write test suites for about 25 switch submodules plus SDMA (RO default, WO, RW write/readback/restore, strobe registers); found many register-map errors (RW documented but WO in reality, RAM registers that hang the bus). Re-audited against 723_0_005 in October.
- Studied the driver and the RTL in depth. Wrote knowledge-base articles (FDB, VLAN, flooding, SDMA, FMR, frame flow) that later became Confluence pages, gave an internal tech talk (2026-09-25), and wrote the first Comcores questions (HALT_Q_EGRESS, ingress overflow, CPU-port index bug).
- Infra: adapted the 1g_switch_freertos app to the 2-PHY FPGA (P_N_USED_ETH_PORTS / P_N_USED_MDIOS), and built the diag_test / bringup CLI commands (send raw frames per port; later recv support, MCUSDK-383).
### Phase 2: Oct-Nov 2026, AVV suite (main contribution)
- Created `tests/tests_avv` (decided 2026-10-06: bare-metal + cco API, one ELF, Unity). Shared framework: `avv_init()` (minimal IP init), `eth_common` helpers, own `avv_sdma_recv_frame` (the vendor HAL had a bug), FDB/VLAN/trap helpers, TEST_LOG_INFO log levels.
- PC partner automation (`test_automation.py`, about 1,400 lines, plus a .sh launcher): the board sends a test command over UART and the PC sends or captures frames with scapy, then returns counts. Later extended to two ports (one capture thread per NIC), pktgen RX sweeps and tshark TX capture. This made the full suite run unattended on FRQ.
- Test groups written (final code IDs): SDMA egress 11 and ingress 14 (SDMA_AVV_004-026 plus 997 reproducers); FDB 25 (bank A/B, CAM, capacity 516, hashing, unicast/multicast/broadcast flooding, CPU override, aging, bank switch); learning 5 (FIFO, field extraction, full, MAC move, ordering); trap 20 (EtherType/MAC/LLC/VLAN rules, capacity, miss, remove, TRAP_ALL, AFT, priority); VLAN 29 (AFT, PVID, membership, flush 4095 VIDs, egress tagging, VLAN flooding, FID); FMR 14 (forwarding disable, CPU bypass, RX/TX/combined mirroring, CTF); statistics 28 (ingress/egress/queue counters, clear, undersize/oversize, flood, filtered).
- Ported everything to the BumbleBee R-SoC (bb_soc_init, 9600 baud, SRAM uncached, 8 → 10 MHz), plus dual-port tests on btc805.
- Test plan: authored the "AVV SDMA" and "AVV TSN Switch" sheets of `~/test_plans/BB_SDK_AVV.xlsx` (final 223 rows: 28 SDMA, 134 L2 switch, 55 PSFP, 6 benchmarks), with columns for P-SoC / R-SoC / ZeBu results. Wrote the Claude skill `update-test-plan` to fill result columns from FRQ logs.
- Benchmarks: bench_001 RX throughput sweep, bench_002 TX sweep. SDMA RX reached about 82-85 Mbit/s at 1518 B (10 MHz core, SRAM queues). Moving the queues to DTCM gave about 10x at 64 B (3.49 → 36.29 Mbit/s). Results went to the Confluence page "Comcores TSN Switch Performance Benchmarks". The build makes 3 ELFs: tests_avv_all, tests_avv_bench_sram, tests_avv_bench_tcm.
### Phase 3: Dec 2026, ZeBu, PSFP, handover
- ZeBu bring-up of tests_avv (PHY address, FW DONE marker, SoC clock, 16 KB queues in a 1 MB image with an SRAM_1 marker). First AVV run on ZeBu was 2026-12-10. An agent-driven campaign (Haiku runners, Opus analyst) gave 82/94 pass with all 12 failures explained, then SDMA 17/17. Wrote a Confluence ZeBu page and the MCUSDK-511 update.
- PSFP / IEEE 802.1Qci: deep RTL study (CB lookup, QCI stream identification, STI, SFI, SGI/GCL, flow meter FMI with MEF 10.3 two-rate meter, filter statistics). Wrote a 55-test plan (SWITCH_AVV_134-188) and coded 14 tests (SWITCH_AVV_138-151, commit 7275199e); all 14 pass on R-SoC.
- Final R-SoC regression FRQ run 2659 (2026-12-30): 157 tests, 140 pass, 17 fail. All 17 failures were predicted before the run and are explained by known IP bugs.
- KT: kt.md handover doc (`~/some_imp_files/kt.md`), branch audit, open-issue list, Confluence pages, and the exported bundle `~/claude_adarsh` (chats, skills, memory, tools).
- Presentations: internal tech talk (09-25); college mid-term deck "Automated Validation Framework for an Ethernet Switch DMA Engine on FPGA" (Nov); final company presentation "Pre-Silicon Validation of the 1G TSN Ethernet Switch IP for BumbleBee" (2026-12-23, GF template); college end-term deck and report (12-29/30). Internship report Word doc (12-05).

## 4. Key numbers
- 637 commits (276 distinct subjects); 16 merged PRs (largest: #23 feature/test-Eth-SS 61 commits, #51 feat/avv_sdma, #66 feat/avv_switch 76/77). Author of 84 of the 91 tests_avv commits (about 12,300 lines) and 114 tests_baremetal commits.
- 162 AVV TEST() blocks in code (157 in the runner); 223 test-plan rows.
- Status by platform: R-SoC switch 121 executed / 105 pass; SDMA 26 / 25. ZeBu switch 106 / 94; SDMA 21 pass. P-SoC switch 57 / 51.
- Pass-count snapshots used in different documents (each correct for its date; do not mix): college report 2026-12-05 "138 planned, 107 executed, 101 passed"; company deck 2026-12-23 "162 planned / 147 coded / 130 R-SoC pass / 111 ZeBu pass"; end-term report 2026-12-30 "223 planned, FPGA 147/130 (88%), emulator 127/115 (91%)".
- About 12 IP issues on the Confluence "AVV Findings" page; at least 8 confirmed by Comcores with fixes in 723_0_006 or 723_0_007. 14+ Confluence pages. 150+ FRQ runs analysed.

## 5. Main IP/RTL findings (final truth)
- SDMA HAL `sdma_hal_recv_frame` sets SW_READ_PTR to the start of the descriptor, so the ingress IRQ never clears; the fix is to write the end of the frame (CS-3654). The tests use their own recv function.
- The SDMA ingress IRQ is a 1-clock pulse per HW_WRITE_PTR write: APLIC LEVEL_RISING misses it and EDGE_RISING works (HW-confirmed 2026-11-24).
- An SDMA ingress queue of 8 KB equals the RTL drop threshold, so bursts silently lose frames; use ≥16 KB.
- Queue reset (722/723): the first frame after `sdma_hal_reset_queue` gets corrupted, because a static aligner block is duplicated in the free pool. A deterministic reproducer was built (SDMA_AVV_997); Comcores fixed it in 006 (CS-3647).
- The 722 FDB lookup ignores BANK_B (fixed in 723). FDB FLUSH clears hash tables but never the CAM.
- TRAP_LLC_2 is dead: the parser reads only the LLC_1 registers (CS-3611). VLAN-tagged LLC frames are never trapped (CS-3673). An EtherType trap on tagged frames also forwards to the FDB destination (CS-3612). The EtherType-vs-VLAN trap priority differs from the documentation.
- BROADCAST/MULTICAST_TO_CPU and the PORT_STATE "disable forwarding except from CPU" exemption are hard-wired to port P_N_PORTS-1 (SDMA 1), not the configured CPU port 4 (CS-3671, CS-3672; fixes in 007).
- The p8 CAN gateway (port 3) accepts every multicast DA and re-injects it, so a second flood produces duplicate copies (CS-3678, resolved as SW configuration; reproducer SWITCH_AVV_996).
- Priority-tagged frames keep VID 0 and the PVID is not substituted, which deviates from 802.1Q (CS-3705).
- Cut-through 100M→100M egress frames are lost (100M→10M works) (CS-3715).
- CPU-port statistics count multicast/broadcast as unicast. SWITCH_CORE clr is not wired on this FPGA build. The queue drop_count does not count lookup drops.
- PSFP: the CB sub-hash is compared as one Table-0 (69-fold) value for Table 0, Table 1 and CAM, but the driver writes 70-fold for Table 1 (likely driver bug). Trapped/CPU frames ARE policed (the regmap "exempt" text applies only to null-stream demotion). FMI CIR uses CIR[31:15], about 0.93 × bytes/s at 125 MHz (an earlier "244 kbit/s per unit" reading was wrong). SFI max_sdu_pass and gate_pass count only fully passed frames.
- Platform: CMake cache pitfall (CONFIG_PLATFORM=ravendrive gives a silent board); the MRAM link for tests_avv needs `__nvm_origin=0x40000000`.

## 6. Communication
- Comcores Jira tickets CS-3558…CS-3715 (short, register-level, no RTL internals, per the team's style). 4 PSFP questions filed 2026-12-22 (CB BANK_SWITCH, flow-meter colour/DEI, PCP2TC source PCP, fmi_drop with DOY). Pending drafts: GCL cycle-time mismatch, coupling flag only in colour-aware mode, QCI entry delete / match_rule_remove.
- Internal Jira: MCUSDK-383 (diag bringup recv), MCUSDK-511 (ZeBu), MCUSDK-542 (PSFP, under MCUSDK-464), MCUSDK-546/547 (benchmarks/TCM).
- Confluence: AVV Findings (page 3571122483), Comcores Jira Responses & Clarifications (3542942574), Networking test logs (3639215521), ZeBu bring-up (3660121252), Performance Benchmarks (3678602812), PC-side automation (3678864469), plus design pages for L2 fundamentals, FDB, VLAN, SDMA, FMR and Statistics.

## 7. Skills demonstrated
- Embedded C on bare-metal RISC-V RV32: MMIO, DMA ring buffers and descriptors, interrupts (APLIC edge vs level), linker scripts (SRAM/MRAM/TCM), Unity, FreeRTOS/lwIP, CLI commands.
- Ethernet/TSN: 802.1Q VLAN, L2 forwarding/learning/aging/flooding, FDB hashing and CAM, trapping, cut-through vs store-and-forward, mirroring, RMON statistics, 802.1Qci PSFP, MEF 10.3 metering, PTP concepts. PHY/MDIO, GMII/RGMII/MII.
- Reading SystemVerilog RTL to root-cause hardware behaviour, and comparing RTL releases.
- Python automation: scapy, raw sockets, threading, pyserial UART protocol, pktgen, tshark, REST clients, Excel/PPTX/DOCX generation without dependencies.
- Linux networking (nmcli, ip, ethtool, tcpdump); CMake presets; advanced git (interactive rebase, hunk-level history split, cherry-pick, worktrees).
- Performance engineering (cycle budgets on a 10 MHz core, cache/TCM effects, line-rate math). Test-plan authoring and regression management. Vendor communication and documentation/KT.
- AI-assisted engineering with Claude Code: persistent memory rules, custom skills (update-test-plan, pdf-read-nodeps, avv-test-style, fpga-run), parallel subagents, a multi-agent ZeBu campaign.

## 8. Representative problem-solving stories (situation → result)
1. Ingress IRQ never fired → RTL showed a 1-clock pulse → switched APLIC to edge mode → interrupts work.
2. Corrupted first frame after a queue reset → built a byte-signature test, modelled the aligner block pool in Python, made a deterministic reproducer → Comcores confirmed and fixed it in 006.
3. Burst loss on ZeBu → found the 8 KB RTL drop threshold → 16 KB queues → campaign 82/94 with every failure explained.
4. Duplicate broadcast copies → traced to the CAN gateway echo → documented, reproducer test, Jira.
5. CPU override did nothing → RTL hard-wired to port 5 → Jiras CS-3671/3672, fixes in 007.
6. PSFP Table-1 failures → sub-hash mismatch between driver and RTL → tests fixed, 14/14 pass.
7. RX benchmark regressed from 85 to 60 Mbit/s → per-frame CSR timer cost on rv32 → restored to about 82-85 Mbit/s.
8. Manual Wireshark checking → UART + scapy automation → unattended full-suite FRQ runs.

## 9. Open at 2026-12-30
- feat/avv_switch has 4 pushed commits not in dev (bench_002 fix, TCM queues, 3 ELFs, PSFP 138-151); it needs a PR. The ZeBu branch test/zebu-avv-runs has PR text but no PR. feat/regression-testing-rsoc and feat/diag-bringup-recv are unmerged. The MRAM `__nvm_origin` fix is not committed.
- The 17 known failures in run 2659 are waiting on RTL 723_0_006/007 fixes or Comcores answers (CS-3715 CTF; CPU-port stats Jira).
- Next work: PSFP tests from SWITCH_AVV_152, then MQPRIO, CBS (Qav), TAS (Qbv), FRER, Qbu, PTP. Tests blocked by bad-FCS generation and CTF observability.

## 10. Where the details are
- Full record: `~/Adarsh_Shared/internship_record/` (00_INDEX.md first). Code: `~/work` branch feat/avv_switch (HEAD 7275199e). Test plan: `~/test_plans/BB_SDK_AVV.xlsx`. KT: `~/some_imp_files/kt.md`. Chat backup: `~/claude_adarsh/`. Knowledge base: `~/claude/`.
