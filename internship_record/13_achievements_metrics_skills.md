# Achievements, metrics and skills (neutral inventory)
scope: quantified outputs, pass/fail metrics per platform and over time, bugs/Jiras/docs counts, performance numbers, technical skills with evidence, problem-solving episodes (situation/action/result), impact statements. Raw material for resume, appraisal, interview prep or KT; not itself a resume.
see_also: 01_profile_and_context.md, 02_timeline.md, 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 11_code_inventory_git_tests.md, 12_ai_tooling_and_working_style.md, 14_open_items_handover.md, 15_glossary.md, facts.jsonl

## 0. How to read the numbers

- Several counts exist because test IDs were renumbered many times and three plan snapshots were used for different audiences (mid-term college report, final company deck, end-term college report). Use the snapshot that matches the date of the claim. Each number below carries its source.
- "Plan" = rows in `~/test_plans/BB_SDK_AVV.xlsx` sheets `AVV SDMA` + `AVV TSN Switch` (authored by Adarsh). "Code" = `TEST()` blocks in `tests/tests_avv/src` on `feat/avv_switch` HEAD `7275199e` (2026-12-30). "R-SoC" = Bumblebee R-SoC proFPGA board btc805 via FRQ; "P-SoC" = Pseudo-SoC FPGA (btc804, RavenDrive platform); "ZeBu" = ZeBu EP1 emulator.
- Personal side tasks (friends' decks/reports, RideFlow) are excluded here; see 10_deliverables_docs_presentations.md.

## 1. Headline numbers (final, 2026-12-28..12-30)

| Metric | Value | Evidence |
|---|---|---|
| Internship span | 2026-06-08 .. 2026-12-31 (git activity 2026-06-29 .. 2026-12-30) | [s:affdc2e6], static git log |
| Claude prompts typed | 4,614 (2026-07-17 .. 12-30), ~221 sessions, 76 surviving transcripts | [hist:2026-12-30] |
| Commits authored | 637 commits across all refs, 276 distinct subjects | [c:7275199e] git log --all |
| Merged PRs with user commits | 16 PRs (#10, #17, #18, #19, #21, #23, #26, #27, #28, #29, #31, #49, #50, #51, #52, #66); largest #23 feature/test-Eth-SS 61/61, #66 feat/avv_switch 76/77, #51 feat/avv_sdma 38/40 | static §1.2 |
| `tests/tests_avv` ownership | 84 of 91 commits by Adarsh; 12,346 lines (11 .c + switch_benchmark.c, 7 headers, test_automation.py 1405 lines, test_automation.sh 76 lines) | static §1.1 |
| `tests/tests_baremetal` | 114 commits by Adarsh (largest author) | static §1.1 |
| AVV `TEST()` blocks in code | 162: fdb 25, learning 5, trap 20, vlan 29, fmr 14, statistics 28 (27 run), psfp 14, sdma_egress 11, sdma_ingress 14, benchmark 2 | [c:7275199e] |
| Baremetal/manual user test groups | 12 module register suites (36 tests) + test_sdma, test_mdio_gbl, test_switch_core, test_phy (6), test_sram (4), test_misc, tests_manual phy_linkdown/phy_loopback | static §1.6 |
| Plan rows authored | 223 = SDMA 28 + TSN Switch 195 (189 SWITCH_AVV + 6 SWITCH_BENCH); end-term report breakdown 28 DMA, 134 L2 switch, 55 policing (PSFP), 6 benchmarks | static §2.1, [s:affdc2e6] |
| Final full regression (R-SoC) | FRQ run 2659 (2026-12-30): 157 tests, 140 pass, 17 fail, all 17 failures predicted in advance from the plan and all explained (known RTL bugs or blocked features) | [run:btc805/2659] [s:5ac967d6] |
| R-SoC plan status | SDMA 26 exec / 25 pass / 1 fail; TSN Switch 121 exec / 105 pass / 16 fail / 11 blocked / 63 not run (pass rate 86.8%) | static §2.1 |
| ZeBu plan status | SDMA 21 pass / 7 not run; TSN Switch 106 exec / 94 pass / 12 fail; first-ever tests_avv run on ZeBu 2026-12-10 | static §2.1, [s:95dc7d36] |
| P-SoC plan status | SDMA 21 exec / 20 pass; TSN Switch 57 exec / 51 pass / 6 fail | static §2.1 |
| IP/RTL issues reported to Comcores and listed on AVV Findings page | 12 rows (issues 1-12), plus CS-3715 (CTF 100M->100M); Comcores ticket keys seen: CS-3558, CS-3566, CS-3584..3598 range, CS-3611, CS-3612, CS-3647, CS-3654, CS-3671, CS-3672, CS-3673, CS-3678, CS-3705, CS-3715 | [s:47a8fb3b] [s:621eb77e] |
| Comcores-confirmed bugs / fixes in later releases | 723_0_005 fixed: disabled-queue park, FDB BANK_B; 723_0_006: LLC rule 2 (CS-3611), tagged-ethertype trap (CS-3612), LLC tagged (CS-3673), queue-reset corruption (CS-3647), trap-priority doc fix; 723_0_007: to-CPU override (CS-3671), PORT_STATE exemption (CS-3672), priority-tag VID 0 (CS-3705) | final deck issue table [s:47a8fb3b] |
| Jira tickets filed on 2026-12-22 (PSFP questions) | 4 (CB BANK_SWITCH, flow-meter colour/DEI, PCP2TC source PCP, fmi_drop with DOY) | [s:a7927af6] |
| Confluence pages created | 12 (L2 Switch Fundamentals, FDB Design, VLAN Handling, SDMA, FMR, Statistics Counters, AVV Findings, Comcores Jira Responses & Clarifications, Networking test logs, ZeBu bring-up, weekly syncup, personal overview) + later Performance Benchmarks 3678602812 and AVV PC-side automation scripts 3678864469 | [s:13205f4a] [s:0054ba76] |
| Claude skills created by the user's sessions | update-test-plan, pdf-read-nodeps, avv-test-style, fpga-run (rewrite), workflow two-phy-port-audit.js; ZeBu campaign scripts zrun.sh/zsel.py/zparse.py/zsummary.py/zxlsx.py | 12_ai_tooling_and_working_style.md |
| FRQ runs analysed | >150 btc805 run IDs referenced (710 .. 2659), plus btc804 runs 5663-6161 and ZeBu runs | 07_ws_infra_automation_runs.md |
| Presentations given | Internal tech talk (2026-09-25), final company presentation 2026-12-23, college mid-term and end-term decks | 10_deliverables_docs_presentations.md |

## 2. Tests written per module (code, final IDs)

| Group / file | Count | ID range (final) | Main dates | Notes |
|---|---|---|---|---|
| sdma_egress `avv_sdma_egress.c` | 11 | SDMA_AVV_004-009, 019-021, 023, 026 | 2026-10-08 .. 11-25 | 026 commented out (suspected RTL egress bug) |
| sdma_ingress `avv_sdma_ingress.c` | 14 | SDMA_AVV_010-018, 022, 024, 025, 997 x2 | 2026-10-14 .. 11-25 | 017 and both 997 reproducers commented out of full runs |
| fdb `avv_fdb.c` | 25 | SWITCH_AVV_004-012, 018-032, 996 | 2026-10-18 .. 11-18 | FDB banks/CAM/capacity, hashing, flooding, to-CPU override, aging, bank switch, gateway echo reproducer |
| learning `avv_learning.c` | 5 | SWITCH_AVV_013-017 | 2026-10-20 .. 11-19 | MAC move redesigned with two Ethernet ports |
| trap `avv_trap.c` | 20 | SWITCH_AVV_062-080, 998 | 2026-10-21 .. 11-23 | capacity/miss/remove per rule type, TRAP_ALL, untagged/AFT, multi-rule priority, tagged LLC |
| vlan `avv_vlan.c` | 29 | SWITCH_AVV_033-061 | 2026-10-24 .. 11-13 | AFT/PVID, membership, flush 4095 VIDs, egress tagging modes, VLAN-scoped flooding, FID |
| fmr `avv_fmr.c` | 14 | SWITCH_AVV_086, 087, 091-096, 098-102 + fmr_ctf_forwarding_all_tcs | 2026-11-13 .. 12-04 | forwarding disable, CPU bypass, RX/TX/combined mirroring, CTF interactions |
| statistics `avv_statistics.c` | 28 (27 run) | SWITCH_AVV_105-134 (code) | 2026-11-26 .. 12-04 | ingress/egress/queue counters, clear-all, undersize/oversize, flood, filtered |
| psfp `avv_psfp.c` | 14 | SWITCH_AVV_138-151 | 2026-12-24 .. 12-30 | CB lookup, QCI STI, TPU, SFI; all 14 pass on R-SoC (run 2659) |
| benchmark `switch_benchmark.c` | 2 | bench_001_rx_throughput_sweep, bench_002_tx_throughput_sweep | 2026-11-23 .. 12-29 | pktgen RX sweep, tshark TX capture |
| Plan-only (no code) | 61 | e.g. FMR 081-085, 088-090, 097, 103, 104; stats 114, 133; PSFP 134-137, 152-188; BENCH 001-006 | - | blocked (CTF observability, bad FCS, FRER) or pending |

Earlier work (Jul-Sep, tests_baremetal): register access suites for ~25 switch submodules (switch core, frame parser + lookup engines, TPU/FC wrapper, gate processing, frame classification, congestion management, ingress/egress/queue statistics, TX ports layer, FMR, REU, FBS, RX ports layer, TSS, ToD, TAS/CBS/ETS, MDIO+GBL, SDMA); PHY DP83865 suite (probe, reset, autoneg, link-down, status, register R/W, 2-PHY autoneg, loopback autoneg, custom speed); SRAM 1 MB R/W, SRAM/ROM/MRAM execution ELFs; u64 mul/div unit test. See 03_ws_early_phy_register_tests.md.

## 3. Pass-count history (selected milestones)

| Date | Platform / run | Result | Evidence |
|---|---|---|---|
| 2026-11-06 | R-SoC run 710 | 69 tests, 0 fail (first plan update: 18 SDMA + 49 switch Not Run -> Pass) | [run:btc805/710] [s:621eb77e] |
| 2026-11-13 | R-SoC run 1054 | 92 tests, 0 fail (74 switch + 18 SDMA) | [run:btc805/1054] |
| 2026-11-17 | R-SoC run 1061 | 94 tests, 2 fail | [run:btc805/1061] |
| 2026-11-19 | R-SoC run 1225 | 0 failures through sdma/fdb/learning/trap/vlan (partial view) | [run:btc805/1225] |
| 2026-12-02 | R-SoC run 1845 | 135 tests, 11 fail | [s:597de286] |
| 2026-12-03 | R-SoC run 1955 / 2045 | 135/11; 137/10 | [s:597de286] |
| 2026-12-04 | R-SoC runs 2101 / 2102 | 143/16; 143/17 (080 deliberately turned into a failing bug test) | [run:btc805/2101] [run:btc805/2102] |
| 2026-12-10 | ZeBu first run | 2 tests 0 fail (first AVV run ever on ZeBu) | [s:95dc7d36] |
| 2026-12-11 | ZeBu basic list | 10-test basic list 9 Pass (SDMA_AVV_004 not run) | [s:95dc7d36] |
| 2026-12-14 | ZeBu campaign (agent-driven) | 94 selected: 82 Pass, 12 Fail, all 12 explained; one all-pass ELF 51/51 and 31/31 | [s:404818df] |
| 2026-12-15/16 | ZeBu follow-ups | SDMA 17/17 Pass; new9 4/9; 2026-12-16 8/9 | [s:404818df] |
| 2026-12-30 | R-SoC run 2637 | 116 tests, 18 fail (SRAM AVV, pre-PSFP) | [s:ed329670] |
| 2026-12-30 | R-SoC run 2659 | 157 tests, 17 fail, exactly as predicted; 14/14 PSFP pass | [run:btc805/2659] |

Coverage statements used externally (do not mix): college report 2026-12-05 "138 test cases, 107 executed, 101 passed on R-SoC" [s:ad0f5015]; final company deck 2026-12-23 "162 planned / 147 coded / 130 R-SoC pass / 111 ZeBu pass; failed FPGA/ZeBu 17/12" [s:47a8fb3b]; end-term report 2026-12-30 "223 planned; FPGA prototype 1 147/130/17 (88%), FPGA prototype 2 78/71/7 (91%), emulator 127/115/12 (91%)" [s:affdc2e6]; ZeBu coverage "68%" in MCUSDK-511 comment draft [s:845d97e4]; Confluence bitfile row "TSN Switch 94 Pass, 18 Fail, 22 Not run (134); SDMA 17 Pass, 14 Not run (31)" [s:79a470a6].

## 4. Findings inventory (counts by category)

Full catalogue with evidence and status is in 08_findings_rtl_bugs_catalog.md. Counts below are of distinct findings recorded in facts.jsonl (type bug/finding).

| Category | Examples (final truth) | Count (approx.) |
|---|---|---|
| Comcores IP RTL bugs, HW-confirmed | SDMA ingress IRQ 1-clock pulse vs APLIC level mode; 8 KB ingress drop threshold; queue-reset header overwrite (CS-3647, fixed 006); 722 FDB BANK_B ignored; FLUSH keeps CAM; TRAP_LLC_2 dead (CS-3611); tagged LLC not trapped (CS-3673); ethertype-vs-VLAN trap priority; to-CPU override hard-wired to port 5 (CS-3671); PORT_STATE CPU exemption only port 5 (CS-3672); CAN gateway echoes multicast (CS-3678); priority tag keeps VID 0 (CS-3705, fixed 007); CPU-port stats count mcast/bcast as unicast; CTF 100M->100M not received (CS-3715); CB sub-hash Table-0-only (driver side) | ~16 |
| RTL-read only (not board-verified) | SFI max_sdu_pass == gate_pass; GCL LEN >= 31 ignored; gate base/cycle time shared by 4 gates; cycle-time mismatch unflagged; coupling flag colour-aware only; sid_hash_vld not gated by if_vld; possible SDMA egress descriptor-tracker bug (SDMA_AVV_026) | ~8 |
| Integration / FPGA-top issues | SWITCH_CORE.CORE.clr not wired (counters not reset); P-SoC tsn_005 MII 100M TX corruption (FPGA top clocking); R-SoC RGMII RX not timed for 10M; btc805 PHY probe -5 after reprogram; MRAM __nvm_origin 0x40000000 | ~6 |
| Driver / SDK bugs | sdma_hal_recv_frame SW_READ_PTR at start of descriptor (CS-3654); cco_fmdb_insert_match_rule 70-fold Table-1 sub-hash; match_rule_remove leaves STI valid; cco_work_statistics skips port 5; CPU port index from port count; LOOPTEST_CPU_PORT_NUM=4; duplicate DP83865 entries; possible divide-by-zero in sgate normalise; lwip_glue.h forces polling; os_bf_shf missing in baremetal OSA | ~12 |
| Documentation errors found | HTML regmap access types (RW vs WO), manual "P_N_CPU_PORTS only 1 supported" vs 3 delivered, cco_stats.h "CPU port has no statistics", cco_fdb.h flooding comments, test-plan row SWITCH_AVV_042 expectation vs 802.1Q | ~6 |
| Test-infrastructure bugs found and fixed | stale CMake platform cache, own-SA capture filter vs gateway echo, PC socket buffer drops, tshark 4.6.6 regex, PROGRAM_LIFETIME not reset, USB NIC MTU cap, stale PC process desync, pty double reader, SO_RCVBUFFORCE needs root, timeout-macro mismatch | ~12 |

Superseded beliefs that were corrected (important for interviews/KT): FMI CIR/EIR "244 kbit/s per unit" -> RTL CIR[31:15], ~0.93 x bytes/s at 125 MHz (2026-12-23); PSFP "exempts trapped/CPU frames" -> they are policed, regmap text applies only to null-stream demotion (2026-12-30); queue drop_count counts lookup drops -> it does not (run 1784 + Comcores); FMDB has banking -> no banking (BANK_SWITCH_EN tied 0); SDMA ingress IRQ is level -> 1-clock pulse.

## 5. Performance numbers measured

| Measurement | Value | Conditions | Evidence |
|---|---|---|---|
| SDMA RX throughput (run 1408) | 64 B 5.35, 128 B 10.70, 256 B 21.40, 512 B 42.81, 1024 B 85.62, 1518 B 97.53 Mbit/s at 100 Mbit/s offered; ceiling ~10,450 frames/s | 8 MHz core, never-committed code, bitfile "test" | [run:btc805/1408] [s:42991a6a] |
| SDMA RX throughput (run 2577/2584) | 64 B 3.49, 128 B 6.98, 256 B 13.96, 512 B 27.87, 1024 B 55.58, 1518 B 82.21 Mbit/s; ceiling ~6,800 frames/s | 10 MHz core, queues in SRAM uncached; 98.71 Mbit/s of run 1950 not reproducible (run 1948 same code 85.40) | [run:btc805/2584] [s:0054ba76] |
| SDMA TX throughput (PC-measured, run 2584) | port 1: 64 B 0.57 .. 1518 B 13.44 Mbit/s (~1,118 frames/s, CPU-loop bound) | queues in SRAM | [s:0054ba76] |
| SDMA queues in DTCM + SRAM cached (run 2610) | 64 B RX 36.29 Mbit/s (vs 3.49), TX ~8-14x higher | AVV_SDMA_BUF_IN_TCM=1 | [s:a393efbf] |
| ZeBu timing | uncached CPU ~40-42 clocks/instruction; rgmii100 = 40 SoC clocks/byte; avv_init memset ~32M clocks | ZeBu EP1 kit v0758 | [s:95dc7d36] |
| Full AVV image size | 958,584 B / 1 MB SRAM (sdma_dma_buf 512 KB, g_avv_ccod 147 KB); +PSFP 967,288 B | Release -Os -flto | [s:ed329670] |

## 6. Technical skills and technologies (with evidence)

| Area | Skill / technology | Evidence (where it was exercised) |
|---|---|---|
| Embedded C | Bare-metal RISC-V RV32 (riscv32-mti-elf-gcc 15.2.0, ilp32d), MMIO register programming (FIELD_PREP, two-statement writes), DMA ring buffers and descriptors, interrupt handling (APLIC/CLIC, edge vs level), linker scripts (SRAM/ROM/MRAM/TCM, section placement, --defsym, LMA/VMA), Unity test framework internals (UNITY_EXCLUDE_SETJMP_H, TEST_ABORT, 64-bit support) | 04_ws_avv_sdma.md, [s:32545721], [s:ed329670], [c:db105ec9] |
| FreeRTOS / middleware | Task notification ISR pattern, lwIP glue, cco_shell / diag_test CLI commands (bringup, phy_tx, recv) | [hist:2026-09-01], [s:5e6a71a7], [c:8fee56f6] |
| Ethernet / TSN | IEEE 802.1Q VLAN (AFT, PVID, priority tag, egress tagging), L2 forwarding/flooding/learning/aging, FDB hashing (rj65/rj66 cuckoo, CAM), trapping (EtherType/MAC/LLC/VLAN), cut-through vs store-and-forward, port mirroring, RMON-style statistics, IEEE 802.1Qci PSFP (stream ID, STI, SFI, SGI, FMI, GCL), MEF 10.3 two-rate meters, IEEE 1588/802.1AS timestamping concepts, 802.3 LLC/SNAP, FCS/runts/MTU | 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md |
| PHY / MDIO | TI DP83865 Clause-22 registers, auto-negotiation, loopback, forced speed, MDIO turnaround errors, GMII/RGMII/MII xMII modes and strapping, PHY ID matching | 03_ws_early_phy_register_tests.md, [s:621eb77e] |
| RTL reading | SystemVerilog tracing of Comcores d74 switch (frame parser, lookup engines, FMR, ETS, FBS, TX/RX MAC, statistics, traffic policing, gate processing) and d89 Stream DMA (aligner, q_state_mem, desc tracker), p8 CAN gateway; diffing 722_0_003 / 723_0_004 / 723_0_005 / 723_0_006 | 08_findings_rtl_bugs_catalog.md |
| Python / PC automation | scapy frame crafting (Ether/Dot1Q/Dot3/LLC), AsyncSniffer with BPF "inbound", raw sockets/SO_RCVBUF, threading (thread per NIC/TC), UART protocol over pyserial, Linux pktgen control via /proc, tshark/capinfos io,stat parsing, FastAPI-style REST clients (FRQ), stdlib OOXML (xlsx/pptx/docx) writers, PDF text extraction without dependencies | [s:7a12723f], [s:42991a6a], [s:0054ba76], [s:31342f03] |
| Linux / networking ops | NetworkManager/nmcli, ip/sysctl/arp/avahi quieting, MTU, ethtool, tcpdump, setsid/sudo -b daemons, csh vs bash, ssh/scp | [s:a93c1454], [s:bb76c97c], [s:95dc7d36] |
| Performance engineering | RFC 2544 methodology, line-rate math (wire overhead), CPU cycle budgets on a 10 MHz core, CSR timer cost analysis, cache/TCM placement effects | [s:82684f90], [s:0054ba76], [s:a393efbf] |
| Build / tooling | CMake presets and variants (3-ELF foreach, per-target definitions, log levels CONFIG_DEBUG/CONFIG_RELEASE), cache pitfalls, readelf/nm/objdump/DWARF sizing, git (interactive rebase, hunk-level history split, cherry-pick ranges, merge-tree verification, worktrees, stash) | [s:42991a6a], [s:5e6a71a7], [s:5141513f] |
| Platforms | proFPGA VU19P boards btc804/btc805, Vivado Lab JTAG-AXI loading, FPGA lock etiquette, FRQ (FPGA Run Queue) REST API, ZeBu EP1 emulation (emu_run.sh, bb_tb, --wave trace), Bumblebee R-SoC bring-up (bb_soc_init, 9600 baud, 8->10 MHz) | 07_ws_infra_automation_runs.md |
| Test engineering | Test-plan authoring (223 rows, IDs, Setup/Flow/Validation), permutation-driven test design, bug reproducer tests (99x convention), statistical tolerance for gate tests (binomial sigma), regression YAML, result tracking automation (update-test-plan, zxlsx.py) | 10_deliverables_docs_presentations.md, [s:7a8536a7] |
| Vendor / team communication | Short register-level Comcores Jira tickets without RTL disclosure, replies to Comcores engineers (Christopher, Carlo, Javier), internal Jira tasks (MCUSDK-511, -542, -546/547, -383), PR descriptions per template in ASD-STE100 | 09_communications_jira_confluence.md |
| Documentation / KT | Confluence design notes (14 pages incl. later), knowledge bases (~/claude, ~/Notes), KT document kt.md, handover bundle ~/claude_adarsh, technical presentations | 10_deliverables_docs_presentations.md, [s:13205f4a] |
| AI-assisted engineering | Claude Code with memory rules, custom skills, parallel subagents (7-way refactor, 5-way test-plan drafting), multi-agent ZeBu campaign (Haiku executors + Opus analyst), cross-session messaging | 12_ai_tooling_and_working_style.md |

## 7. Notable problem-solving episodes (situation / action / result)

| # | Situation | Action | Result | Evidence |
|---|---|---|---|---|
| 1 | SDMA ingress interrupt never fired in SDMA_AVV_011 (runs 1449/1450) although polling worked | Traced RTL `d89_q_state_mem.sv:481`: interrupt is a 1-clock pulse per HW_WRITE_PTR write; APLIC configured LEVEL_RISING; switched test to EDGE_RISING via PlatformIRQ_SetAplicSourceMode | Interrupt worked on HW 2026-11-24; finding recorded; became the "missing receive interrupt" case study in the end-term report | [s:32545721] [m:sdma-ingress-irq-is-pulse] |
| 2 | Ingress IRQ bit never cleared with the vendor HAL (2026-10-13) | Compared HAL SW_READ_PTR update with RTL clear condition; wrote own avv_sdma_recv_frame that writes end-of-frame | IRQ clears; Jira CS-3654; shared helper used by all ingress tests | [hist:2026-10-13] [m:sdma-recv-swreadptr-bug] |
| 3 | First frame after a queue reset had a corrupted header (intermittent, 2026-10-17) | Built a pad-byte signature, read aligner/free-pointer RTL, modelled the 61-entry block pool in Python, designed deterministic reproducer (60 x 120 B, reset, 1 x 1518 B), wrote CS-3647 comment, diffed 723_0_006 | Mechanism proven (static block duplicated in free pool); Comcores reproduced on 005 and fixed in 006; also explained later "sequence 31355" failures in FDB tests | [s:854803da] [m:sdma-722-queue-reset-static-block-alias] |
| 4 | Burst tests lost all but the first frame on ZeBu (2026-12-14) | Added SoC counter prints, then RTL read: P_IGR_DROP_THRESHOLD 1024 words = 8 KB queue; built 16 KB queues in a 1 MB ZeBu image with a 4-byte SRAM_1 marker section so the bench powers SRAM_1 | Burst failures gone; campaign 82/94 with all 12 failures explained; memory rule saved | [s:404818df] [m:sdma-ingress-queue-must-exceed-8k] |
| 5 | Broadcast/multicast frames arrived twice on port 0 (run 968) | Followed the frame into the p8 CAN gateway RTL (accepts every I/G DA, routes back to switch); confirmed with PC capture and unicast DA experiment | Root cause documented, tests exclude port 3, reproducer SWITCH_AVV_996, Jira CS-3678 (resolved as SW configuration) | [s:42991a6a] [m:can-gateway-echoes-multicast] |
| 6 | To-CPU override and forwarding-disable exemption did nothing for the board CPU port | RTL showed both hard-wired to P_N_PORTS-1 (SDMA 1, port 5) instead of CFG_CPU_PORT_MASK; HW-confirmed runs 982/1059; tests rewritten to assert the spec | Jiras CS-3671/CS-3672 filed 2026-11-16, fixes scheduled in 723_0_007 | [s:42991a6a] [m:flood-to-cpu-override-port5] |
| 7 | AVV failed after every fresh bitstream until another app ran | Subagent comparison of cco_init vs avv_init found FMR CONFIG_MODE never written | avv_fmr_init() added; cold-boot failures removed | [s:7a12723f] |
| 8 | Board silent on FRQ (runs 1093-1105) | Bisected with FRQ submissions, found CMakeCache CONFIG_PLATFORM=ravendrive (no bb_soc_init) | Rule "check CMake platform before FRQ" saved; runs boot again | [s:854803da] [m:check-cmake-platform-before-frq] |
| 9 | Statistics counters were not reset by cco_hw_reset (run 1766) | Read regmap/RTL: SWITCH_CORE.CORE.clr only drives an unconnected aclr_o | Tests 110/126/138 marked blocked/removed; integration question raised without RTL detail | [s:bb76c97c] |
| 10 | CPU-port statistics never showed multicast/broadcast | RTL d74_rx_cpu.sv / d74_tx_ports_layer.sv emit fixed event vector; HW runs 1775/1776 | Confirmed IP gap in both directions; Jira drafted; failures explained in every later run | [s:bb76c97c] |
| 11 | Cut-through mirroring tests failed only on Ethernet egress | Fixed CTF_RECEPTION mask misuse, ruled out TX underflow, compared 100M->10M (works) vs 100M->100M (fails), checked Christopher's 7 CTF prerequisites | CTF 100M->100M defect isolated; Jira CS-3715 | [s:597de286] [s:a393efbf] |
| 12 | PSFP CB tests failed on Table 1 (run 2648) | RTL: one 69-fold sub-hash compared against both tables and CAM; driver writes 70-fold for Table 1 | Tests fixed (runs 2650/2653 pass), driver/Comcores bug recorded, 14/14 PSFP pass in run 2659 | [s:5f53c067] [s:ed329670] [m:cb-subhash-table0-only] |
| 13 | PSFP "exempt" tests 149/150 failed | Debug counters + RTL + regmap showed the exemption text covers only null-stream demotion | Expectation corrected (tests renamed `_policed`), avoided a false Comcores bug report | [s:ed329670] [m:psfp-trapped-cpu-frames-policed] |
| 14 | RX benchmark regressed from ~85 to ~60 Mbit/s after a refactor | Cycle-budget analysis: TIME_getTicks 3 CSR reads per frame on rv32, 64-bit math; iterative builds runs 2562-2574 | Restored ~82-85 Mbit/s; fixed tshark regex and PC lifetime bugs; results published on Confluence | [s:0054ba76] |
| 15 | Need for unattended runs (egress checked by eye in Wireshark, one test at a time) | Designed UART1 command protocol + scapy partner script, later dual-port, pktgen/tshark benchmark commands | Full suites run unattended on FRQ; basis of college/company presentations | [hist:2026-10-10] [s:47a8fb3b] |
| 16 | Results had to be tracked for 200+ rows after every run | Wrote update-test-plan skill (FRQ log -> workbook column D by test name) and zxlsx.py for ZeBu column E | Sheet updated in minutes for runs 1061, 2101, 2102, ZeBu campaign | [s:621eb77e] [s:404818df] |
| 17 | Squashed "temp commit" had to be presented as clean history | Custom hunk-split tool, 13 commits each built, final tree byte-identical to backup | Clean, reviewable history on feat/avv_switch | [s:42991a6a] |
| 18 | Handover before leaving for college | Mined chats, audited 45 refs, wrote kt.md and Confluence notes, exported ~/claude_adarsh bundle | KT material and reproducible tooling handed to team | [s:13205f4a] [s:315c4246] |

## 8. Impact statements (factual, reusable)

- Built most of the networking AVV suite for the BumbleBee SoC's Comcores 1G TSN switch subsystem: 162 AVV tests in code plus a PC automation partner, used on R-SoC FPGA, P-SoC FPGA and ZeBu.
- Authored the AVV SDMA and AVV TSN Switch sheets of the BB SoC AVV test plan (223 rows) and kept them in sync with code and runs.
- Found and reported pre-silicon IP issues; at least 8 were confirmed by Comcores with fixes in 723_0_006 or 723_0_007 (CS-3611, 3612, 3647, 3671, 3672, 3673, 3705, plus trap-priority doc fix), and FDB BANK_B / disabled-queue issues were confirmed fixed in 723_0_005.
- Final R-SoC regression: 157 tests, 140 pass; every failure mapped to a known IP bug or blocked feature before the run.
- Enabled the suite on the ZeBu emulator for the first time (PHY address fix, end marker, script fixes) and ran an agent-driven campaign (82/94, then SDMA 17/17).
- Measured and published baseline SDMA throughput and showed ~10x RX gain at 64 B by moving queues to DTCM.
- Wrote 12+ Confluence design/finding pages and a KT document used for handover.

## 9. Recognitions / feedback recorded

- Mentor (Swapnil Agarwal) reviewed PRs, requested a KT plan (2026-12-15) and commented on Confluence; manager (Prasad Jondhale) gave title feedback on the final deck ("Validation" disliked) [s:13205f4a] [s:47a8fb3b].
- No formal award recorded in the sources.

## 10. Pre-internship profile items (from resume, for context only)

- B.Tech Electrical Engineering (minor CSE), MNIT Jaipur, CGPA 8.45; LeetCode 2000+ (Knight), Codeforces 1400+ (Specialist), IICPC rank 947/13000+; personal projects: secure e-commerce platform (JWT, RBAC), travel recommendation system (TF-IDF + cosine), RideFlow C++ ride-hailing clone. Contact details are in the resume PDF and are not copied. [static §0]
