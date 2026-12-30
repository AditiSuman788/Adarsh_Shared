# 02 Timeline
scope: chronological record of the internship 2026-06-08..2026-12-31: month-by-month summary with counts and milestones, then week-by-week detail (work, outputs, runs, sessions). Sources: git history (all refs), typed-prompt history (only source for Jul..mid-Nov), surviving transcripts (2026-10-19..12-30), memory, KB, workbook backups.
see_also: 01_profile_and_context.md, 03_ws_early_phy_register_tests.md, 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 11_code_inventory_git_tests.md, 14_open_items_handover.md, 16_sessions_catalog.md

Conventions: weeks start Monday. "Prompts" = typed Claude Code prompts in ~/.claude/history.jsonl. "Commit subjects" = distinct subjects authored by the intern (merges included; each change exists 2-6x across branches). Claude Code usage begins 2026-07-17; before that only git evidence exists (GitHub Copilot was used before Claude per [s:31342f03]). Evidence tags as in 01_profile_and_context.md.

## 1. Month-by-month overview

| Month | Prompts / sessions | Intern commit subjects | Main themes | Key milestones |
|---|---|---|---|---|
| Jun 2026 (from 06-08) | 0 / 0 | 4 | onboarding; Unity framework fixes | first commits 2026-06-29 (267b2dc7, 4d61a1d5 void prototypes, 6680e0aa README) |
| Jul 2026 | 168 / 14 | 49 | PHY DP83865 Unity tests, os_mul_u64 test, SRAM execution, bare-metal MDIO, SDMA + switch-core + frame-parser + lookup-engine register tests | PR #10, #17, #19 merged 2026-07-30 (first PRs) |
| Aug 2026 | 198 / 12 | 50 | register R/W suites for all switch submodules (TPU/FC, CMU, classification, gate, statistics, ports, FMR, REU, FBS, RX ports, TSS/TOD, TAS/CBS/ETS); 2-PHY autoneg + loopback autoneg; SDMA/loopback path study | PR #21 (08-03); PR #18 merged 09-01 |
| Sep 2026 | 636 / 42 | 29 | MRAM linker, manual PHY tests, MDIO+GBL tests; SDMA/VLAN/FDB learning; first Comcores Jira questions; switch to RTL reading (723_0_004, 09-22); knowledge-base docs (~/Notes, Confluence); 2-PHY FPGA adaptation; diag_test shell | PR #23 (Eth-SS register suite), #27, #28 (09-08), #26 (09-09), #29 (09-11), #31 (09-16) |
| Oct 2026 | 1411 / 64 (busiest) | 71 | bring-up commands; AVV framework created (10-06); SDMA AVV egress/ingress; PC UART automation; recv SW_READ_PTR bug; FDB/learning/trap/VLAN AVV; 723_0_005 bitfile (10-26); register re-audit; RGMII/MII 100M bisect; knowledge base ~/claude (10-30) | first AVV commit 10-08; tests_avv rename 10-19; PR #52 (10-27) |
| Nov 2026 | 1071 / 40 | 43 | Confluence findings page + Jiras; queue-reset corruption reproducer; Bumblebee R-SoC port (11-03); dual-port automation; multiport FDB/flood/aging/VLAN/FMR tests; CPU-override and CAN-gateway RCAs; Jira filing (11-16); update-test-plan skill (11-17); 10 MHz port; IRQ pulse finding (11-24); SDMA robustness tests; RX throughput benchmark; statistics suite; PSFP/TSS study; college mid-term deck | PR #50 (11-03), #51 feat/avv_sdma (11-05), #49 (11-11); FRQ run 1054 92/92 pass (11-13) |
| Dec 2026 | 1130 / 61 | 31 | statistics finish; code cleanup + TEST_LOG; FMR/CTF; ZeBu bring-up + agent campaign (82/94); test plan coverage/G-H-I text; KT plan; PSFP test plan (55) + RTL study + Jiras; final company presentation (12-23); benchmarks + TCM; PSFP code SWITCH_AVV_138..151; handover bundle; end-term college report/deck | PR #66 feat/avv_switch merged 12-15; final deck 12-23; FRQ run 2659 157 tests / 17 failures exactly as predicted (12-30); commit 7275199e (12-30) |

