# 10 Deliverables: test plans, KT, design docs, knowledge bases, presentations, reports
scope: Every non-code artefact Adarsh produced during the internship (2026-06-08..2026-12-31): test-plan workbooks and their edit history, KT material, design and knowledge documents (local and Confluence), presentations, reports, resume drafts, PR/Jira text files; plus brief non-internship side tasks. File locations verified on disk 2026-12-30 where stated.
see_also: 00_INDEX.md, 02_timeline.md, 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md, 11_code_inventory_git_tests.md, 12_ai_tooling_and_working_style.md, 13_achievements_metrics_skills.md, 14_open_items_handover.md

## 1. Test plans

### 1.1 `~/test_plans/BB_SDK_AVV.xlsx` (main workbook, "main" in user's words)

- Master on SharePoint `MIPS-SWE/Shared Documents/General/RavenDrive/BumbleBee/AVV/BB_SDK_AVV.xlsx` (link in kt.md); local working copy `~/test_plans/BB_SDK_AVV.xlsx` (last edit 2026-12-28); older diverging copy `~/BB_SDK_AVV/BB_SDK_AVV.xlsx` (2026-11-24); handover copy `~/claude_adarsh/tools/test_plans/BB_SDK_AVV.xlsx`. [static_sources §2.1] [s:13205f4a]
- Whole-SoC AVV workbook, 28 sheets (Overview & Summary, IP Overview, Test Infrastructure, AVV UART, CAN, DMA, VPX, SPI, MRAM, I2C, GPIO, STB, CLCKMP BB, CORVI_SOC, WWDT, 10M-EP, GPT, RCSDMA BB, HPWM BB, SDADC (discarded), SRAM, CLOCK_MMR, CPRSS, CLKCMP, EDLM, AVV SDMA, AVV TSN Switch, bak). Adarsh authored the two networking sheets "AVV SDMA" (xl/worksheets/sheet26.xml) and "AVV TSN Switch" (sheet27.xml). [static_sources §2.1] [s:242d1ae1]
- Sheet layout (both sheets): dashboard rows 3-11 (per platform: Total Applicable, Executed, Passed, Failed, Blocked, Not Run, Execution Coverage, Pass Rate; COUNTIF formulas over the test table); Feature Coverage table from row 13 (Feature Group, Feature Items, Coverage Status, Test IDs, Notes); test table header at row 45 (SDMA) / row 86 (Switch) with columns A Test ID, B Test Name, C Pseudo-SoC FPGA Result, D R-SoC FPGA Result, E ZeBu Result, F Silicon Result, G Setup, H Test Flow, I Validation Criteria, J Notes, K Feature Groups Covered.
- Naming conventions agreed 2026-10-19: sheet "AVV Switch"/"AVV TSN Switch", IDs `SWITCH_AVV_0NN` (000-003 reserved for register tests), `SDMA_AVV_0NN`; test-name column is a plain identifier; description style "Verify ..." one line; bug reproducers numbered from 999 downward (code only, no rows). [s:7a12723f] [hist:2026-11-02]
- Row counts 2026-12-28: AVV SDMA 28 rows (SDMA_AVV_000..027); AVV TSN Switch 195 applicable rows = SWITCH_AVV_000..188 (189) + SWITCH_BENCH_001..006. Total 223 planned (28 DMA, 134 L2 switch, 55 PSFP/policing, 6 benchmarks) as quoted in the end-term report. [static_sources §2.1, §7]
- Dashboard 2026-12-28: SDMA R-SoC 28 applicable / 26 executed / 25 pass / 1 fail (SDMA_AVV_017) / 2 not run (026, 027), P-SoC 27/21/20/1/6 not run, ZeBu 28/21/21/0/7 not run. TSN Switch R-SoC 121 executed / 105 pass / 16 fail / 11 blocked / 63 not run (exec 62 %, pass 86.8 %), P-SoC 57/51/6/138 not run, ZeBu 106 executed / 94 pass / 12 fail / 89 not run. Silicon column empty. Column D not yet updated from FRQ run 2659 (2026-12-30). [static_sources §2.1] [s:5ac967d6]
- Full per-row results: static_sources Appendix A; per-test view in 11_code_inventory_git_tests.md §5.

Edit history (all via raw OOXML zip/XML editing because openpyxl is not installed and pip is blocked; each step left a dated backup `BB_SDK_AVV.xlsx.bak-*`, 21 backups):