Totals: 4,614 prompts in 221 history sessions (+3 transcript-only sessions = 224), 76 surviving transcripts; 637 intern commits / 276 distinct subjects; ~162 AVV TEST blocks at HEAD; test plan 223 rows (28 SDMA + 189 switch + 6 bench) [hist] [static].

## 2. Week-by-week

### Week of 2026-06-08 .. 2026-06-28 (weeks 1-3)
- Internship start 2026-06-08 [hist:2026-11-24]. No git or prompt evidence for these weeks (onboarding; content unknown).

### Week of 2026-06-29
- Commits: 267b2dc7 / 4d61a1d5 (UNITY_OUTPUT_FLUSH_HEADER_DECLARATION and test_framework_flush with (void) prototypes), 6680e0aa README binary paths, afa3e9cd (06-30) cco_data init from cco_config [static].
- 2026-07-02: d906b859 cco_data init + Unity error checks; 778359b6 README; 6dfb71d3 "Add test for AutoNegotiation" (first PHY test) [static].

### Week of 2026-07-06
- 07-08: syntax fixes in test_phy.c (f5ac915f); os_mul_u64_u64_div_u64 test added to CMake/test_main (4a3479c0, 1f92bda8, 963890ac) [static].
- 07-10: test renamed test_os_mul_u64_u64_div_u64_returns_expected_results, group renamed test_misc; test_phy.c changes split out of PR#6 (240d9acc) [static].

### Week of 2026-07-13 (11 prompts)
- 07-13: PHY tests: status/config report (dad8daa6), link-down (759ba4e5), probe (8daaee71), reset (ea97836c), autoneg cleanup (a3244af3), register-test coverage + SET_TEST_ERR_ON_FAILURE (4b8ad313) [static].
- 07-17: first Claude Code sessions 306ebcf0 (/init; tests_baremetal did not run test_dp83865) and 4ca95220 (run tests from SRAM 0x10000000, map check) [hist:2026-07-17].

### Week of 2026-07-20 (64 prompts)
- Bare-metal MDIO PHY R/W without driver libraries (test_phy_reg.c), pointer-arithmetic bug, cco_gbl_init needed for MDC; trap on `lw a3,4(a5)` at 0xac7004 debugged with mcause/mtval printer (sessions 2e1fa2b4, 5eb33d99, 71fdd29f) [hist:2026-07-21..23].
- 07-20: temp commit e462e433 (phy_dp83865 group built for SRAM, untested) [static].
- 07-24: UNITY_SUPPORT_64 via CMake (4ae66a66), Copilot review fixes, more test cases (66df793c) [static] [hist:2026-07-24].
- 07-25: helloworld from SRAM (96d1dc7b), 1 MB SRAM R/W test (b0fb685b), SDMA RW/WO/RO register tests + test_sdma.c (1b30cf0b, 1f966dfd, 6c86e18f, affcf88f) [static].

### Week of 2026-07-27 (93 prompts)
- 07-27..28: switch core register test (50ac7232), named macros in core/SDMA tests [static].
- 07-29: separate ROM and SRAM ELFs (db105ec9), Frame Parser register test (8e24f0f2), cleanup; frame-parser RAM registers crash -> moved to WO test [static] [hist:2026-07-29].
- 07-30: lookup-engine register tests (3df01123); PRs #10 (PHY tests, 14 commits), #17 (Copilot review fixes), #19 (build fix f0b3cc51) merged [static].
- 07-31: strobe-register macros (7a4fb677), generalised macros (c0396243); mentor asked for a Python generator of expected-value headers from HTML regmap [hist:2026-07-31].
- Main register-test session d2ab097a runs 07-29..09-02 (161 prompts) [hist].

### Week of 2026-08-03 (79 prompts)
- 08-03: hex printing (bee0db21), PR #21 merged [static].
- 08-04: strobe tests replace RO/RW where strobe bits exist (53cfdb07); mcause 0xB0000FFE question [static] [hist:2026-08-04].
- 08-05: TPU/FC wrapper filter statistics + stream instance tests (b23ca70c, 11ec3bb3); user rule "first tell me what you will write" [static] [hist:2026-08-05].
- 08-07: congestion management, frame classification, traffic policing core, gate processing tests (06a258b9, a22d7094, 744cd38b, 2818115c) [static].
- 08-09: egress/queue/ingress statistics, tx_ports_layer, FMR, REU instance+stats tests [static].

### Week of 2026-08-10 (35 prompts)
- 08-10: Frame Buffer System, MAC_Indication, RX Port Layer tests [static].
- 08-11: TSS, TAS, CBS (commented as non-working), ETS tests [static].
- 08-12: "Use correct register access test based on driver implementation" series for ETS, statistics, TPU_FC [static].

### Week of 2026-08-17 (32 prompts)
- 08-18: Copilot PR comments, SDMA debug logs with queue index + written/readback values (f91907e4, mentor request); functional test plans from fmdb/frer/qci driver (2b919150) [static] [hist:2026-08-18].
- 08-19..21: UART print mechanism, _write stub; own bare-metal PHY status/advertisement/reset tests vs cco_phy_read; "auto-neg done, link established" [hist:2026-08-21].
- 08-20/21: re-enable working CBS/REU/filter-stats/CB+QCI registers; statistics as RO [static].

### Week of 2026-08-24 (41 prompts)
- 08-24: EXEC_REGION macros, autoneg test of the 2 FPGA PHYs (0eb46aed) [static].
- 08-25: WO_STROBE stb init, TODO for mis-documented registers, TOD test (a1d7b8e1), loopback autoneg test (8828790b); STB enable in TEST_SETUPs [static] [hist:2026-08-25].
- 08-25..28: traced switch<->SDMA RX/TX path (lwIP glue, sdma_hal), loopback tests, first SDMA test plan columns [hist:2026-08-26].

### Week of 2026-08-31 (73 prompts)
- 08-31..09-02: FreeRTOS SDMA ingress-queue init test; trap on reading HW write pointer debugged with ILA + CSR print in portASM.S (b1d843f1) [hist:2026-09-01].
- 09-01: PR #18 (SRAM execution/linker) merged [static].
- 09-02: MDIO + GBL register test (1bcadd4b), MRAM linker script (9cf466df) [static].
- 09-03: loopback tests bring-up with 1g_switch_freertos; loopback test plan descriptions (mentor) [hist:2026-09-03].
- 09-04: helloworld_mram app (2b73e403), MRAM 8->4 MB (67f1e02b) [static].

### Week of 2026-09-07 (65 prompts)
- 09-07: tests_mannual folder (phy_loopback, phy_linkdown), TEST_RW_REG_NO_RESTORE, LE_CB_EXECUTE_STROBE fix, Copilot review fixes; list of places where port count is used as CPU port index (for a Jira) [static] [hist:2026-09-07].
- 09-08: custom-speed no-autoneg test (290037cb), 1000 Mbps enable; PRs #23 (Eth-SS register suite 61 commits), #27 (MRAM), #28 merged; 09-09 PR #26 (PHY test cases) [static].
- 09-10..11: clear MAC FIFO per lane via MAC_CONF_0 (2f58b855, cddba26b); PR #29 [static].

### Week of 2026-09-14 (116 prompts)
- SDMA halt/in-flight/IRQ semantics; TSN standards overview; FDB model (cuckoo 20 iterations, CAM); first Comcores Jira drafts (HALT_Q_EGRESS recovery, ingress overflow behaviour); read Stream DMA and Switch user manuals (810c606c, b69368e0) [hist:2026-09-16].
- 09-16: PR #31 (fix/switch_reg_rw) merged; settings.json fix sessions [static] [hist].
- 09-17..18: cco_shell raw-frame command to a mini PC with Wireshark; stats addresses (9a3bfdbe) [hist:2026-09-17].

### Week of 2026-09-21 (309 prompts)
- 09-20..21: knowledge articles (table terminology, flooding, rehash/banks, VLAN) -> ~/documents, Confluence organisation; hash rj65, trap-by-VLAN, stream-ID hash, QinQ, bank A/B, rate_sel Jira drafts (94931042) [hist:2026-09-21].
- 09-22: 723_0_004 RTL delivered; from here answers are taken from RTL (4a94c3f1, d7409a3d 105 prompts) [hist:2026-09-22].
- 09-24..25: 2-PHY FPGA port changes; internal tech-talk deck (dd88e6b3) [hist:2026-09-25].
- 09-26..27: ~/Notes git repo: SDMA.md, FDB.md, FMR.md, Frame Parser docs, Claude_ref_files YAML maps (68c0ab0a, 4097f3c8) [static].
- 09-27..28: 2-PHY adaptation of 1g_switch_freertos with P_N_USED_* macros; c8736c95 "Limit PHY/MDIO access to 2 PHYs" (09-28); two-phy-port-audit workflow [static] [hist:2026-09-27].