| Date | Change | Evidence |
|---|---|---|
| 2026-10-17 | First SDMA sheet from RD_NW_SDK_AVV_Plan (IDs AVV_SDMA_000.., hardware tests only, Setup/Flow/Validation from code) | [hist:2026-10-17] |
| 2026-11-02 | Column D from btc804 FRQ runs 5724/5712; `.bak-2026-11-02`, `-pre-llc-tagged` | [hist:2026-11-02] |
| 2026-11-06 | R-SoC column from btc805 run 710 (69 tests 0 fail; 18 SDMA + 49 switch Not Run->Pass); `-pre-rsoc` | [s:621eb77e] |
| 2026-11-13 | Run 1054 (92 tests 0 fail): 23 switch cells + 18 SDMA cells Not Run->Pass, matched by name (trap section IDs shifted by one); `-pre-run1054` | [s:42991a6a] |
| 2026-11-17 | Run 1061: D131/D132 (SWITCH_AVV_093/094 then) -> Pass; `/update-test-plan` skill created; `-pre-run1061` | [s:621eb77e] |
| 2026-11-23 | Coverage README (69 rows) inserted into section B of `~/BB_SDK_AVV/` copy; `-pre-coverage` | [s:42991a6a] |
| 2026-11-25 | Benchmark rows drafted; dashboard ranges $87:$196; ingress stats rows SWITCH_AVV_110..125, egress 126..137, queue 138..145 (rows 197-232); backups `-pre-dashboard-range`, `-pre-ingress-stats`, `-pre-egress-stats`, `-pre-queue-stats` | [s:0ce774a4] [s:bb76c97c] |
| 2026-12-01 | Statistics IDs matched code (887190fd) | [s:887190fd] |
| 2026-12-04 | Run 2101 (143 tests 16 fail, 39 cells changed) and 2102 (17 fail); SDMA_AVV_010 row inserted; 995->102; stats 111-141 -> 105-135; FRER CTF 102/103 -> 103/104; bench rows -> SWITCH_BENCH_001-006 at end; skill regex accepts BENCH; `-pre-run2101`, `-pre-run2102`, `-pre-renumber` | [s:be0a8bd0] |
| 2026-12-10 | Feature-coverage tables rebuilt (switch rows 13-80, SDMA rows 13-40; Coverage Status from column D, later relabelled with real reason Failed/Blocked/Not Run); Setup/Flow/Validation (G/H/I) written for rows 105-226 and SDMA 70-73 by 5 parallel subagents from code; `-pre-summary`, `-pre-ghi`, `-pre-sdma`, `-pre-status` | [s:242d1ae1] |
| 2026-12-11 | Column E (ZeBu) from 8 uart0 logs via skill with `--col E` and a local http.server mock of the FRQ API: SDMA 5 Pass; switch 32 Pass / 35 Fail; `-pre-runzebu` | [s:5c9c9412] |
| 2026-12-14..16 | Column E reset to the 12-14 campaign only (82/94 pass), later follow-up passes (SDMA 17/17, +12 switch passes) via `zxlsx.py`; `-pre-zebu` (12-14, 12-16) | [s:404818df] |
| 2026-12-22 | 53 PSFP rows SWITCH_AVV_134..186 (rows 221-273; columns A, B, J only); benchmarks moved to rows 274-279; `-pre-psfp` | [s:7a8536a7] |
| 2026-12-23 | 2 exempt tests inserted as 149/150, following PSFP rows -> 151-188; benchmarks rows 276-281; `-pre-psfp-exempt` | [s:7a8536a7] |

Known workbook defects (2026-12-30): feature-coverage table IDs not all renumbered; row 92 note stale; SDMA_AVV_000-003 marked Pass though covered only by tests_baremetal register tests; SWITCH_AVV_149/150 still named `_exempt` (code `_policed`, behaviour corrected); SWITCH_AVV_143 name differs from code (`switch_qci_sti_insert` vs `_insert_pcp`); 151/157 descriptions say MaxSDU 500/1000 B while code uses 100 B; statistics code IDs offset from sheet; SWITCH_AVV_079 notes give a priority order that differs from the code; two diverging copies (`~/BB_SDK_AVV/` vs `~/test_plans/`). [s:242d1ae1] [s:5f53c067] [s:13205f4a]

### 1.2 Other plan files