### Week of 2026-09-28 (118 prompts)
- 09-29..30: middleware/diag_test command framework; rule "don't make changes in code files, just suggest" begins (09-29) [hist:2026-09-29] [m:no-code-edits].
- 10-02..03: halt-recovery procedure search; diag_handle_bringup; 8fee56f6 bring-up commands (PHY TX engine, link check + raw SDMA frame) (10-03) [static].
- 10-03: decision to put AVV SDMA tests in a separate folder/ELF [hist:2026-10-03].
- 10-05: knowledge-sharing FAQ added to FDB doc (86179c6); weekly-syncup PDF register discrepancies vs 004 [static].

### Week of 2026-10-05 (218 prompts)
- 10-06: AVV design decisions: bare-metal + cco API, Unity, one ELF, folder tests/avv_tests (648812c1) [hist:2026-10-06].
- 10-07..08: avv_init()/avv_eth_common, first SDMA egress test; commits ba29454a (AVV init), 9b0c67e6 (sdma_egress_frame_tx), e6b22240 (osa_baremetal flush/invalidate) (10-08) [static].
- 10-09: SDMA-only loopback (f84d3e59); 10-10: egress disabled-queue (76de4dba), frame-size + wraparound (c7fc3f85), EtherType 0x88B5 test frames; plan for PC UART automation (4a4a7286) [static] [hist:2026-10-10].

### Week of 2026-10-12 (366 prompts)
- 10-12: cpu_port_misconfiguration_drop (a344af37), halt recovery (55afceab) [static].
- 10-13: FOUND HAL recv writes SW_READ_PTR to start of descriptor -> ingress IRQ never clears; own avv_sdma_recv_frame (HW-confirmed) [m:sdma-recv-swreadptr-bug]; UART ctrl stubs (099ab57f); egress tests reviewed one by one [hist:2026-10-13].
- 10-14: ingress interrupt/wraparound/frame-size/exhaustion/recovery tests (9117b8e1, fc5c3795, aeaf33dc); TEST_ABORT after TEST_FAIL; CPU port PCP 0xE [static].
- 10-15: disabled-ingress-queue park found (722 RTL) [m:sdma-722-notready-queue-holds-frame]; 10-16: all-TC tests, PC automation scripts, 16 KB queues (a08bc3f3) [hist:2026-10-16].
- 10-17: queue-reset static-block alias RCA (HW-confirmed) [m:sdma-722-queue-reset-static-block-alias]; SW_READ_PTR periodic update, HW_WRITE_PTR prediction (05242d0e); first SDMA test-plan sheet (ba78192b) [static].
- 10-18: FDB insert bank A/B/CAM, capacity 516, remove tests (8083aaaf) [static].

### Week of 2026-10-19 (497 prompts; busiest week)
- 10-19: FOUND 722 FDB lookup ignores BANK_B (RTL + HW) [m:fdb-722-lookup-ignores-bank-b]; FLUSH keeps CAM [m:fdb-flush-does-not-clear-cam]; CAM persist/flush tests; FDB helpers (132ebe79); avv_tests -> tests_avv (9fc3a95d); automation scripts commit (5d1fdd92); AVV Switch sheet in BB_AVV_NW.xlsx; surviving transcript 7a12723f starts [static] [s:7a12723f].
- 10-20: learning tests 012-017 commits; FMR CONFIG_MODE cold-boot fix (avv_fmr_init); CPU port never learns; feat/avv_statistics "Initial Commit" (236b30fa) [s:7a12723f] [static].
- 10-21..22: trap group avv_trap.c (capacity/miss/all/remove); RGMII_SEL straps changed 0,0 -> 1,1 (10-22) [s:7a12723f] [static].
- 10-23: FOUND TRAP_LLC_2 dead [m:trap-llc-2-dead-in-rtl]; LLC Jira question; known-issues doc; SDMA_AVV_022 cpu_port_unmarked_fdb_forwarding (4576079d) [static].
- 10-24: AVV_TEST_PORT_1/2 macros, untagged-AFT trap tests 032-035, multiple-rule-match, btc804 Python 3.6 script (205f4087) [static].
- 10-25: VLAN group 037-049, 055-063 (15aba88b); priority tag keeps VID 0 found [m:priority-tag-no-pvid] [static].

### Week of 2026-10-26 (313 prompts)
- 10-26: 723_0_005 bitfile programmed; Claude given btc804 access; FPGA rules + fast SRAM load (~8 s) [m:fpga-board-run-rules] [m:fpga-run-flow]; register expected values for 874_3_007 (423a9295) [static].
- 10-27: macro cleanup (e710ee30); SDMA_AVV_021 long_duration_rx (cdf88a97); PR #52 merged; register re-audit vs 723_0_005 [m:reg-audit-723-branch]; Jira on zeroed ID regs + regmap base mismatch [hist:2026-10-27].
- 10-28: feat/avv_rgmii (GMII RX reset release, RGMII_AVV_000..008, -DAVV_LINK_MBPS), test/reg-audit-723_0_005 (b5e86ac5) [static].
- 10-29..11-01: 723 ETS/FBS TC2FT preemptable default blocks TX; RGMII 100M RX dead, MII 100M TX corruption (FPGA-top clocking); knowledge base ~/claude written (10-30); 100M test matrix FRQ runs 5663/5664 (11-01) [static] [hist:2026-10-29].

### Week of 2026-11-02 (350 prompts)
- 11-02: Confluence AVV Findings page 3571122483 (v4) + bug table; Confluence skills; SDMA reset-corruption reproducer (b2f0a1eb); re-enable SWITCH_AVV_005 / SDMA_AVV_009 (fixed on 723_0_005); port to 874_0_007 + 723_0_005 regmap (8f88013d); unified PC script (0121f106) [static] [hist:2026-11-02].
- 11-03: Bumblebee R-SoC port (d47834d7: bb_soc, RGMII 100M, 512K uncached SRAM, 9600 UART1); SDMA_AVV_997 deterministic + trap 998/999 (c11e3b29); PR #50 merged [static].
- 11-04: STB timer via TIME_init (0f4e0950) [static].
- 11-05: dual-port operation (001693ee; Comcores halt-recovery procedure); PR #51 feat/avv_sdma merged (38/40 commits); mentor task list (18:04) [static] [hist:2026-11-05].
- 11-06: first test-plan update from btc805 R-SoC run 710 (69 tests 0 fail); IRQ-clear Jira [hist:2026-11-06] [s:621eb77e].

### Week of 2026-11-09 (150 prompts)
- 11-11: session 42991a6a starts (229 prompts): hash tests; PR #49 (874_3_006) merged; reply to Christopher on corruption [s:42991a6a] [static].
- 11-12: flood/forwarding tests; FOUND to-CPU override hard-wired to port 5 (run 982) and CAN gateway echo (run 968) [m:flood-to-cpu-override-port5] [m:can-gateway-echoes-multicast]; temp commit 9623b97f [s:42991a6a].
- 11-13: aging/bank switch, VLAN flood/FID tests; FRQ run 1054 92 tests 0 failures; workbook column D update; FMR group; PORT_STATE CPU-exemption bug (run 1059) [s:42991a6a].

### Week of 2026-11-16 (195 prompts)
- 11-16: Jiras filed: PORT_STATE CPU exemption + FLOOD_CONTROL to-CPU (CS-3672/3671) [m:jira-filed-port-state-cpu-exemption]; ZeBu branch merges (9315621e soc API rename, 41a18a63); btc805 PHY probe -5 begins after FRQ reprogram 08:31 [static] [m:check-cmake-platform-before-frq].
- 11-17: regression YAML (978d75ba, b8a4bdde); update-test-plan skill; pdf-read-nodeps skill; Jira gap list (7 undocumented tickets); LLC-tagged and two-SDMA Jira drafts; silent-board RCA (stale CMake platform) [s:621eb77e] [s:81abe79c] [s:854803da].
- 11-18: history split of temp commit into 12-13 commits; SDMA_AVV_997_eg_2 (41a87c8c), SWITCH_AVV_996 gateway echo reproducer (688cd33e), FMR mirroring 098..102 (7cec1cf3), SDMA instance 1 (d4058ec2); Comcores (Carlo) cannot reproduce CS-3647; mail to Prasad [s:42991a6a] [s:854803da] [s:81abe79c].
- 11-19: 723_0_006 RTL shows CS-3647 fixed (rebase flag); 10 MHz clock commit (caa8a436); trap 086 priority per 006 docs (b404ab97); comment out reset-causing tests (da6ebc9e); inbound capture filter (4dae9517) [s:854803da] [s:a93c1454] [static].
- 11-18..20: throughput/latency measurement design (82684f90), DTCM/UTCM move draft [s:82684f90].