| File | Content | Evidence |
|---|---|---|
| `~/test_plans/BB_AVV_NW.xlsx` (2026-10-27) | Early networking plan; sheets "AVV SDMA" and "AVV Switch" created 2026-10-19 (Register Access 000-003, FDB Management 004-012, Learning Engine 013-018; 19-test dashboard); 52 IDs | [s:7a12723f] |
| `~/test_plans/RD_NW_SDK_AVV_Plan.xlsx` (2026-11-02, the "sample") | RavenDrive networking SDK AVV plan (sheets Overview & Summary, RD Networking SDK IP Overview, Test Infrastructure, AVV Template, AVV TSN Switch, AVV SDMA, Conclusion, NW AVV points); Adarsh rewrote vague trap and forwarding descriptions 2026-10-20 | [s:7a12723f] |
| `~/test_plans/AVV_SDMA.xlsx` | SDMA list; 7 software tests moved in as SDMA_AVV_026..032 on 2026-10-19 (queue init/enable/reset/invalid config/undersize/oversize egress) | [s:7a12723f] |
| SDMA test plan (Aug) | Columns S.No/IP block/Test Category/Test Type/Test Name/Description/Method/Pass-Fail/Status/Note | [hist:2026-08-28] |
| Loopback test plan (Sep) | Short names (fdb_multicast, fdb_capacity, qci_max_sdu ...) with pass/fail criteria and APIs; one-line descriptions for every enabled test in `tests/loopback_tests/loopback_tests.c`; mentor asked to add missing TSN tests | [hist:2026-09-03] [hist:2026-09-08] |
| Functional test plans from driver | From `tsn/fmdb.c`, `frer.c`, `qci.c` (2026-08-18) | [hist:2026-08-18] |
| `~/docs/SWITCH_AVV_COVERAGE_README.md` (2026-11-17/23) | Feature Coverage table for "AVV TSN Switch" in old numbering (11 groups; 4 ethertype trap tests marked Fail); user chose README instead of editing Excel | [s:8972242a] |
| `~/some_imp_files/tsn_switch_summary_draft.md` (2026-12-10) | Draft of rows 13-80 A-E coverage | [s:242d1ae1] |
| `~/some_imp_files/psfp_test_case.md` (2026-12-21..23) | 55 PSFP tests "name - description", one line each (hash 3, CB mask/table 6, STI 4, TPU 4, SFI 7, FMI 13, stream gate 12, SFI stats 6); became sheet rows 134-188 | [s:7a8536a7] |
| `~/some_imp_files/zebu_basic_tests.md` (2026-12-11..16) | 20- and 10-test ZeBu basic lists, 134-line switch checklist + 31-line SDMA checklist with Pass/Fail/Not run (95 Pass / 22 Fail / 88 Not run on 12-16) | [s:404818df] |
| Benchmark plan rows (2026-11-25) | 8 rows drafted (L2 throughput/latency eth0<->eth1, L3, L4); became SWITCH_BENCH_001-006 | [s:0ce774a4] |

## 2. KT / handover material

- Mentor request (Teams, 2026-12-15) for a KT plan; mentor meeting points saved as 10 must-cover items: unmerged branches, undocumented test ideas, pending AVV, know-how (ZeBu, R-SoC, P-SoC, automation), how you work, AVV test plan creation, code flow, backups of AI conversations/OneNote/Outlook, where to start, roadmap. [m:kt-plan-must-cover] [s:13205f4a]
- `~/some_imp_files/kt.md` (file was at `~/work/kt.md`, moved 2026-12-29; `~/work/kt.md` absent 2026-12-30). Sections: 1 What I worked on (PHY complete and merged; AVV in progress, file list, platforms R-SoC/P-SoC/ZeBu); 2 Documents (10 Confluence links, SharePoint test plan, column D R-SoC / E ZeBu, Comcores Jira responses in Swapnil's repo `swp-comcores-jira-export`); 3 Open branches (`feat/avv_switch`, `feat/zebu-networking-bringup`, `feat/regression-testing-rsoc`); 4 Open issues (RGMII on R-SoC: RX+TX only at 100M, 1G RX only, 10M TX only; CTF fails 100M->100M, works 1G->10M/100M; test 723_0_007 when bitfile out); 5 How I work (methodology + 7-step row-to-code process, rewritten 2026-12-29 by merging two versions) [s:4aef02f1]; 6 What to pick up next (Statistics DONE, PSFP WIP, MQPRIO, CBS, TAS, FRER, WRED, Qbu, PTP/ToD with register offsets; "Port, PHY, MDIO" section from TSN_AVV_FEATURES.md went missing); 7 To-dos from the KT session (automation README -> Confluence 3678864469 done; CTF bug -> CS-3715 filed; workflow section done; PSFP status in Excel done; finish PSFP; RGMII 1G and 10M TX question; test RTL 007 on P-SoC); 8 AI chats (empty). [kt.md]
- Open-issue mining for KT: 4 subagents over 45 stored chats (~93 MB) + branch audit of 45 refs -> 63 open issues and 6 unique branches (not saved to a file). [s:13205f4a]
- `~/claude_adarsh/` handover bundle (113 MB on 12-18, updated 2026-12-29): memory/ (snapshot of work-repo memory), transcripts/ (Claude Code JSONL 2026-11-16..12-29, 90 entries incl. subagent folders; presentation chats and Aditi project excluded; small lookup chat a1055e42 kept), skills/ (update-test-plan, comcores-upstream-integration, ~30 shared skills, agents, workflows), knowledge_base/ (~/claude files, CLAUDE.md, settings.json, page_3571122483.txt), zebu/ (zrun.sh, zsel.py, zparse.py, zsummary.py, zxlsx.py, test_automation.py/.sh, requirements.txt, README with host blockers, zebu_avv_run.md, zebu_basic_tests.md, zebu_confluence_draft.md, zebu_pr.md), tools/ (elf_to_axi_tcl.py, BB_SDK_AVV.xlsx), templates/jira.json.example, README.md. Credentials excluded (jira.json, settings.local.json). [s:13205f4a] [s:315c4246]
- Confluence "AVV PC-side automation scripts — Overview and Setup" (page 3678864469), created from `~/work/automation.md` (2026-12-29; partner-PC setup, venv, launch command, UART1/UART0/Ethernet roles in plain language). [kt.md] [s:a393efbf]
- `~/work/steps.md` (2026-12-29): benchmark run guide for MCUSDK-547 (build with `-DTEST_GROUP=benchmark`, silence partner NIC with nmcli + addr flush, FRQ load/run, bitfile `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx`, pipeline `rsoc_nw_0.4.1_sram`, UART0 9600). Not found on disk 2026-12-30. [s:a393efbf]

## 3. Design and knowledge documents

### 3.1 Confluence pages created or substantially edited (space MSP unless stated; details and versions in 09)

| Page id | Title | Origin / last known version |
|---|---|---|
| 3515221421 | L2 Switch Fundamentals | from `~/Notes/L2 Switch Fundamentals.md` |
| 3515221445 | FDB (Forwarding Database) Design | from `~/Notes/FDB.md`; v4 2026-12-16 added "Note: no learning on the CPU ports" [s:13205f4a] |
| 3515646312 | VLAN Handling in the cco874 Switch | from `~/Notes/document2.md`; v4-v6 2026-12-16..18 VLAN Behaviour Tables (ingress, egress, priority-tagged VID 0; "Internal VID") [s:13205f4a] |
| 3523215739 | SDMA | from `~/Notes/SDMA.md` |
| 3539173914 | FMR (Forward Mode Resolution) | from `~/Notes/FMR.md` |
| 3636266813 | Statistics Counters: Ingress, Queue, and Egress Overview | from `~/some_imp_files/statistics.md` (2026-12-03); v3 2026-12-09 section "Some Counter Behaviours Confirmed by Comcores" [s:597de286] [s:8fbde882] |
| 3571122483 | BB1.0 TSN Switch Subsystem IPs AVV Findings: Facts and Issues Identified During Testing (TSN switch + SDMA) | started 2026-11-02 as "AVV Findings ... 722_0_003 Release"; v46 2026-12-17 added row 12 (CS-3705) [s:3e095106] |
| 3542942574 | Comcores Jira Responses & Clarifications | v14 2026-11-19 (16 tickets) [s:0b20415d] |
| 3660121252 | ZeBu/BB Networking bring up, configs and issues | published 2026-12-15 (ASD-STE100); v5 2026-12-16 heading "AVV test status on ZeBu" [s:845d97e4] |
| 3639215521 (space MHE) | Networking test logs | table S.No., Commit ID, Branch, Platform, TSN release, Bitfile, Link to logs, Notes; v2 2026-12-05 [s:597de286] |
| 3678602812 | Comcores TSN Switch Performance Benchmarks | Baremetal section v3/v4 2026-12-28 (runs 2577/2584), v5 2026-12-29 DTCM row (run 2610) [s:0054ba76] [s:a393efbf] |
| 3678864469 | AVV PC-side automation scripts — Overview and Setup | 2026-12-29 [kt.md] |
| 3542188113 | Bumblebee/RavenDrive Bitfile releases with Comcores IPs | row 15 (ZeBu) v25 2026-12-17 [s:79a470a6] |
| 3436872026 | MIPS<->Comcores SW weekly syncup (12-08-2026) | v13 (2026-08-12), register doc discrepancy list [s:13205f4a] |
| others edited | Networking Weekly H2'2026 (3418718528), Bumblebee AVV Test Plan review comments (3519447884), FDB Architecture (3529343696, other author), RTL-only findings list "List of things that could only be understood from Comcores RTL" (3542188076), RavenDrive HelloWorld SW bring-up (3283323008), Networking Team Tech talks (3531473506), personal Overview (3336503415) | [s:13205f4a] |
| draft only | PSFP/Qci design notes `~/some_imp_files/psfp_design.md` (~40 KB, ASD-STE100, 7 sections, worked 20 Mbit/s camera-stream example, 200/800 us schedule example); not published; lines 157-158 "Frames That PSFP Does Not Check" wrong after the 12-30 policing finding | [s:207ad18d] [s:ed329670] |

### 3.2 Local documents

| Path | Date | Content | Evidence |
|---|---|---|---|
| `~/Notes/` (git repo, all commits by Adarsh 09-26..10-19): `FDB.md` 36 KB, `SDMA.md` 31 KB, `FrameParser.md` 21 KB, `FMR.md` 20 KB, `RX_PORT_LAYER.md` (Comcores Q&A incl. Javier's rate_sel answer), `TPU.md`, `L2 Switch Fundamentals.md`, `document2.md` (VLAN), `FrameFlow.html` (SVG frame flow), `To_do_things.txt` (CTF prerequisites Jira draft) | 2026-09-26..10-19 | Switch block docs; basis of the Confluence design pages; Issue 1 (722 not-ready queue stores frames) and Issue 2 (single-queue reset corruption) recorded 10-19 | [static_sources §5] |
| `~/Notes/Claude_ref_files/{codebase_map.yaml (328 lines), docs_map.yaml (1514), rtl_map.yaml (733)}` | 2026-09-26..10-05 | AI reference indexes of repo, 723_0_004 docs and RTL | [static_sources §5] |
| `~/documents/document.md`, `document1.md`, `document2.md`, `sdma.md` | 2026-09-20..25 | First KB articles (table terminology + Change Buffer; flooding/multicast/broadcast registers; rehash and two banks; VLAN); basis of the 09-25 tech talk; folder absent 2026-12-30 | [hist:2026-09-20] |
| `freertos.md` | 2026-10-06 | FreeRTOS basics notes; not found 2026-12-30 | [hist:2026-10-06] |
| `tests/tests_avv/docs/trap_debugging.md` (trap priority, AFT rules, offsets, egress VLAN action table) and `avv_known_issues_722.md` (SDMA disable, 8 KB threshold, BANK_B, priority tag issue 5) | 2026-10-23..25 | Untracked working-tree docs; not found on disk 2026-12-30 | [hist:2026-10-23] [hist:2026-10-25] [m:docs-only-what-was-asked] |
| `~/docs/TSN_AVV_FEATURES.md` | 2026-11-25 | Remaining TSN feature roadmap, 10 points, register block map (MACsec 0x2740 and CAN gateway excluded) | [s:bb76c97c] |
| `~/docs/queue_drop_count_reasons.md` | 2026-12-01 | Two tables: drop_count per Christopher vs per 723_0_005 RTL (RTL table later shown wrong by run 1784) | [s:bb76c97c] |
| `~/docs/SDMA_RX_THROUGHPUT.md`, `~/some_imp_files/sdma_rx_throughput_sweep.md` | 2026-11-23 | Run 1408 RX sweep: max 5.35 (64 B) .. 97.53 (1518 B) Mbit/s | [s:42991a6a] |
| `~/some_imp_files/latest_throughput.md` | 2026-12-28 | Run 2577: 3.49 / 6.98 / 13.96 / 27.87 / 55.58 / 82.21 Mbit/s (64..1518 B), ~6,800 fps ceiling | [s:0054ba76] |
| `~/docs/cmd.md` | 2026-11 | PC-side commands (nmcli unmanage, launch test_automation.sh, pktgen) | [static_sources §6] |
| `~/docs/Internship_Work_Summary.md` (also once in tests/tests_avv/src) | 2026-11-24 | Copilot-generated resume-style summary ("Embedded Networking & Ethernet Switch Validation Intern") | [s:31342f03] |
| `~/some_imp_files/statistics.md` | 2026-12-03 | Statistics counters doc (IS 16 counters/port at 0x1CC4, ES 4/port 0x24A4, QS 48 rows 0x2144; CONTROL/STATUS; CLEAR_ALL; byte counting) | [s:597de286] |
| `~/some_imp_files/.psfp_chat_notes.md` | 2026-12-23 | 40 KB digest of PSFP chats (findings, conflicts, Jira table #1-#7) | [s:207ad18d] |
| `~/some_imp_files/prestart_draft.md` | 2026-12-17 | `bsp/product/soc/bumblebee/src/prestart.S` draft to power SRAM_1 before `_start` | [s:b7143a78] |
| `~/some_imp_files/zebu_avv_run.md` (also `~/claude/zebu_avv_run.md`), `zebu_confluence_draft.md`, `zebu_pr.md` | 2026-12-11..17 | ZeBu runbook (Way A listener / Way B direct), Confluence source, PR text | [s:95dc7d36] [s:845d97e4] [s:b7143a78] |
| `~/.claude/plans/shimmering-roaming-biscuit.md` | 2026-12-14 | ZeBu campaign plan (Haiku runners, Opus analyst) | [s:95dc7d36] |
| `~/zebu_logs/2026-12-1{4,5,6}/` | 2026-12-14..16 | ZeBu campaign records (summary.md, STATUS.md, results.tsv, runs/, failed_logs/, passed_logs/) | [s:404818df] |
| `~/some_imp_files/run1955_uart0.log`, `run2584_uart0.log`; `~/work/run2610_uart0.log`, `run_1237_uart.log`, `run_1248_uart.log` | 11-23..12-29 | Raw FRQ UART logs (some later moved/removed) | [s:be0a8bd0] [s:0054ba76] |
| `~/automation_scripts/` (git): `elf_to_axi_tcl.py`, `uart2_avv_rgmii100.log`, `uart2_run_723_regaudit.log` | 2026-10-26..29 | btc804 fast loader and logs | [m:fpga-run-flow] |

### 3.3 Knowledge bases written with Claude

- `~/claude/` (2026-10-30, updated to 2026-12-19; mirrored in `~/claude_adarsh/knowledge_base/`): README.md (index + btc804 board summary), 01_rtl_releases.md, 02_phy_dp83865.md (register table verified against code 2026-11-17), 03_fpga_board_and_scripts.md (VLAN ID ranges stale since 11-12 renumber), 04_codebase.md, 05_known_hw_issues.md (PSFP pass-counter bug added 12-19), eth_100m_knowledge_base.md, 100m_test_matrix.md, fpga_run.md, zebu_avv_run.md; plus PDFs PHY_DP83865.pdf (TI AN-1263) and EB-PDS-GbitEthernet. Details in 07 and 12. [static_sources §4.1] [m:claude-knowledge-base]

## 4. Presentations

| Deck | Date / audience | Content | Files | Evidence |
|---|---|---|---|---|
| Internal tech talk (switch + SDMA) | 2026-09-25, networking team ("Networking Team Tech talks") | 10 slides from document.md/document1.md + sdma.md: block flow, SDMA diagram, fill-level formula `((SW_write_ptr - HW_read_ptr) << 3) & (queue_size - 1)` | in ~/documents (absent now) | [hist:2026-09-25] |
| Single-slide frame-flow diagram | 2026-10-09 | HTML frame flow (no blue), RX MAC purpose | `~/Notes/FrameFlow.html` | [hist:2026-10-09] |
| College mid-term deck "Automated Validation Framework for an Ethernet Switch and DMA Engine on FPGA" | 2026-11-24..29, MNIT Jaipur | 13 slides, sanitised (no Comcores, proFPGA, RavenDrive, release numbers, hostnames, register names, bugs, throughput numbers): cover (Adarsh Kumar Malviya, 2023UEE1046, MNIT, "Internship at GlobalFoundries, 8 June 2026 to 31 December 2026"), contents, intro, problem + 5 objectives, platform diagram, 4-phase chevrons, Phase 1 UART protocol, Phase 2 DMA, Phase 3 L2 six cards, Phase 4 RX throughput method, learning and challenges, conclusion, thank you; stdlib PPTX generator, template1 (navy academic), MNIT + GF monogram logos (GF logo from Confluence brand-assets page 3162832919) | outline `~/docs/PPT_Outline.md`; `~/presentations/temp/clg_presentation.pptx` (+ `.before_thankyou`), `build_clg.py`, `t1_style.py`, `add_thankyou.py`, `pptx_gen.py`, `template1-3.pptx`, `logos/` | [s:31342f03] |
| Final company presentation "Pre-Silicon Validation of the 1G TSN Ethernet Switch IP for BumbleBee" (subtitle "with an Automated Test Framework") | 2026-12-23 (Wed), interns in pairs (co-presenter Yuvaraj), ~30 min to Thank You + Q&A | GF corporate template (orange FF6012, Arial/Arial Black, "GF Confidential – Need to know" footer, official legal slide), built by `make_gf_template.py` then hand-edited from 12-20 and patched per slide; 31 slides incl. 7 parked after Thank You (slide 24); title slide: Embedded Systems Intern, MIPS (a GlobalFoundries company), mentor Swapnil Agarwal (manager name and date removed by user); slides: Project Goals (Layer-2 networking features of Comcores 1G TSN Switch and SDMA before BumbleBee silicon; 5 steps PHY bring-up / test plan 162 / test suite / runs on R-SoC FPGA, P-SoC FPGA, ZeBu / results), Where the Switch Sits in BumbleBee (PRD diagram, Confluence 3389128847), subsystem + switch IP diagrams redrawn from manuals, Why It Was Needed (Before/After table), How It Works (bench setup "AVV Test Runner", no tshark/pktgen), The Protocol (egress/ingress panels), How the SDMA Moves Frames, Ingress/Lookup/Egress diagram slides, Functionality Validated SDMA + switch, Test Execution Summary (SDMA 28 planned / 27 coded / 25 R-SoC pass / 17 ZeBu pass; TSN 134 / 120 / 105 / 94; total 162 / 147 / 130 / 111; failed FPGA/ZeBu SDMA 1/0, TSN 16/12, total 17/12; 6 Confluence pages published), Issues table (11 rows after removing the CAN gateway row; status mapped to "Fixed in BB1.0" / "Fixed in BB2.0" / "Doc fix in BB2.0"; CS numbers removed), challenges/learnings (final wording not confirmed), next steps; speaker notes slides 1-7 (budget: opening 6 min, work 15, results 4, challenges 2.5, next 2.5). Manager disliked the word "Validation" (12-22); suggested rename "Pre-Silicon Bring-up and Testing ..." not confirmed as applied. | `~/presentations/final_presentation/Final_Presentation_GF_Template.pptx` (+ "- Copy"), `make_gf_template.py` (never rerun), `patch_why.py`, `patch_results_links.py`, `template.pptx`, `assets/`, `previews/`; outline `~/some_imp_files/final_intern_ppt.md` (22 slides) | [s:47a8fb3b] [m:final-ppt-hand-edited] |
| College end-term deck "Pre-Silicon Validation of an Automotive TSN Ethernet Switch with an Automated Test Framework" | 2026-12-30, MNIT end-term panel (different panel) | 21 slides, anonymised (grep-verified: no comcores/bumblebee/zebu/jira/frq/btc80 strings); slide 3.2 Aim of the internship (MCU with many IPs, networking team in charge of the Ethernet switch IP); "Results at a glance": 220+ planned, 130 passed on FPGA, 140+ executed, 10+ hardware issues, 8+ technical documents + KT; "Learnings and the way forward"; slide 8 "Platform setup" | `~/Adarsh_Shared/Adarsh_SemWaiver/Adarsh_EndTerm_Presentation.pptx`, `Presentation_Outline.md` (34 + 4 backup slides; Part C internal work list; Part D names to scrub), `deck_build/build_deck.py`, `Sample/Sample1.pptx` (= mid-term deck), `Sample2.pptx` (= company deck) | [s:affdc2e6] [m:adarsh-endterm-presentation] |

- Presentation tooling (no pip/npm/LibreOffice on the machine): stdlib PPTX writer `~/presentations/temp/pptx_gen.py` (connector() arrows added 12-08), rendering checked through Windows PowerPoint COM via powershell.exe (`render.ps1`, `rerender.sh`); rule: fill boxes with text, grow box before shrinking font, 13 pt floor; never regenerate a hand-edited deck. [m:pptx-generator-no-deps] [m:slides-fill-box-text-size] [m:final-ppt-hand-edited]

## 5. Reports

| Report | Date | Content | Files | Evidence |
|---|---|---|---|---|
| Mid-term internship (training seminar) report | 2026-12-05 | Word doc in MNIT EE "Training Seminar Report" format modelled on friend Gaurav Singh's report (2023UEE1093); title page: Adarsh Kumar Malviya, 2023UEE1046, Electrical Engineering, GlobalFoundries, "Submitted To: Dr. Anil Swarnkar"; acknowledgements Reporting Manager Prasad Jondhale, Mentor Swapnil Agarwal; abstract: 8 June to 31 Dec, continuation of Summer + Semester internship; chapters 1 Introduction & Objectives, 2 Company/Product/Architecture (MIPS company paragraph trimmed twice), 3 Work Done (4 phases), 4 Mapping Engineering Concepts, 5 Results & Learning (5.1 "Test Coverage and Validation Impact": 104 switch tests, 88 executed / 82 passed on R-SoC; SDMA 34 / 19 / 19; unified draft 138 planned / 107 executed / 101 passed, not applied at session end), 6 Conclusion; architecture SVG; stdlib docx writer | `~/presentations/temp/Adarsh_Internship_Report.docx` (+ "- Copy"), `docx_gen.py`, `build_report.py`, `architecture_diagram.svg`; 18-page PDF `Adarsh_SemWaiver/Resources/Adarsh_Internship_Report_2.pdf` | [s:ad0f5015] |
| End-term internship report | 2026-12-30 | 51 pages (12 prelim + 38 body), 27-28 figures, 18 tables, 9 chapters + appendices A (command protocol) and B (example test case); section 3.2 L2 switching based on Confluence 3515221421 (read-only, not cited); numbers: 223 test cases (28 DMA, 134 L2 switch, 55 policing, 6 benchmarks); Table 14: FPGA prototype 1 147 run / 130 pass / 17 fail (88 %), FPGA prototype 2 78/71/7 (91 %), emulator 127/115/12 (91 %); case study "missing receive interrupt" (1-clock pulse vs level-triggered APLIC); throughput "~97 Mb/s" (sweep table not found); intern described as "an intern in the networking team" (not owner); not saved through Word (Word adds "GF Confidential" label) | `~/Adarsh_Shared/Adarsh_SemWaiver/Adarsh_EndTerm_Internship_Report.{docx,pdf}`, `Report_Outline.md`, `report_build/{build_report.py, docxlib.py, diagrams.py, figs.py}` | [s:affdc2e6] |

## 6. Resume and summaries

- Resume source `~/presentations/temp/Adarsh_resume.pdf` (B.Tech EE, minor CSE, MNIT Jaipur Aug 2023-, CGPA 8.45; LeetCode 2000+ Knight, Codeforces 1400+ Specialist, IICPC rank 947/13000+; projects Secure E-commerce Platform with JWT and RBAC, Travel Recommendation System). [static_sources §0]
- Experience drafts (2026-11-29): "Embedded Software Intern, GlobalFoundries, Jun 2026 to Dec 2026", 6 bullets placed between Technical Skills and Achievements; STAR long form (6 items); 3 STAR bullets (UART framework 100+ tests; DMA + L2 suites; DP83865 bring-up + pktgen throughput + Jira reporting incl. level vs edge interrupt). Delivered in chat, resume file not edited. [s:31342f03]
- `~/docs/Internship_Work_Summary.md` (Copilot, 2026-11-24) is the earlier generic summary. [s:31342f03]

## 7. PR, Jira and email text files (content in 09)

- `~/some_imp_files/pr.md` (PR #66 text, 2026-12-03); `~/some_imp_files/zebu_pr.md` (ZeBu PR, 2026-12-17); `~/some_imp_files/jira.md` (internal Jira task "Develop AVV tests for the 1G TSN switch on the Bumblebee RSoC FPGA, with PC-side automation" = MCUSDK-464); `~/some_imp_files/vlan_jira.md` (CS-3705 text); `~/some_imp_files/jira_final_comment.md` (MCUSDK-511 ZeBu update, 68 % coverage); `~/work/to_document_jira.md` (7 undocumented Comcores tickets, 2026-11-17); `~/work/jira_ctf_100m_corruption_draft.md`, `jira_qci_sti_delete_flush_draft.md`, `jira_eth1_egress_corruption_1g_verify_draft.md`, `confluence_tcm_row_draft.md` (2026-12-29; not found on disk 2026-12-30). Mail drafts to manager Prasad on tagged-LLC trapping requirement (2026-11-18). [s:597de286] [s:b7143a78] [s:621eb77e] [s:a393efbf] [s:81abe79c]

## 8. Non-internship side tasks (brief)

- 2026-07-30: Python Excel filter/pivot script (FundUCN / Family Name / Analyst columns, pywin32 pivot) in `~/work_temp`; unrelated to the switch work. [hist:2026-07-30]
- 2026-08-04: participation repo `~/hackathon/freertos-problem` ("FreeRTOS ECU debug challenge", sawinashe-mips), no user commits. [static_sources §6]
- 2026-12-08: own SE college project deck "RideFlow" (C++ ride-hailing clone `~/presentations/uber_system_design_clone`): 3 light templates, 26-slide `RideFlow_Presentation_WarmPlum.pptx` with DFD L2 and a PSO path-planning paper review. [s:0596d391]
- 2026-12-24..25: redesign of friend Aditi Suman's JPMorgan Corporate Risk internship deck (24 slides + B/W variant) in `~/presentations/aditi_presentation/`. [s:e85fc081]
- 2026-12-29..30: friend Aditi Suman's Sloop (Swyclr Ventures) recommendation-model deck (19 slides) and 40-page Word report in `~/Adarsh_Shared/Aditi_Training_Seminar/`. [s:d75ee96f] [s:82b94e63]