### Week of 2026-11-23 (336 prompts)
- 11-23: renumber IDs to BB_SDK_AVV sheet (35758bb3); both LLC slots in 071 (2a6dd20d); RX throughput sweep run 1408 (max 97.53 Mbit/s at 1518 B); coverage README inserted into workbook [static] [s:42991a6a].
- 11-24: FOUND SDMA ingress IRQ is a 1-clock pulse, EDGE_RISING works (runs 1449-1461) [m:sdma-ingress-irq-is-pulse]; SDMA_AVV_011 (b53a2492); SDMA renumbering 000-027; RX throughput temp commit (5fb2e54f); college mid-term deck work starts (31342f03) [s:32545721].
- 11-25: SDMA_AVV_024..026 (23bb3a1a); CTF 10000 frames/TC (e7aba11c); bench_002 TX sweep; benchmark plan rows; PTP capability + single-port testability (597f4964); TSN feature roadmap TSN_AVV_FEATURES.md; statistics RTL study + 36 plan rows (bb76c97c) [static] [s:0ce774a4] [s:bb76c97c].
- 11-26..27: statistics tests implemented; Jira drop-counter question; rule "Comcores Jira short, no internals" [m:comcores-jira-short-no-internals] [s:0b20415d].
- 11-28..29: college presentation clg_presentation.pptx (13 slides) + resume Experience bullets [s:31342f03].

### Week of 2026-11-30 (288 prompts)
- 11-30..12-01: TSS/ToD + full PSFP register study (35810add); btc805 10M ingress dead (runs 1709/1713); 10 MHz edits; statistics runs 1766-1784 (core clear has no effect; CPU-port mcast/bcast counted as unicast; lookup drops not in queue drop_count) [s:35810add] [s:8359bddf] [s:bb76c97c].
- 12-02: code-style cleanup (17 files, 7 subagents); TEST_PRINTF -> TEST_LOG_* (248 calls); PHY-resolved speeds in init; statistics tests commit (f7ad91c8), remove 110/125 (c11b747f); rebase onto dev [s:2c0792e6] [static].
- 12-03: cco_stats_clear API (821d1eb2); SDMA_AVV_026 multi-queue halt investigation (runs 1889-1934); benchmark portable (13416695); PR text pr.md + Jira task text; Statistics Confluence draft; ZeBu automation investigation; full runs 1955 (135 tests 11 fail), 2045 (137/10) [s:597de286] [s:846d40ca] [static].
- 12-04: FMR 096/098-101/995 (55d7de3b); renumber IDs (ecbaca12); SDMA instance 1 -> 0 (dfdbb4d8); CTF 100M->100M not received, 100M->10M works; runs 2101 (143/16) and 2102 (143/17) into workbook [s:597de286] [s:be0a8bd0].
- 12-05: Confluence "Networking test logs" 3639215521 after Atlassian account switch; mid-term college report docx [s:597de286] [s:ad0f5015] [m:atlassian-account-email].

### Week of 2026-12-07 (126 prompts)
- 12-08: non-internship RideFlow deck (side task) [s:0596d391].
- 12-09: Comcores drop_count answer added to Statistics page 3636266813 v3 [s:8fbde882]; PR #66 review fixes (b1dfc288 PHY flags, f49e737e ETH_SS fail count, 7804af84 CPU port from config, e3b8651c benchmark timing, 2bf58a15 ZeBu clock macros) [s:95dc7d36] [static].
- 12-10: ZeBu bring-up (PHY MDIO addresses 0..2, FW DONE marker; first ZeBu pass 2/2); test-plan coverage tables + G/H/I text for 122 rows, SDMA sheet (242d1ae1) [s:95dc7d36] [s:242d1ae1].
- 12-11: Jira tasks drafted (P-SoC 006 retest; ZeBu selective AVV = MCUSDK-511); ZeBu column E from logs (32 pass/35 fail switch, 5 SDMA) [s:5c9c9412].

### Week of 2026-12-14 (283 prompts)
- 12-14: %u + TEST_LOG-only rule (8b6cbd60); ZeBu agent campaign: 94 tests -> 82 Pass / 12 Fail, 8 KB drop-threshold RCA [m:sdma-ingress-queue-must-exceed-8k]; MCUSDK-511 first comment [s:8c0da149] [s:404818df] [s:845d97e4].
- 12-15: PR #66 feat/avv_switch merged (76/77 commits); ZeBu commits 16317905 / 870612a0 / revert 2a0cac1f; ZeBu Confluence page 3660121252; mentor KT request -> kt-plan-must-cover; rebase onto dev with 10 MHz (5141513f) [static] [s:845d97e4] [s:13205f4a].
- 12-16: ZeBu follow-ups (SDMA 17/17 Pass); Jira drafts FLOOD_CONTROL gating and priority-tag VID 0; cherry-pick ZeBu commits; VLAN Behaviour Tables on Confluence [s:404818df] [s:87ea9e92] [s:13205f4a].
- 12-17: Comcores confirms CS-3705 (fix in 723_0_007), row 12 on Findings page; bitfile-releases row 15 (ZeBu); ZeBu PR draft + prestart.S draft; dev tip 92aacef7 PR #64 [s:3e095106] [s:79a470a6] [s:b7143a78] [static].
- 12-18..19: CB/QCI/TPU/SFI/SGI/FMI/GCL RTL walkthrough; SFI pass-counter bug recorded [m:psfp-sfi-pass-counters-bug] [s:3037f299]; ~/claude_adarsh bundle created [s:13205f4a].

### Week of 2026-12-21 (190 prompts; incl. 12-20)
- 12-20..23: final company deck in GF template (hand-edited from 12-20) [m:final-ppt-hand-edited] [s:47a8fb3b].
- 12-21..23: PSFP test plan psfp_test_case.md (55 tests) -> workbook rows SWITCH_AVV_134..188 (12-22, +149/150 on 12-23) [s:7a8536a7]; PSFP RTL Q&A + TODO Jiras; 4 Jiras filed 12-22 (CB BANK_SWITCH, flow-meter DEI, PCP2TC source, fmi_drop) [s:a7927af6]; MCUSDK-542 updated [s:9d7f55db].
- 12-23: final presentation delivered ("Pre-Silicon Validation of the 1G TSN Ethernet Switch IP for BumbleBee with an Automated Test Framework"; with co-presenter Yuvaraj); FMI CIR/EIR unit corrected [m:todo-jira-fmi-cir-eir-unit]; PSFP design doc draft (207ad18d); PSFP code session starts (5f53c067) [s:47a8fb3b] [s:207ad18d].
- 12-24: CB sub-hash table-0-only RTL finding [m:cb-subhash-table0-only]; sid_hash_vld not gated (LENGTH=1) RTL finding; SWITCH_AVV_138..151 written; side task (Aditi JPMorgan deck) 12-24..25 [s:5f53c067] [s:a7927af6] [s:e85fc081].

### Week of 2026-12-28 (266 prompts)
- 12-28: PSFP build fixes (os_bf_shf, qci/fmdb/clock sources); benchmark regression RCA (runs 2557-2584; RX ceiling ~82 Mbit/s at 1518 B on 10 MHz core); Confluence benchmarks page 3678602812 v3/v4; commit 3ed2b407 bench_002 fix [s:0054ba76] [s:a393efbf].
- 12-29: SDMA queues in DTCM (70300058; 64 B RX 3.49 -> 36.29 Mbit/s) + Confluence v5; 3 ELF variants (aa1c589a); diag_test bringup recv (95cda0df, MCUSDK-383); kt.md section 5 rewritten; ~/claude_adarsh export refreshed; side tasks (Aditi Sloop deck/report) [s:a393efbf] [s:5e6a71a7] [s:4aef02f1] [s:315c4246].
- 12-30: PSFP tests board-debugged: CB Table-1 sub-hash board-confirmed (runs 2648/2650), PSFP polices trapped/CPU frames (run 2653), 149/150 rewritten as _policed; commit 7275199e (SWITCH_AVV_138..151); MRAM __nvm_origin RCA; full run 2659: 157 tests / 17 failures exactly as predicted; end-term college deck (21 slides) + report (51 pages); this record requested (f476f156) [s:ed329670] [s:5ac967d6] [s:affdc2e6].
- 12-31: internship end date (no evidence beyond 12-30).

## 3. Milestone list (chronological)

| Date | Milestone | Evidence |
|---|---|---|
| 2026-06-08 | Internship start | [hist:2026-11-24] |
| 2026-06-29 | First commit | [c:267b2dc7] |
| 2026-07-17 | First Claude Code session | [hist:2026-07-17] |
| 2026-07-30 | First PRs merged (#10, #17, #19) | [static] |
| 2026-09-08 | Eth-SS register suite merged (PR #23, 61 commits) | [static] |
| 2026-09-22 | First RTL drop (723_0_004) used for answers | [hist:2026-09-22] |
| 2026-10-06 | AVV framework design decided | [hist:2026-10-06] |
| 2026-10-08 | First AVV commits | [c:ba29454a] |
| 2026-10-13 | First IP/driver bug HW-confirmed (SW_READ_PTR) | [m:sdma-recv-swreadptr-bug] |
| 2026-10-26 | Board moves to 723_0_005 bitfile | [m:fpga-run-flow] |
| 2026-11-02 | AVV Findings Confluence page | [hist:2026-11-02] |
| 2026-11-03 | Bumblebee R-SoC port | [c:d47834d7] |
| 2026-11-05 | SDMA AVV suite merged (PR #51) | [static] |
| 2026-11-13 | FRQ run 1054: 92/92 pass | [s:42991a6a] |
| 2026-11-16 | First Comcores bug Jiras filed by intern (CS-3671/3672) | [m:jira-filed-port-state-cpu-exemption] |
| 2026-11-17 | update-test-plan skill | [m:update-test-plan-skill] |
| 2026-11-24 | SDMA IRQ pulse finding | [m:sdma-ingress-irq-is-pulse] |
| 2026-12-14 | ZeBu campaign 82/94 pass | [s:404818df] |
| 2026-12-15 | Switch AVV merged (PR #66); KT requested | [static] [m:kt-plan-must-cover] |
| 2026-12-22 | PSFP plan in workbook; 4 PSFP Jiras filed | [s:7a8536a7] [s:a7927af6] |
| 2026-12-23 | Final company presentation | [m:final-ppt-hand-edited] |
| 2026-12-30 | PSFP tests committed (7275199e); run 2659 157/17 | [s:ed329670] [s:5ac967d6] |
| 2026-12-31 | Internship end | [static] |

## 4. Output counts over time (selected snapshots)

| Date | Snapshot | Evidence |
|---|---|---|
| 2026-11-06 | R-SoC run 710: 69 tests, 0 fail (18 SDMA + 49 switch cells -> Pass) | [s:621eb77e] |
| 2026-11-13 | Run 1054: 92 tests, 0 fail (18 SDMA, 72 switch with rows, 998/999) | [s:42991a6a] |
| 2026-11-17 | Dashboard R-SoC 111 tests, 79 executed/passed | [s:8972242a] |
| 2026-12-02 | Run 1845: 135 tests, 11 fail | [s:597de286] |
| 2026-12-03 | Run 2045: 137 tests, 10 fail | [s:597de286] |
| 2026-12-04 | Runs 2101 (143/16), 2102 (143/17) | [s:be0a8bd0] |
| 2026-12-05 | Mid-term report numbers: 138 planned / 107 executed / 101 passed (R-SoC) | [s:ad0f5015] |
| 2026-12-14 | ZeBu: 82/94 pass (12 fail, all explained) | [s:404818df] |
| 2026-12-17 | ZeBu final tally switch 94 Pass / 18 Fail / 22 Not run (134); SDMA 17 Pass / 14 Not run (31) | [s:79a470a6] |
| 2026-12-20 | Final deck: 162 planned (134 switch + 28 SDMA), 147 coded, 130 FPGA pass, 111 ZeBu pass | [static] [s:47a8fb3b] |
| 2026-12-28 | Workbook: 223 rows; R-SoC switch 121 exec / 105 pass / 16 fail / 11 blocked; SDMA 26/25/1 | [static] |
| 2026-12-30 | Run 2659: 157 tests, 140 pass, 17 fail (all PSFP pass) | [s:5ac967d6] |
