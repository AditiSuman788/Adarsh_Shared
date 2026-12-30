# 16 Sessions Catalog
scope: every Claude Code chat session of the internship (224 sessions: 221 in ~/.claude/history.jsonl 2026-07-17..2026-12-30 plus 3 transcript-only sessions), with dates, project dir, typed-prompt count, surviving transcript path, topic, links to record files, and duplicate/fork/continuation notes.
see_also: 00_INDEX.md, 01_profile_and_context.md, 02_timeline.md, 03_ws_early_phy_register_tests.md, 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 11_code_inventory_git_tests.md, 12_ai_tooling_and_working_style.md, 14_open_items_handover.md

## 1. Sources and how to use this file
- Session list and prompt counts: ~/.claude/history.jsonl (4,614 typed prompts; fields display, timestamp, project, sessionId). Only the typed text survives there; replies and "[Pasted text]" bodies do not.
- Transcripts: 76 sessions survive as JSONL (manifest /tmp/irec/manifest.json at build time). Two stores: ~/claude_adarsh/transcripts/ (handover copy, sessions up to 2026-11-29 plus later copies; 90 entries incl. subagent folders) and ~/.claude/projects/<project-dir>/<uuid>.jsonl (live). Transcripts before 2026-11-16 were not retained except the long-running 7a12723f (from 2026-10-19) and 42991a6a (from 2026-11-11).
- Per-session extraction notes (deduplicated digests) existed at build time in /tmp/irec/notes/batch_00..10.md and /tmp/irec/digests/NNN_<date>_<id>.md; the digest file name is given in the Transcript column.
- Resume a session: `claude --resume <full-uuid>` from the same project dir (full uuid = transcript file name).
- Dates are local time (IST) from history timestamps; transcript-only sessions use manifest UTC start/end.
- Prompts = number of typed prompts in history (0 for transcript-only). "msgs" = new (non-duplicate) messages in the transcript digest; "dup" = messages already present in another session (fork/continuation).
- Topic text is from history prompts (Jul..mid-Nov) or transcript notes; [s:<id>] in other files refers to the first column.

## 2. Summary counts
- 224 sessions; 76 with surviving transcript; 148 history-only.
- 49 trivial sessions (greeting, /model, /effort, /resume, settings fixes, lookups with no work).
- 7 sessions are non-internship side tasks: 3b407a27 Excel script, 0596d391 RideFlow deck, e85fc081 Aditi JPMorgan deck, d75ee96f and 82b94e63 Aditi Sloop deck/report, failed attempts 153f30e8 and 5b60b7a2 (affdc2e6 is the intern's own anonymised college deck/report, counted as a deliverable); details only in 10_deliverables_docs_presentations.md.
- Largest by typed prompts: 42991a6a (229), 56e2ad90 (182), d2ab097a (161), 7a12723f (143), 5d28df63 (139), bb76c97c (137), 1ffdbcc7 (132), 95dc7d36 (125), d7409a3d (105), 64777f15 (101), df5f2fdc (101).
- Largest transcripts (new msgs): 7a12723f 1912, 42991a6a 1856, bb76c97c 1166, 597de286 1166, 404818df 985 (+933 dup), 95dc7d36 948, a393efbf 868, 0054ba76 734, 47a8fb3b 675, 32545721 647, 2c0792e6 640.
- Project dirs: ~/work (most), ~/new_release/swp-comcores-rtos (2026-09-22..10-08), ~/Notes, ~/documents, ~/Releases/{old_release,new_release}, ~/old_release/1G_TSN_SWITCH_SUBSYSTEM_SRC_722_0_003, ~/test_plans, ~/claude, ~/work_temp, ~/presentations/aditi_presentation, ~/Adarsh_Shared.
- Not catalogued: chat c7775fee-c46a-41d7-a969-ee5613268523 (a final-presentation question) was deleted with all traces at the intern's request in session e527cb8e on 2026-12-20 [s:e527cb8e].

## 3. Catalog

| Session | Dates | Project | Prompts | Transcript | Topic | Record files | Notes |
|---|---|---|---|---|---|---|---|
| 306ebcf0 | 2026-07-17..2026-07-17 | ~/work | 3 | N | /init in ~/work; tests_baremetal.elf did not run test_dp83865 group | 03_ws_early_phy_register_tests.md, 12_ai_tooling_and_working_style.md |  |
| 4ca95220 | 2026-07-17..2026-07-17 | ~/work | 8 | N | Run all tests_baremetal from SRAM 0x10000000; linker/map (_start) checks | 03_ws_early_phy_register_tests.md |  |
| 9746ecf8 | 2026-07-20..2026-07-20 | ~/work | 4 | N | Claude org API usage question | 12_ai_tooling_and_working_style.md | trivial |
| 2e1fa2b4 | 2026-07-20..2026-07-21 | ~/work | 10 | N | Minimal bare-metal MDIO PHY register R/W without driver (test_phy_reg.c), delays, os_fpga_iowrite32 | 03_ws_early_phy_register_tests.md |  |
| 5eb33d99 | 2026-07-21..2026-07-21 | ~/work | 6 | N | Pointer-arithmetic bug in MDIO lane address; how to see chat history | 03_ws_early_phy_register_tests.md |  |
| 71fdd29f | 2026-07-21..2026-07-23 | ~/work | 23 | N | Compare test_phy_reg.c with cco_mdio.c; cco_gbl_init needed for MDC; trap on lw at 0xac7004, mcause/mtval printer, PMP question | 03_ws_early_phy_register_tests.md |  |
| 619dd6ab | 2026-07-23..2026-07-23 | ~/work | 4 | N | Make cco874 regmap macros + hw_config.h bases visible to test_Eth_SS_reg_read.c | 03_ws_early_phy_register_tests.md |  |
| fb417e5e | 2026-07-24..2026-07-24 | ~/work | 3 | N | UNITY_SUPPORT_64 via CMake (review comment) for TEST_ASSERT_EQUAL_UINT64 | 03_ws_early_phy_register_tests.md |  |
| 5eff0fc0 | 2026-07-24..2026-07-28 | ~/work | 39 | N | SRAM execution; test_sdma.c RW/WO/RO register tests; SW_WRITE_PTR WO suspicion; test_switch_core.c | 03_ws_early_phy_register_tests.md |  |
| 09b4c234 | 2026-07-28..2026-07-28 | ~/work | 7 | N | README for fix/copilot-pr-review; API error on 115 KB diff | 11_code_inventory_git_tests.md |  |
| c40fb15f | 2026-07-28..2026-07-29 | ~/work | 21 | N | SDMA WO expected values from driver; expected-value headers; frame-parser/lookup register tests; RAM regs moved to WO | 03_ws_early_phy_register_tests.md |  |
| d2ab097a | 2026-07-29..2026-09-02 | ~/work | 161 | N | Main register-test session (161 prompts): lookup engines, TPU/FC, gate, classification, CMU, statistics, ports, ETS, ToD, test_common macros, MDIO+GBL | 03_ws_early_phy_register_tests.md |  |
| 6e95f29d | 2026-07-29..2026-07-29 | ~/work | 2 | N | Summaries of branches test/sram-execution-and-linker-validation and feature/test-Eth-SS | 11_code_inventory_git_tests.md |  |
| 3b407a27 | 2026-07-30..2026-07-30 | ~/work_temp | 13 | N | Unrelated Excel Python filter/pivot script (~/work_temp) | 10_deliverables_docs_presentations.md | non-internship side task |
| b50cb2e7 | 2026-08-04..2026-08-04 | ~/work | 1 | N | MDIO control registers vs lanes question | 03_ws_early_phy_register_tests.md |  |
| 962ea58d | 2026-08-04..2026-08-04 | ~/work | 2 | N | mcause 0xB0000FFE meaning | 03_ws_early_phy_register_tests.md |  |
| d92a0cbf | 2026-08-18..2026-08-18 | ~/work | 1 | N | "-" only |  | trivial |
| 2b919150 | 2026-08-18..2026-08-18 | ~/work | 4 | N | Functional test plans from cco874 tsn/fmdb, frer, qci driver | 06_ws_avv_fmr_stats_psfp.md |  |
| 823c2cda | 2026-08-19..2026-08-19 | ~/work | 2 | N | test_phy.c build break | 03_ws_early_phy_register_tests.md |  |
| baf4e9d1 | 2026-08-19..2026-08-19 | ~/work | 7 | N | UART print mechanism; _write stub for os_printf | 03_ws_early_phy_register_tests.md |  |
| ff3000db | 2026-08-21..2026-08-21 | ~/work | 9 | N | Own test_phy_baremetal.c timeouts vs cco_phy_read; PHY status/advert/reset tests; link up | 03_ws_early_phy_register_tests.md |  |
| 6901bec8 | 2026-08-25..2026-08-26 | ~/work | 2 | N | SDMA memory test options | 04_ws_avv_sdma.md |  |
| 5c973401 | 2026-08-26..2026-08-26 | ~/work | 12 | N | Trace switch<->SDMA RX/TX path in driver; loopback helper | 04_ws_avv_sdma.md |  |
| 90cc4254 | 2026-08-26..2026-08-28 | ~/work | 16 | N | looptest_send_recv, cco_shell, loopback tests (1g_switch_freertos); first SDMA test plan columns | 04_ws_avv_sdma.md |  |
| 898b58f4 | 2026-08-31..2026-08-31 | ~/work | 11 | N | FreeRTOS test_ingress_queue_initialization; HAL sequence; os_flush_kernel_vmap_range bare-metal gap | 04_ws_avv_sdma.md |  |
| b1d843f1 | 2026-09-01..2026-09-02 | ~/work | 26 | N | FreeRTOS test_sdma trap when reading HW write ptr; ILA, CSR print in portASM.S | 04_ws_avv_sdma.md |  |
| 4834ff86 | 2026-09-02..2026-09-16 | ~/work | 5 | N | SDMA is not a general DMA; egress->switch->ingress loopback sketch | 04_ws_avv_sdma.md |  |
| c575b52c | 2026-09-03..2026-09-03 | ~/work | 2 | N | Preset for loopback tests (1g_switch_freertos) | 07_ws_infra_automation_runs.md |  |
| 65cfe01a | 2026-09-03..2026-09-03 | ~/work | 20 | N | lb_test_fdb_multicast analysis; loopback test-plan one-line descriptions (mentor request) | 05_ws_avv_switch_l2.md |  |
| 69f4a74d | 2026-09-04..2026-09-04 | ~/work | 6 | N | helloworld_mram ELF/preset; _write for tests_baremetal | 03_ws_early_phy_register_tests.md |  |
| 76608eea | 2026-09-07..2026-09-07 | ~/work | 16 | N | tests_mannual folder (phy_loopback, phy_linkdown); CPU-port index derived from port count (Jira list) | 03_ws_early_phy_register_tests.md, 08_findings_rtl_bugs_catalog.md |  |
| 3a448cf6 | 2026-09-08..2026-09-08 | ~/work | 4 | N | os_printf in cco_phy_set_config; ret -95; manual test order | 03_ws_early_phy_register_tests.md |  |
| 82a77c08 | 2026-09-08..2026-09-09 | ~/work | 26 | N | Loopback test names/criteria; VLAN basics; pktgen_net_send_raw walk-through | 05_ws_avv_switch_l2.md |  |
| 810c606c | 2026-09-10..2026-09-20 | ~/work | 66 | N | VLAN/AFT; SDMA overflow-check bug suspicion; Comcores Jira drafts (HALT_Q_EGRESS, ingress overflow); manuals; learning FIFO; KB articles | 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md, 09_communications_jira_confluence.md |  |
| b69368e0 | 2026-09-11..2026-09-14 | ~/work | 18 | N | SDMA halt_q_egress / in_flight_hw_read_ptr, IRQs; TSN standards; FDB table model, cuckoo, CAM | 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md |  |
| a68c6b26 | 2026-09-11..2026-09-11 | ~/work | 1 | N | PR description for one-commit branch | 11_code_inventory_git_tests.md |  |
| 71787d03 | 2026-09-15..2026-09-15 | ~/work | 1 | N | "hi" |  | trivial |
| 3b6d578f | 2026-09-16..2026-09-16 | ~/work | 1 | N | "hi" |  | trivial |
| 29e912b0 | 2026-09-16..2026-09-16 | ~/work | 1 | N | Fix malformed Claude Code settings.json | 12_ai_tooling_and_working_style.md | trivial; same as e0744e83, 5f8f8f83 |
| e0744e83 | 2026-09-16..2026-09-16 | ~/work | 1 | N | Fix malformed Claude Code settings.json | 12_ai_tooling_and_working_style.md | trivial duplicate |
| 5f8f8f83 | 2026-09-16..2026-09-16 | ~/work | 1 | N | Fix malformed Claude Code settings.json | 12_ai_tooling_and_working_style.md | trivial duplicate |
| e37ca07c | 2026-09-16..2026-09-16 | ~/work | 1 | N | "hi" |  | trivial |
| 9a3bfdbe | 2026-09-17..2026-09-18 | ~/work | 39 | N | cco_shell command list; new shell command sending raw frame to mini PC; MAC RX debug; stats addresses | 03_ws_early_phy_register_tests.md, 07_ws_infra_automation_runs.md |  |
| 7001499e | 2026-09-17..2026-09-17 | ~/work | 1 | N | "hi" |  | trivial |
| 4016a016 | 2026-09-17..2026-09-17 | ~/work | 1 | N | "hi" |  | trivial |
| c5c62cc2 | 2026-09-18..2026-09-18 | ~/work | 1 | N | "hi" |  | trivial |
| a9146547 | 2026-09-21..2026-09-21 | ~/work | 2 | N | Confluence organisation of 3 knowledge documents | 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md |  |
| 94931042 | 2026-09-21..2026-09-21 | ~/work | 31 | N | Hash rj65 key; trap-by-VLAN; stream-ID hash; CFG_PCP; QinQ; bank A/B; rate_sel Jira drafts | 05_ws_avv_switch_l2.md, 09_communications_jira_confluence.md |  |
| 4a94c3f1 | 2026-09-22..2026-09-22 | ~/new_release/swp-comcores-rtos | 19 | N | looptest_detect_cpu_port; two SDMAs = two CPU ports (723_0_004 tree) | 04_ws_avv_sdma.md |  |
| f8492446 | 2026-09-22..2026-09-22 | ~/new_release/swp-comcores-rtos | 2 | N | /effort only |  | trivial |
| d7409a3d | 2026-09-22..2026-09-29 | ~/new_release/swp-comcores-rtos | 105 | N | RTL-based frame flow, VLAN membership, CTF/PORT_STATE, test descriptions, queue->port/TC mapping (105 prompts) | 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md |  |
| d3ca27cd | 2026-09-22..2026-09-22 | ~/new_release/swp-comcores-rtos | 11 | N | Old-release register discrepancies vs 723_0_004 RTL | 03_ws_early_phy_register_tests.md |  |
| 00827bfb | 2026-09-22..2026-09-22 | ~/new_release/swp-comcores-rtos | 1 | N | /resume only |  | trivial |
| cc98a898 | 2026-09-24..2026-09-25 | ~/new_release/swp-comcores-rtos | 28 | N | Rehash risk; AFT/vlan_en RTL tables; 2-PHY port changes | 05_ws_avv_switch_l2.md |  |
| d61a5d0b | 2026-09-25..2026-09-25 | ~/new_release/swp-comcores-rtos | 2 | N | P_N_ETH_PORTS=2 changes | 03_ws_early_phy_register_tests.md |  |
| dd88e6b3 | 2026-09-25..2026-09-25 | ~/documents | 7 | N | Internal tech-talk presentation (switch + SDMA) from documents | 10_deliverables_docs_presentations.md |  |
| c43c314e | 2026-09-25..2026-09-25 | ~/new_release/swp-comcores-rtos | 1 | N | /resume only |  | trivial |
| 10589514 | 2026-09-26..2026-09-26 | ~/documents | 1 | N | /resume only |  | trivial |
| 0575d021 | 2026-09-26..2026-09-26 | ~/Notes | 1 | N | /effort only |  | trivial |
| 68c0ab0a | 2026-09-26..2026-10-03 | ~/Notes | 69 | N | ~/Notes: Claude_ref_files YAML maps; SDMA.md/FDB.md/FMR/frame-parser docs with RTL checks | 10_deliverables_docs_presentations.md |  |
| 0c624c91 | 2026-09-26..2026-09-26 | ~/Notes | 1 | N | /effort only |  | trivial |
| 4097f3c8 | 2026-09-26..2026-09-27 | ~/Notes | 49 | N | SDMA pointer simulation, FDB/aging/frame-parser docs | 10_deliverables_docs_presentations.md |  |
| 8d731e9a | 2026-09-27..2026-09-28 | ~/work | 30 | N | 2-PHY FPGA adaptation (P_N_USED_* macros), LOOPTEST_CPU_PORT_NUM bug, PR; two-phy-port-audit workflow | 03_ws_early_phy_register_tests.md, 12_ai_tooling_and_working_style.md |  |
| 3b31d7c5 | 2026-09-28..2026-09-28 | ~/work | 4 | N | Prototypes in 1g_switch_freertos.c; release vs debug | 07_ws_infra_automation_runs.md |  |
| 2a400d47 | 2026-09-29..2026-09-30 | ~/work | 34 | N | middleware/diag_test command framework (diag.c/phy.c), arg parsing; no-code-edits rule begins | 07_ws_infra_automation_runs.md, 12_ai_tooling_and_working_style.md |  |
| bd9c286b | 2026-09-29..2026-09-29 | ~/work | 1 | N | diag_test_exec not recognised | 07_ws_infra_automation_runs.md |  |
| bcf2acdd | 2026-10-02..2026-10-02 | ~/work | 3 | N | HALT egress recovery procedure search (code, manuals) | 04_ws_avv_sdma.md |  |
| 39b884c6 | 2026-10-02..2026-10-02 | ~/work | 2 | N | diag phy.c static error; PHY config check | 07_ws_infra_automation_runs.md |  |
| f000330c | 2026-10-03..2026-10-03 | ~/work | 1 | N | diag_handle_bringup (restarted as 6a5de865) | 07_ws_infra_automation_runs.md | continued by 6a5de865 |
| 6a5de865 | 2026-10-03..2026-10-05 | ~/work | 12 | N | diag_handle_bringup command (link check, raw frame per port), PR, Jira draft, flood vector | 07_ws_infra_automation_runs.md |  |
| 7961ccf5 | 2026-10-03..2026-10-03 | ~/work | 7 | N | Where to place AVV SDMA tests; separate folder/ELF decision | 04_ws_avv_sdma.md, 11_code_inventory_git_tests.md |  |
| 03f06ac3 | 2026-10-04..2026-10-04 | ~/new_release/swp-comcores-rtos | 8 | N | cfg_pcp/cfg_cpu_port doc; 802.1Q stream terms, stream parameter table | 06_ws_avv_fmr_stats_psfp.md, 10_deliverables_docs_presentations.md |  |
| d4ac3f73 | 2026-10-05..2026-10-05 | ~/new_release/swp-comcores-rtos | 3 | N | Weekly-syncup PDF register list vs 723_0_004 HTML | 03_ws_early_phy_register_tests.md, 09_communications_jira_confluence.md |  |
| 36fae34b | 2026-10-05..2026-10-05 | ~/old_release/1G_TSN_SWITCH_SUBSYSTEM_SRC_722_0_003 | 4 | N | Flooding to CPU in old release RTL | 05_ws_avv_switch_l2.md |  |
| 815a71dc | 2026-10-05..2026-10-05 | ~/Releases/old_release | 4 | N | Absolute addresses (HW write ptr, rx counters) in old release | 04_ws_avv_sdma.md |  |
| 648812c1 | 2026-10-06..2026-10-06 | ~/work | 38 | N | FreeRTOS basics (freertos.md); AVV design decisions: bare-metal + cco-api, Unity, one ELF, tests/avv_tests | 04_ws_avv_sdma.md, 11_code_inventory_git_tests.md |  |
| a42e383d | 2026-10-06..2026-10-06 | ~/work | 7 | N | /tui usage |  | trivial |
| a5c5391c | 2026-10-07..2026-10-08 | ~/work | 79 | N | avv_init(), first SDMA egress test, PHY/GBL init, queue/TC interleave, subport Jira (79 prompts) | 04_ws_avv_sdma.md |  |
| 47b9a802 | 2026-10-07..2026-10-07 | ~/work | 4 | N | PTP and clock init needed in AVV common | 04_ws_avv_sdma.md |  |
| 84dfe602 | 2026-10-07..2026-10-07 | ~/Releases/old_release | 3 | N | tx_pkt_byte_count absolute address for CPU port | 06_ws_avv_fmr_stats_psfp.md |  |
| bf455b91 | 2026-10-08..2026-10-08 | ~/Releases/new_release | 6 | N | PCP remap with vlan.en=0; two PCP2TC tables; iov | 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md |  |
| 181deb68 | 2026-10-08..2026-10-08 | ~/Notes | 3 | N | paste only (~/Notes) |  | trivial |
| fbf464d5 | 2026-10-08..2026-10-08 | ~/work | 1 | N | Egress halt recovery steps from code | 04_ws_avv_sdma.md |  |
| bafc58f5 | 2026-10-09..2026-10-09 | ~/Notes | 5 | N | Single-slide HTML frame-flow diagram | 10_deliverables_docs_presentations.md |  |
| 8fd51ec0 | 2026-10-09..2026-10-09 | ~/Releases/old_release | 2 | N | Why rehash; VLAN add/del rehash | 05_ws_avv_switch_l2.md |  |
| f50a0d62 | 2026-10-09..2026-10-09 | ~/work | 8 | N | Trap at lhu; queue 5 config; SDMA self loop not received | 04_ws_avv_sdma.md |  |
| b63fae4b | 2026-10-09..2026-10-09 | ~/work | 5 | N | 60-byte frames, reasons | 04_ws_avv_sdma.md |  |
| df2e962d | 2026-10-09..2026-10-10 | ~/work | 34 | N | Interrupts vs buffer macros; egress wraparound test; L2 test frame EtherType 0x88B5 | 04_ws_avv_sdma.md |  |
| 4a4a7286 | 2026-10-10..2026-10-10 | ~/work | 7 | N | TEST_ASSERT; btc804 UART ttyUSB layout; PC automation plan | 07_ws_infra_automation_runs.md |  |
| b03eab92 | 2026-10-12..2026-10-13 | ~/work | 41 | N | 100M/MII limits; ingress tests; FOUND recv SW_READ_PTR bug; own avv_sdma_recv_frame | 04_ws_avv_sdma.md, 08_findings_rtl_bugs_catalog.md |  |
| c85e9176 | 2026-10-12..2026-10-12 | ~/work | 1 | N | VNC to btc805 failing | 07_ws_infra_automation_runs.md | trivial |
| fb6e9314 | 2026-10-12..2026-10-14 | ~/work | 35 | N | Commit messages; AFT/TPID macros; disabled-queue and correct-descriptor tests; RX ctx | 04_ws_avv_sdma.md, 11_code_inventory_git_tests.md |  |
| 5d6908c6 | 2026-10-13..2026-10-13 | ~/work | 1 | N | 32-bit print format | 04_ws_avv_sdma.md | trivial |
| 206c622d | 2026-10-13..2026-10-13 | ~/Notes | 33 | N | AVV cleanup plan; egress tests reviewed one by one; senior DV test rebuttal (~/Notes) | 04_ws_avv_sdma.md, 12_ai_tooling_and_working_style.md |  |
| 91c5c263 | 2026-10-13..2026-10-13 | ~/work | 1 | N | /resume only |  | trivial |
| f24c6727 | 2026-10-13..2026-10-13 | ~/Notes | 2 | N | Switch clock question (~/Notes) | 01_profile_and_context.md | trivial |
| 9cd804c4 | 2026-10-14..2026-10-15 | ~/work | 71 | N | Ingress tests, print standards, disabled-queue RTL check, addresses old vs new release (71 prompts) | 04_ws_avv_sdma.md, 08_findings_rtl_bugs_catalog.md |  |
| 2a2b6d09 | 2026-10-15..2026-10-15 | ~/work | 11 | N | %02x unsupported -> UnityPrintNumberHex | 04_ws_avv_sdma.md |  |
| a08bc3f3 | 2026-10-16..2026-10-16 | ~/work | 66 | N | Print skill; per-TC ingress; automation scripts; 16 KB queues; first-frame-zeros RCA start | 04_ws_avv_sdma.md, 07_ws_infra_automation_runs.md |  |
| 40a7fd90 | 2026-10-16..2026-10-16 | ~/work | 4 | N | Logic for FDB bank A/B/CAM insert tests | 05_ws_avv_switch_l2.md |  |
| cbf7ccbf | 2026-10-16..2026-10-17 | ~/work | 43 | N | sdma_hal_reset_queue behaviour, HW ptr prediction, recv batching | 04_ws_avv_sdma.md |  |
| 49537e8a | 2026-10-16..2026-10-17 | ~/work | 15 | N | First-frame-zeros RCA (aligner static block alias); SDMA.md issues | 04_ws_avv_sdma.md, 08_findings_rtl_bugs_catalog.md |  |
| ba78192b | 2026-10-17..2026-10-17 | ~/test_plans | 6 | N | SDMA sheet in Excel test plan (IDs AVV_SDMA_000..) | 10_deliverables_docs_presentations.md |  |
| 8083aaaf | 2026-10-18..2026-10-18 | ~/work | 32 | N | FDB insert/capacity/remove tests | 05_ws_avv_switch_l2.md |  |
| 64777f15 | 2026-10-18..2026-11-13 | ~/work | 101 | N | IRQ/recv behaviour; FDB automation; FOUND bank-B lookup bug; learning tests; statistics asserts; tshark trick (101 prompts, 10-18..11-13) | 05_ws_avv_switch_l2.md, 08_findings_rtl_bugs_catalog.md |  |
| 36a1ef5d | 2026-10-19..2026-10-19 | ~/work | 2 | N | Correct IRQ set/clear text | 04_ws_avv_sdma.md |  |
| 7a12723f | 2026-10-19..2026-11-23 | ~/work | 143 | Y ~/claude_adarsh/transcripts/7a12723f-06d4-49dc-afb9-1c24a4fc2511.jsonl (digest 000_2026-10-19_7a12723f.md, 1912 msgs) | Test-plan sheets (AVV Switch), SDMA renames, learning + trap suites, FMR CONFIG_MODE cold-boot fix, trap RTL RCAs, PHY strap question, gateway-echo Jira draft (1912 msgs) | 05_ws_avv_switch_l2.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md |  |
| a984b600 | 2026-10-21..2026-10-22 | ~/work | 38 | N | Trap by VLAN/TPID; FOUND LLC rule 2 never traps; untagged trap tests; FPGA remote-control question | 05_ws_avv_switch_l2.md, 08_findings_rtl_bugs_catalog.md |  |
| 4815de81 | 2026-10-22..2026-10-22 | ~/work | 4 | N | RCA paste vs old_release RTL | 08_findings_rtl_bugs_catalog.md |  |
| 56e2ad90 | 2026-10-23..2026-11-06 | ~/work | 182 | N | BB_AVV_NW sheet; LLC Jira; trap_debugging.md; FDB/VLAN helpers; SDMA_AVV_022; dual-port automation; btc805 runs; mentor task list (182 prompts) | 05_ws_avv_switch_l2.md, 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md |  |
| 5d28df63 | 2026-10-23..2026-10-25 | ~/work | 139 | N | Known-issues doc; trap ctx; avv_vlan.c tests (AFT/PVID/membership/egress tagging); commit amend (139 prompts) | 05_ws_avv_switch_l2.md, 08_findings_rtl_bugs_catalog.md |  |
| f7d43e6e | 2026-10-24..2026-10-24 | ~/work | 17 | N | btc804 vs btc805 scripts (Python 3.6 vs 3.10) | 07_ws_infra_automation_runs.md |  |
| 9266b159 | 2026-10-24..2026-10-24 | ~/work | 1 | N | /resume only |  | trivial |
| d82d6768 | 2026-10-25..2026-10-25 | ~/work | 10 | N | Ethertype-remove Jira; egress VLAN action table | 05_ws_avv_switch_l2.md, 09_communications_jira_confluence.md |  |
| 2ce2457b | 2026-10-26..2026-10-26 | ~/work | 3 | N | Branch strategy feat/avv_sdma vs integrate-rel-874_3_007; release_005 loopback | 11_code_inventory_git_tests.md |  |
| 76c8d6d8 | 2026-10-26..2026-10-26 | ~/work | 45 | N | New 723_0_005 bitfile; Claude given btc804 access; tests_baremetal port; FPGA rules -> skill | 03_ws_early_phy_register_tests.md, 07_ws_infra_automation_runs.md, 12_ai_tooling_and_working_style.md |  |
| 16a63dee | 2026-10-26..2026-10-26 | ~/work | 4 | N | Command failure paste |  | trivial |
| 71d797bf | 2026-10-26..2026-10-26 | ~/work | 2 | N | /model only |  | trivial |
| 3c5f1883 | 2026-10-26..2026-10-27 | ~/work | 43 | N | Macro consolidation; rebase feat/avv_sdma; SDMA AVV PR text; Excel update | 11_code_inventory_git_tests.md |  |
| 038afa82 | 2026-10-27..2026-10-27 | ~/work | 3 | N | /model only |  | trivial |
| 502b845b | 2026-10-27..2026-10-27 | ~/work | 15 | N | Egress tests fail after DMAC change (UART); long-duration RX test | 04_ws_avv_sdma.md |  |
| bf22a2c6 | 2026-10-27..2026-10-28 | ~/work | 42 | N | Register re-audit vs 723_0_005; SDMA_AVV_022 vs DV test doc; avv_ioread32 | 03_ws_early_phy_register_tests.md, 04_ws_avv_sdma.md |  |
| ee4c2560 | 2026-10-27..2026-10-27 | ~/work | 8 | N | Jira on 874_3_007: zeroed ID regs, regmap base mismatch | 09_communications_jira_confluence.md |  |
| 7336d175 | 2026-10-27..2026-10-28 | ~/work | 12 | N | RGMII 100M AVV branch; no frames on Wireshark | 07_ws_infra_automation_runs.md |  |
| 5e13c3ac | 2026-10-27..2026-10-27 | ~/work | 1 | N | Commit message for staged changes | 11_code_inventory_git_tests.md | trivial |
| df5f2fdc | 2026-10-29..2026-11-01 | ~/work | 101 | N | "Code intergation for new rtl": PHY ID, 723 TC->FT preemptable default, RGMII/MII 100M clocking (101 prompts) | 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md |  |
| 283afe56 | 2026-10-30..2026-11-01 | ~/work | 9 | N | FPGA project location; knowledge base ~/claude | 10_deliverables_docs_presentations.md, 12_ai_tooling_and_working_style.md |  |
| af5a6e45 | 2026-10-30..2026-10-30 | ~/claude | 4 | N | fpga_run.md vs FRQ skill (~/claude) | 12_ai_tooling_and_working_style.md |  |
| 37fa0708 | 2026-10-30..2026-11-01 | ~/work | 9 | N | Run scripts in /srv/nfs venv; btc804 script on btc805 | 07_ws_infra_automation_runs.md |  |
| f4cc56d2 | 2026-11-02..2026-11-02 | ~/work | 15 | N | Excel update from FRQ runs 5724/5712; unique IDs | 10_deliverables_docs_presentations.md |  |
| e0b6e0cc | 2026-11-02..2026-11-04 | ~/work | 81 | N | Confluence read/write skill; AVV Findings page 3571122483; bug table; replies to Comcores (Christopher); Teams reply (81 prompts) | 09_communications_jira_confluence.md, 12_ai_tooling_and_working_style.md |  |
| 6a195b71 | 2026-11-02..2026-11-02 | ~/work | 3 | N | Rebase feat-avv/integrate-rel-874_0_007 on feat/avv_switch | 11_code_inventory_git_tests.md |  |
| 47b066f4 | 2026-11-02..2026-11-02 | ~/work | 3 | N | Link at 10 Mbps question | 07_ws_infra_automation_runs.md |  |
| 1ffdbcc7 | 2026-11-02..2026-11-17 | ~/work | 132 | N | Queue-reset corruption repro (SDMA_AVV_997), bug IDs 999..997, Bumblebee/R-SoC bring-up, halt recovery, IRQ test 996 (132 prompts, 11-02..11-17) | 04_ws_avv_sdma.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md |  |
| ea73af22 | 2026-11-02..2026-11-02 | ~/work | 8 | N | Run 3 bug tests without FRQ in 3 min | 07_ws_infra_automation_runs.md |  |
| aec996ef | 2026-11-05..2026-11-11 | ~/work | 16 | N | diag.h include; rebase; IRQ Jira; reply to Christopher; run 712 CPU-port mismatch | 04_ws_avv_sdma.md, 09_communications_jira_confluence.md |  |
| 68e86b87 | 2026-11-11..2026-11-11 | ~/work | 3 | N | Find learning chat |  | trivial |
| 42991a6a | 2026-11-11..2026-11-23 | ~/work | 229 | Y ~/claude_adarsh/transcripts/42991a6a-58a9-40bf-883a-629881f8d60b.jsonl (digest 001_2026-11-11_42991a6a.md, 1856 msgs) | Multiport FDB hash/flood/aging/VLAN/FMR tests, to-CPU override + CAN gateway RCAs, run 1054 92/92, history split, 10 MHz, rx_throughput + benchmark sweep (1856 msgs) | 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 11_code_inventory_git_tests.md |  |
| 80c0fe9c | 2026-11-13..2026-11-13 | ~/work | 5 | N | Force S&F test idea; SDMA instance 0 bugs Jira (~/work/jira.md) | 06_ws_avv_fmr_stats_psfp.md, 09_communications_jira_confluence.md |  |
| fb207a31 | 2026-11-16..2026-11-16 | ~/work | 22 | N | FLOOD_CONTROL and PORT_STATE Jiras filed; ZeBu branch merges; soc API rename | 09_communications_jira_confluence.md, 11_code_inventory_git_tests.md |  |
| 4dbcbd3e | 2026-11-16..2026-11-16 | ~/work | 1 | N | /resume only |  | trivial |
| fd0d9ba4 | 2026-11-16..2026-11-16 | ~/work | 1 | N | Find SDMA_AVV_997 session |  | trivial lookup |
| 8972242a | 2026-11-17..2026-11-17 | ~/work | 7 | Y ~/claude_adarsh/transcripts/8972242a-5df6-4cf6-b99f-3ca2b998467c.jsonl (digest 002_2026-11-17_8972242a.md, 84 msgs) | DP83848 driver check; FMR 102 queue split; coverage README | 03_ws_early_phy_register_tests.md, 06_ws_avv_fmr_stats_psfp.md, 10_deliverables_docs_presentations.md | parallel with 621eb77e |
| 621eb77e | 2026-11-17..2026-11-17 | ~/work | 28 | Y ~/claude_adarsh/transcripts/621eb77e-9c2d-4106-aa31-c9607bef476a.jsonl (digest 003_2026-11-17_621eb77e.md, 284 msgs) | DP83865 register list; RSoC regression YAML; run 1061 sheet update + update-test-plan skill; redundancy review; Jira gap list; CTF Jira draft | 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 12_ai_tooling_and_working_style.md |  |
| 81abe79c | 2026-11-17..2026-11-18 | ~/work | 12 | Y ~/claude_adarsh/transcripts/81abe79c-d7ab-4990-8b87-c31aff104cce.jsonl (digest 004_2026-11-17_81abe79c.md, 109 msgs) | Jira drafts LLC trap on tagged frames + two-SDMA purpose; pdf-read-nodeps skill; mail to Prasad | 09_communications_jira_confluence.md, 12_ai_tooling_and_working_style.md |  |
| 41f19216 | 2026-11-17..2026-11-17 | ~/work | 1 | N | /model only |  | trivial |
| 854803da | 2026-11-17..2026-11-19 | ~/work | 26 | Y ~/claude_adarsh/transcripts/854803da-f724-459c-8d3b-7195f56cbdb1.jsonl (digest 005_2026-11-17_854803da.md, 401 msgs) | SDMA queue-reset deterministic reproducer eg_2; silent board = stale CMake platform; CS-3647 comment + Carlo reply; 723_0_006 fix analysis | 04_ws_avv_sdma.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md | continues 1ffdbcc7 |
| 82684f90 | 2026-11-18..2026-11-20 | ~/work | 22 | Y ~/claude_adarsh/transcripts/82684f90-e654-4c8c-8b95-0142a1dc294d.jsonl (digest 006_2026-11-18_82684f90.md, 179 msgs) | L2 throughput/latency design (pktgen, C++ AF_PACKET, tshark); runs 1304/1306; SDMA queues to DTCM/UTCM; SRAM cacheable hang | 07_ws_infra_automation_runs.md |  |
| b3521e40 | 2026-11-18..2026-11-18 | ~/work | 1 | Y ~/claude_adarsh/transcripts/b3521e40-e446-4405-8d89-265dc3318d24.jsonl (digest 007_2026-11-18_b3521e40.md, 9 msgs) | Find LLC Jira chat + mail to Prasad | 09_communications_jira_confluence.md | duplicate of end of 81abe79c |
| a93c1454 | 2026-11-19..2026-11-19 | ~/work | 9 | Y ~/claude_adarsh/transcripts/a93c1454-c13f-47b4-bd13-936a60a26d62.jsonl (digest 008_2026-11-19_a93c1454.md, 102 msgs) | PC NIC quieting commands; SWITCH_AVV_996 capture fix (inbound BPF filter) | 05_ws_avv_switch_l2.md, 07_ws_infra_automation_runs.md |  |
| 58aa1132 | 2026-11-20..2026-11-23 | ~/work | 7 | Y ~/claude_adarsh/transcripts/58aa1132-f488-485a-b3e7-9169923fc845.jsonl (digest 009_2026-11-20_58aa1132.md, 13 msgs) | PC->switch->PC L2 forwarding throughput with pktgen + tshark | 07_ws_infra_automation_runs.md | continues 82684f90 |
| afaf8f28 | 2026-11-23..2026-11-23 | ~/work | 1 | N | /resume only |  | trivial |
| 39a87e67 | 2026-11-23..2026-11-23 | ~/work | 1 | N | /resume only |  | trivial |
| 32545721 | 2026-11-24..2026-11-25 | ~/work | 81 | Y ~/claude_adarsh/transcripts/32545721-bf2c-4c5c-810b-bc55b308e3ca.jsonl (digest 010_2026-11-24_32545721.md, 647 msgs) | SDMA RX interrupt learning; SDMA_AVV_011 (APLIC LEVEL vs EDGE, RTL pulse); SDMA renumbering; tests 024/025/026; simultaneous-TX halt debug | 04_ws_avv_sdma.md, 08_findings_rtl_bugs_catalog.md |  |
| 0ce774a4 | 2026-11-24..2026-11-25 | ~/work | 17 | Y ~/claude_adarsh/transcripts/0ce774a4-301b-407e-9dc2-1fa0c8446b94.jsonl (digest 011_2026-11-24_0ce774a4.md, 216 msgs) | SDMA_AVV_026 scheduling; run 1468 RCA; ingress handshake; switch_997 1M frames; benchmark plan rows; bench_002 | 04_ws_avv_sdma.md, 07_ws_infra_automation_runs.md, 10_deliverables_docs_presentations.md |  |
| 31342f03 | 2026-11-24..2026-11-29 | ~/work | 61 | Y ~/claude_adarsh/transcripts/31342f03-8e01-4826-8af1-95319467cf4b.jsonl (digest 012_2026-11-24_31342f03.md, 322 msgs) | College mid-term presentation (clg_presentation.pptx, stdlib pptx generator) + resume Experience bullets | 10_deliverables_docs_presentations.md |  |
| 597f4964 | 2026-11-25..2026-11-25 | ~/work | 6 | Y ~/claude_adarsh/transcripts/597f4964-fb8a-46aa-b94e-817d8c062be2.jsonl (digest 013_2026-11-25_597f4964.md, 56 msgs) | PTP/1588 timestamp capability; single-port testability of Confluence bugs | 06_ws_avv_fmr_stats_psfp.md, 08_findings_rtl_bugs_catalog.md |  |
| bb76c97c | 2026-11-25..2026-12-01 | ~/work | 137 | Y ~/.claude/projects/-home-amalviya-work/bb76c97c-5962-4feb-994e-24dcd5312fcf.jsonl (digest 014_2026-11-25_bb76c97c.md, 1166 msgs) | TSN feature roadmap (TSN_AVV_FEATURES.md); statistics RTL study + ~36 tests + plan rows; Jira drafts (1166 msgs) | 06_ws_avv_fmr_stats_psfp.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md |  |
| 5c21a78a | 2026-11-25..2026-11-25 | ~/work | 2 | Y ~/claude_adarsh/transcripts/5c21a78a-b7af-4f41-babe-90b992d57b9b.jsonl (digest 015_2026-11-25_5c21a78a.md, 53 msgs) | d74_queue_statistics explained (RTL) | 06_ws_avv_fmr_stats_psfp.md |  |
| 0b20415d | 2026-11-26..2026-11-26 | ~/work | 4 | Y ~/claude_adarsh/transcripts/0b20415d-3348-47d8-a231-3c2ef1a30df9.jsonl (digest 016_2026-11-26_0b20415d.md, 78 msgs) | Jira on drop counters (short-style rule born); manual RSoC run steps on btc804 | 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md |  |
| 3e39c827 | 2026-11-27..2026-11-28 | ~/work | 3 | Y ~/claude_adarsh/transcripts/3e39c827-adf2-474c-a2f0-07abc950be6e.jsonl (digest 017_2026-11-27_3e39c827.md, 9 msgs) | Anthropic API key / Claude Code login setup | 12_ai_tooling_and_working_style.md |  |
| 35810add | 2026-11-30..2026-12-01 | ~/work | 35 | Y ~/.claude/projects/-home-amalviya-work/35810add-185e-4ebf-8a3c-619cb58f7708.jsonl (digest 018_2026-11-30_35810add.md, 413 msgs) | TSS/ToD then full PSFP (Qci) register study | 06_ws_avv_fmr_stats_psfp.md |  |
| 8359bddf | 2026-11-30..2026-12-01 | ~/work | 15 | Y ~/.claude/projects/-home-amalviya-work/8359bddf-71ce-4d0a-97f2-529a3d9e30fa.jsonl (digest 019_2026-11-30_8359bddf.md, 305 msgs) | FRQ runs 1709/1713: btc805 ingress dead at 10 Mb/s; debug print helper | 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md |  |
| 0b68ee4a | 2026-12-01..2026-12-01 | ~/work | 4 | Y ~/.claude/projects/-home-amalviya-work/0b68ee4a-8342-4d97-9f8f-86be4211bed0.jsonl (digest 020_2026-12-01_0b68ee4a.md, 43 msgs) | Switch SDK to 10 MHz RSoC clock; runs 1762/1763 hang (UART listener) | 07_ws_infra_automation_runs.md |  |
| 887190fd | 2026-12-01..2026-12-01 | ~/work | 3 | Y ~/.claude/projects/-home-amalviya-work/887190fd-41eb-44eb-aac1-3f4a0e83df4f.jsonl (digest 021_2026-12-01_887190fd.md, 57 msgs) | Renumber statistics test IDs to match plan | 06_ws_avv_fmr_stats_psfp.md, 11_code_inventory_git_tests.md |  |
| 08eb877a | 2026-12-02..2026-12-03 | ~/work | 0 | Y ~/.claude/projects/-home-amalviya-work/08eb877a-51e7-4497-a359-55edd8aa1015.jsonl (digest 023_2026-12-02_08eb877a.md, 3 msgs, 637 dup) | Debug build command (fork/continuation of 2c0792e6; 637 dup msgs) | 07_ws_infra_automation_runs.md | fork of 2c0792e6; not in history.jsonl |
| 2c0792e6 | 2026-12-02..2026-12-03 | ~/work | 43 | Y ~/.claude/projects/-home-amalviya-work/2c0792e6-7b77-4e3c-9e54-864641bf0711.jsonl (digest 022_2026-12-02_2c0792e6.md, 640 msgs) | AVV cleanup (7 subagents), PHY speed -> GBL/FMR, rebase onto dev, TEST_LOG levels, stats fixes | 06_ws_avv_fmr_stats_psfp.md, 11_code_inventory_git_tests.md, 12_ai_tooling_and_working_style.md |  |
| 846d40ca | 2026-12-02..2026-12-03 | ~/work | 13 | Y ~/.claude/projects/-home-amalviya-work/846d40ca-8124-4bed-9d88-51e72938414b.jsonl (digest 024_2026-12-02_846d40ca.md, 151 msgs) | Running AVV automation on ZeBu EP1 (FRQ 803 vs manual kit) | 07_ws_infra_automation_runs.md |  |
| 597de286 | 2026-12-03..2026-12-05 | ~/work | 96 | Y ~/.claude/projects/-home-amalviya-work/597de286-41d9-4b21-822e-12e9fb4f6d61.jsonl (digest 025_2026-12-03_597de286.md, 1166 msgs) | SDMA_AVV_026 multi-queue halt hunt; benchmark portability; build presets/log levels; FMR 096-101/995; CTF 100M finding; PR + Jira text; Statistics + test-log Confluence (1166 msgs) | 04_ws_avv_sdma.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md, 11_code_inventory_git_tests.md |  |
| be0a8bd0 | 2026-12-03..2026-12-05 | ~/work | 13 | Y ~/.claude/projects/-home-amalviya-work/be0a8bd0-1a89-422a-b6ef-6b007c1af24b.jsonl (digest 026_2026-12-03_be0a8bd0.md, 218 msgs) | Statistics clear-all fixes; test plan from runs 2101/2102; full ID renumbering; 080 made to fail | 06_ws_avv_fmr_stats_psfp.md, 10_deliverables_docs_presentations.md, 11_code_inventory_git_tests.md |  |
| 537797c9 | 2026-12-04..2026-12-04 | ~/work | 1 | Y ~/.claude/projects/-home-amalviya-work/537797c9-e7af-4c21-a9cf-57167db1ef72.jsonl (digest 027_2026-12-04_537797c9.md, 6 msgs) | Confluence table request without credentials | 09_communications_jira_confluence.md | abandoned; done in 597de286 |
| ad0f5015 | 2026-12-05..2026-12-05 | ~/work | 26 | Y ~/.claude/projects/-home-amalviya-work/ad0f5015-66f6-4f4d-8038-eb4e01944b70.jsonl (digest 028_2026-12-05_ad0f5015.md, 371 msgs) | College mid-term internship report (docx) | 10_deliverables_docs_presentations.md |  |
| df14060a | 2026-12-05..2026-12-05 | ~/work | 1 | N | /resume only |  | trivial |
| 0596d391 | 2026-12-08..2026-12-08 | ~/work | 18 | Y ~/.claude/projects/-home-amalviya-work/0596d391-873b-4581-b875-c4a9447c861d.jsonl (digest 029_2026-12-08_0596d391.md, 327 msgs) | College SE-project RideFlow deck + 3 templates | 10_deliverables_docs_presentations.md | non-internship side task |
| 4f1f4408 | 2026-12-08..2026-12-08 | ~/work | 1 | Y ~/.claude/projects/-home-amalviya-work/4f1f4408-a6b1-428d-8d6f-51d5f69cf9ae.jsonl (digest 030_2026-12-08_4f1f4408.md, 2 msgs) | "hi" |  | trivial |
| 8fbde882 | 2026-12-09..2026-12-09 | ~/work | 5 | Y ~/.claude/projects/-home-amalviya-work/8fbde882-0511-43f6-bd98-d649b36d6e3e.jsonl (digest 031_2026-12-09_8fbde882.md, 109 msgs) | Comcores drop_count reply -> Statistics Confluence section; queue-full drop test idea | 06_ws_avv_fmr_stats_psfp.md, 09_communications_jira_confluence.md |  |
| 95dc7d36 | 2026-12-09..2026-12-14 | ~/work | 125 | Y ~/.claude/projects/-home-amalviya-work/95dc7d36-9069-4b48-8ec3-00b1a9a89efe.jsonl (digest 032_2026-12-09_95dc7d36.md, 948 msgs) | PR #66 review fixes; benchmark cleanup; ZeBu bring-up of tests_avv; basic-test lists; campaign plan ("Zebu_run_commands") | 07_ws_infra_automation_runs.md, 11_code_inventory_git_tests.md |  |
| 242d1ae1 | 2026-12-10..2026-12-10 | ~/work | 5 | Y ~/.claude/projects/-home-amalviya-work/242d1ae1-145a-475e-8437-8be128fd879a.jsonl (digest 034_2026-12-10_242d1ae1.md, 147 msgs) | Test plan coverage tables + Setup/Flow/Validation text (TSN Switch + SDMA) | 10_deliverables_docs_presentations.md |  |
| 5c9c9412 | 2026-12-11..2026-12-11 | ~/work | 7 | Y ~/.claude/projects/-home-amalviya-work/5c9c9412-af30-4b13-85c7-ee13caaa311e.jsonl (digest 035_2026-12-11_5c9c9412.md, 55 msgs) | Jira tasks (P-SoC 006 retest, ZeBu selective AVV) + ZeBu column E | 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md |  |
| 87ad9c29 | 2026-12-11..2026-12-11 | ~/work | 1 | N | /resume only |  | trivial |
| 8c0da149 | 2026-12-14..2026-12-14 | ~/work | 8 | Y ~/.claude/projects/-home-amalviya-work/8c0da149-3805-4658-aac4-b2569bb96aef.jsonl (digest 036_2026-12-14_8c0da149.md, 67 msgs) | PR review (%u, TEST_LOG_*); ZeBu basic test list | 07_ws_infra_automation_runs.md, 11_code_inventory_git_tests.md |  |
| 404818df | 2026-12-14..2026-12-17 | ~/work | 61 | Y ~/.claude/projects/-home-amalviya-work/404818df-26d2-4f8d-b579-8a68ccfd9917.jsonl (digest 033_2026-12-09_404818df.md, 985 msgs, 933 dup) | ZeBu agent campaign (82/94), 8 KB drop-threshold RCA, follow-ups, Confluence draft ("zebu-run-agent") | 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 12_ai_tooling_and_working_style.md | fork of 95dc7d36 (933 dup msgs) |
| 845d97e4 | 2026-12-14..2026-12-17 | ~/work | 53 | Y ~/.claude/projects/-home-amalviya-work/845d97e4-787c-42b9-8bfc-8a2330d6c163.jsonl (digest 037_2026-12-14_845d97e4.md, 511 msgs) | ZeBu Confluence page 3660121252, SRAM_1 options, ZeBu commit, MCUSDK-511 comment ("zebu-confluence-page") | 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md |  |
| 5c9a32dd | 2026-12-14..2026-12-14 | ~/work | 1 | N | /resume only |  | trivial |
| 13205f4a | 2026-12-15..2026-12-18 | ~/work | 29 | Y ~/.claude/projects/-home-amalviya-work/13205f4a-5a26-4c3f-80fa-8a0c753c0a3e.jsonl (digest 038_2026-12-15_13205f4a.md, 317 msgs) | KT plan, open-issue mining (63), branch audit, Confluence edits, ~/claude_adarsh bundle ("KT plan") | 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 14_open_items_handover.md |  |
| 5141513f | 2026-12-15..2026-12-15 | ~/work | 8 | Y ~/.claude/projects/-home-amalviya-work/5141513f-e0cf-40ca-9474-6e3240b5ecff.jsonl (digest 039_2026-12-15_5141513f.md, 77 msgs) | Rebase feat/avv_switch onto dev with 8->10 MHz; PHY reorder commit | 11_code_inventory_git_tests.md |  |
| 87ea9e92 | 2026-12-16..2026-12-16 | ~/work | 8 | Y ~/.claude/projects/-home-amalviya-work/87ea9e92-bbfb-419b-a0d6-a05e834ecb61.jsonl (digest 040_2026-12-16_87ea9e92.md, 60 msgs) | Cherry-pick ZeBu commits; Jira drafts FLOOD_CONTROL and priority-tag VID 0 | 09_communications_jira_confluence.md, 11_code_inventory_git_tests.md |  |
| 3e095106 | 2026-12-17..2026-12-17 | ~/work | 3 | Y ~/.claude/projects/-home-amalviya-work/3e095106-1695-4b62-bc55-486e47d671f0.jsonl (digest 042_2026-12-17_3e095106.md, 26 msgs) | Comcores confirms CS-3705; row 12 on AVV Findings page | 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md |  |
| 79a470a6 | 2026-12-17..2026-12-17 | ~/work | 3 | Y ~/.claude/projects/-home-amalviya-work/79a470a6-3779-400a-bc2a-d97c42178e28.jsonl (digest 041_2026-12-16_79a470a6.md, 36 msgs, 15 dup) | Bitfile releases Confluence row 15 (ZeBu); SO_RCVBUF question | 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md | fork of 404818df (15 dup msgs) |
| 30dc436d | 2026-12-17..2026-12-17 | ~/work | 1 | N | /resume only |  | trivial |
| b7143a78 | 2026-12-17..2026-12-17 | ~/work | 7 | Y ~/.claude/projects/-home-amalviya-work/b7143a78-066d-4d4a-ae21-8b614849ab5e.jsonl (digest 043_2026-12-17_b7143a78.md, 71 msgs) | ZeBu PR draft (zebu_pr.md) + prestart.S SRAM_1 draft | 07_ws_infra_automation_runs.md, 11_code_inventory_git_tests.md |  |
| 3037f299 | 2026-12-18..2026-12-19 | ~/work | 40 | Y ~/.claude/projects/-home-amalviya-work/3037f299-1310-465a-823d-2d93a61bc6cc.jsonl (digest 044_2026-12-18_3037f299.md, 363 msgs) | PSFP/Qci deep dive from 723_0_005 RTL (CB, STI, null stream, TPU, SFI, SGI, FMI, filter stats, GCL) | 06_ws_avv_fmr_stats_psfp.md, 08_findings_rtl_bugs_catalog.md |  |
| 4767d2fe | 2026-12-20..2026-12-20 | ~/work | 1 | N | /resume only |  | trivial |
| e527cb8e | 2026-12-20..2026-12-20 | ~/work | 0 | Y ~/.claude/projects/-home-amalviya-work/e527cb8e-912c-47fb-ad61-c7172128110e.jsonl (digest 045_2026-12-20_e527cb8e.md, 25 msgs) | Delete chat c7775fee (final presentation question) and its traces | 12_ai_tooling_and_working_style.md | not in history.jsonl (its own prompts removed) |
| 47a8fb3b | 2026-12-20..2026-12-23 | ~/work | 51 | Y ~/.claude/projects/-home-amalviya-work/47a8fb3b-7f8f-4549-b9b7-eeb9e17e61a5.jsonl (digest 046_2026-12-20_47a8fb3b.md, 675 msgs) | Final company presentation deck (GF template), patches, speaker notes ("final_presentation") | 10_deliverables_docs_presentations.md |  |
| 7a8536a7 | 2026-12-21..2026-12-23 | ~/work | 43 | Y ~/.claude/projects/-home-amalviya-work/7a8536a7-7538-48e2-89ec-ca554a83ab67.jsonl (digest 047_2026-12-21_7a8536a7.md, 339 msgs) | PSFP/Qci test plan authoring (psfp_test_case.md -> workbook, 55 tests) | 06_ws_avv_fmr_stats_psfp.md, 10_deliverables_docs_presentations.md |  |
| a7927af6 | 2026-12-21..2026-12-24 | ~/work | 51 | Y ~/.claude/projects/-home-amalviya-work/a7927af6-b45f-47f7-9e46-8b2656a782ae.jsonl (digest 048_2026-12-21_a7927af6.md, 437 msgs) | PSFP RTL Q&A, Comcores TODOs, 4 Jiras filed 12-22 ("to-do's"/"psfp_documentation") | 06_ws_avv_fmr_stats_psfp.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md |  |
| 9d7f55db | 2026-12-21..2026-12-21 | ~/work | 10 | Y ~/.claude/projects/-home-amalviya-work/9d7f55db-4091-46b8-baa4-1166697a7bac.jsonl (digest 049_2026-12-21_9d7f55db.md, 111 msgs) | MCUSDK-511 update text; MCUSDK-542 PSFP sub-task updated | 09_communications_jira_confluence.md |  |
| a1055e42 | 2026-12-22..2026-12-22 | ~/work | 1 | Y ~/.claude/projects/-home-amalviya-work/a1055e42-f067-4183-99ac-eaacb86f6f2b.jsonl (digest 050_2026-12-22_a1055e42.md, 10 msgs) | Find the presentation chat |  | trivial lookup |
| 207ad18d | 2026-12-23..2026-12-23 | ~/work | 5 | Y ~/.claude/projects/-home-amalviya-work/207ad18d-cc87-4efb-bb9d-f1bad923203d.jsonl (digest 051_2026-12-23_207ad18d.md, 137 msgs) | PSFP/Qci Confluence design document draft (psfp_design.md) | 06_ws_avv_fmr_stats_psfp.md, 10_deliverables_docs_presentations.md |  |
| 5f53c067 | 2026-12-23..2026-12-28 | ~/work | 31 | Y ~/.claude/projects/-home-amalviya-work/5f53c067-ae3c-4d7a-a4d1-fce9887b511a.jsonl (digest 052_2026-12-23_5f53c067.md, 351 msgs) | PSFP test code SWITCH_AVV_138..151 + helpers ("psfp-test-codes") | 06_ws_avv_fmr_stats_psfp.md, 11_code_inventory_git_tests.md |  |
| e85fc081 | 2026-12-24..2026-12-25 | ~/presentations/aditi_presentation | 23 | Y ~/.claude/projects/-home-amalviya-presentations-aditi-presentation/e85fc081-7496-4840-b8ad-ebc836c6df04.jsonl (digest 053_2026-12-24_e85fc081.md, 468 msgs) | Redesign friend Aditi Suman JPMorgan internship deck | 10_deliverables_docs_presentations.md | non-internship side task |
| 0054ba76 | 2026-12-28..2026-12-29 | ~/work | 51 | Y ~/.claude/projects/-home-amalviya-work/0054ba76-a1bf-4490-b0aa-c3b4384b6a0d.jsonl (digest 054_2026-12-28_0054ba76.md, 734 msgs) | PSFP build fix; bench_001/002 throughput regression on btc805; Confluence benchmark page ("debug-board-rx-throughput-regression") | 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md |  |
| f0b6eb97 | 2026-12-28..2026-12-28 | ~/work | 2 | Y ~/.claude/projects/-home-amalviya-work/f0b6eb97-cb44-45c2-a5a1-e822876eaac6.jsonl (digest 055_2026-12-28_f0b6eb97.md, 2 msgs) | Aborted prompt (rx max 60) |  | abandoned; continued in 0054ba76 |
| fedcb659 | 2026-12-28..2026-12-28 | ~/work | 2 | Y ~/.claude/projects/-home-amalviya-work/fedcb659-7721-43dd-9a19-b65858311a29.jsonl (digest 056_2026-12-28_fedcb659.md, 1 msgs) | "hi" |  | trivial |
| 0af7d8a6 | 2026-12-28..2026-12-28 | ~/work | 3 | Y ~/.claude/projects/-home-amalviya-work/0af7d8a6-46e8-4206-9c4b-159c5949c485.jsonl (digest 057_2026-12-28_0af7d8a6.md, 9 msgs) | /model, hi, /doctor |  | trivial |
| c99540b7 | 2026-12-28..2026-12-28 | ~/work | 1 | Y ~/.claude/projects/-home-amalviya-work/c99540b7-07f2-4b1b-8942-62977a4e6713.jsonl (digest 058_2026-12-28_c99540b7.md, 1 msgs) | "hi" |  | trivial |
| 9fdbe39d | 2026-12-28..2026-12-28 | ~/work | 1 | Y ~/.claude/projects/-home-amalviya-work/9fdbe39d-5b2b-4e1c-b5bf-76d8a22c2557.jsonl (digest 059_2026-12-28_9fdbe39d.md, 1 msgs) | "hi" |  | trivial |
| a393efbf | 2026-12-28..2026-12-29 | ~/work | 71 | Y ~/.claude/projects/-home-amalviya-work/a393efbf-418d-4a49-88de-2130d0704056.jsonl (digest 060_2026-12-28_a393efbf.md, 868 msgs) | SDMA queues in TCM, benchmark commit, steps.md/automation.md, Confluence v5, Jira drafts ("work-25") | 07_ws_infra_automation_runs.md, 09_communications_jira_confluence.md |  |
| 5e6a71a7 | 2026-12-29..2026-12-29 | ~/work | 39 | Y ~/.claude/projects/-home-amalviya-work/5e6a71a7-e143-41c3-8b54-23997d051d2d.jsonl (digest 061_2026-12-29_5e6a71a7.md, 418 msgs) | Untracked-file cleanup, diag_test bringup recv (MCUSDK-383), usage printer, 3-ELF CMake ("bringup-recv") | 07_ws_infra_automation_runs.md, 11_code_inventory_git_tests.md |  |
| 4aef02f1 | 2026-12-29..2026-12-29 | ~/work | 3 | Y ~/.claude/projects/-home-amalviya-work/4aef02f1-1a6c-4b68-8e32-627ea10ef073.jsonl (digest 062_2026-12-29_4aef02f1.md, 39 msgs) | Find KT chat; rewrite kt.md section 5 | 10_deliverables_docs_presentations.md, 14_open_items_handover.md |  |
| 030e2d32 | 2026-12-29..2026-12-29 | ~/work | 2 | Y ~/.claude/projects/-home-amalviya-work/030e2d32-66f9-461a-892d-b379af9e142f.jsonl (digest 063_2026-12-29_030e2d32.md, 4 msgs) | GitHub SSH key question |  | trivial |
| 315c4246 | 2026-12-29..2026-12-29 | ~/work | 6 | Y ~/.claude/projects/-home-amalviya-work/315c4246-9971-462c-b22d-045253350a8e.jsonl (digest 064_2026-12-29_315c4246.md, 158 msgs) | Export chats/skills/tools to ~/claude_adarsh | 12_ai_tooling_and_working_style.md, 14_open_items_handover.md |  |
| b0911252 | 2026-12-29..2026-12-29 | ~/Adarsh_Shared | 2 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/b0911252-b4e7-41dd-8c48-bbd14519fa8c.jsonl (digest 065_2026-12-29_b0911252.md, 4 msgs) | Install asd-ste100 skill | 12_ai_tooling_and_working_style.md | trivial |
| 66b51e63 | 2026-12-29..2026-12-29 | ~/Adarsh_Shared | 2 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/66b51e63-38b3-452e-9453-07bdac98ae70.jsonl (digest 066_2026-12-29_66b51e63.md, 6 msgs) | asd-ste100 skill check | 12_ai_tooling_and_working_style.md | trivial |
| 153f30e8 | 2026-12-29..2026-12-29 | ~/Adarsh_Shared | 2 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/153f30e8-475a-40f3-b08e-9a9cd6cbc22c.jsonl (digest 067_2026-12-29_153f30e8.md, 21 msgs) | Presentation prep (failed, API 400) | 10_deliverables_docs_presentations.md | abandoned; side task |
| 5b60b7a2 | 2026-12-29..2026-12-29 | ~/Adarsh_Shared | 2 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/5b60b7a2-0472-42f9-84ab-7518905e5513.jsonl (digest 068_2026-12-29_5b60b7a2.md, 17 msgs) | Same request, failed | 10_deliverables_docs_presentations.md | abandoned; side task |
| 68fc5c3b | 2026-12-29..2026-12-29 | ~/Adarsh_Shared | 0 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/68fc5c3b-8505-45d7-80c4-af1ffcf68894.jsonl (digest 069_2026-12-29_68fc5c3b.md, 2 msgs) | Empty session |  | trivial; not in history.jsonl |
| d75ee96f | 2026-12-29..2026-12-30 | ~/Adarsh_Shared | 17 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/d75ee96f-a6a2-46d7-89d3-631c3dd4ade6.jsonl (digest 070_2026-12-29_d75ee96f.md, 474 msgs) | "presentation maker": friend Aditi Sloop deck | 10_deliverables_docs_presentations.md | non-internship side task |
| 82b94e63 | 2026-12-29..2026-12-30 | ~/Adarsh_Shared | 22 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/82b94e63-62a6-4277-b835-2f8b8eb9701f.jsonl (digest 071_2026-12-29_82b94e63.md, 362 msgs) | Aditi presentation outline + 40-page report | 10_deliverables_docs_presentations.md | non-internship side task |
| ed329670 | 2026-12-30..2026-12-30 | ~/work | 23 | Y ~/.claude/projects/-home-amalviya-work/ed329670-8e10-475f-9e4e-f5769feb1dff.jsonl (digest 072_2026-12-30_ed329670.md, 582 msgs) | MRAM linker RCA, SRAM budget, PSFP build/debug on btc805, CB sub-hash fix, PSFP polices trapped/CPU frames | 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 11_code_inventory_git_tests.md |  |
| 5ac967d6 | 2026-12-30..2026-12-30 | ~/work | 4 | Y ~/.claude/projects/-home-amalviya-work/5ac967d6-f654-446e-b638-a5df0886d70f.jsonl (digest 073_2026-12-30_5ac967d6.md, 81 msgs) | Predict full AVV FRQ results vs plan; run 2659 157/17 | 07_ws_infra_automation_runs.md, 10_deliverables_docs_presentations.md |  |
| affdc2e6 | 2026-12-30..2026-12-30 | ~/Adarsh_Shared | 9 | Y ~/.claude/projects/-home-amalviya-Adarsh-Shared/affdc2e6-20ca-4a0c-bb89-5763fdf351d0.jsonl (digest 074_2026-12-30_affdc2e6.md, 382 msgs) | Own end-term college deck (21 slides) + report (51 pages) | 10_deliverables_docs_presentations.md |  |
| f476f156 | 2026-12-30..2026-12-30 | ~/work | 3 | Y ~/.claude/projects/-home-amalviya-work/f476f156-8dd1-483d-959a-e82d776992ec.jsonl (digest 075_2026-12-30_f476f156.md, 22 msgs) | Request to build this internship record | 14_open_items_handover.md |  |

## 4. Duplicates, forks, continuations and topic chains

### 4.1 Forks and continuations (explicit)
| Session | Relation | Evidence |
|---|---|---|
| 08eb877a | fork of 2c0792e6 (637 duplicate msgs; only the Debug-build answer is new); not in history.jsonl | manifest |
| 404818df | fork/continuation of 95dc7d36 (933 duplicate msgs); new content 2026-12-14 11:45..12-17 | manifest |
| 79a470a6 | fork of 404818df (15 duplicate msgs) | manifest |
| 854803da | continues 1ffdbcc7 (SDMA_AVV_997 reset corruption) after re-reading its transcript | [s:854803da] |
| 58aa1132 | continues 82684f90 (throughput measurement) | [s:58aa1132] |
| 6a5de865 | restart of f000330c (diag_handle_bringup) | [hist:2026-10-03] |
| 537797c9 | abandoned attempt; completed in 597de286 (Confluence "Networking test logs" table) | [s:537797c9] |
| f0b6eb97 | aborted; same question answered in 0054ba76 | [s:f0b6eb97] |
| b3521e40 | duplicate of the mail-to-Prasad request at the end of 81abe79c (same minute) | [s:b3521e40] |
| 8972242a / 621eb77e | parallel sessions on 2026-11-17 with the same FMR-102 and coverage requests | [s:8972242a] |
| 29e912b0 / e0744e83 / 5f8f8f83 | three identical settings.json fix prompts | [hist:2026-09-16] |
| 153f30e8 / 5b60b7a2 -> d75ee96f | two failed starts (API 400 duplicate document names) of the side-task deck | [s:d75ee96f] |
| 0054ba76 <-> a393efbf, d75ee96f <-> 82b94e63 | concurrent sessions that exchanged messages via SendMessage | [s:a393efbf] [s:82b94e63] |

### 4.2 Lookup sessions (find an older chat)
fd0d9ba4 (find SDMA_AVV_997 chat -> 1ffdbcc7), 68e86b87 (learning chat), a93c1454 (NIC-quieting commands -> 7a12723f; eg_2 chat -> 854803da), b3521e40 (LLC Jira -> 81abe79c), a1055e42 (final deck -> 47a8fb3b), 4aef02f1 (KT chat -> 13205f4a, 47a8fb3b), 0b20415d (statistics chat -> bb76c97c), 621eb77e (997 "32 rounds" -> 1ffdbcc7). Many later sessions also located 42991a6a, aec996ef, fb207a31, 80c0fe9c, 6a195b71, df5f2fdc, 283afe56, bf22a2c6 as sources of the 2026-11-12 "temp commit" [s:854803da] [s:42991a6a].

### 4.3 Session names set by the user or Claude (customTitle / aiTitle)
95dc7d36 "Zebu_run_commands"; 404818df "zebu-run-agent"; 845d97e4 "zebu-confluence-page"; 13205f4a "KT plan"; 47a8fb3b "final_presentation"; a7927af6 "to-do's" then "psfp_documentation"; 207ad18d "psfp_test_cases"; 5f53c067 "psfp-test-codes"; 0054ba76 "debug-board-rx-throughput-regression"; 5e6a71a7 "bringup-recv"; a393efbf "work-25" (Claude self-name); d75ee96f "presentation maker"; df5f2fdc "Code intergation for new rtl"; 64777f15 "wireshark trick for T-shark"; bb76c97c aiTitle "TSN features overview", user name "Statistics counters" [hist] [s:0b20415d].

### 4.4 Topic chains (sessions that build on each other)
| Topic | Session chain (chronological) | Record file |
|---|---|---|
| PHY / bare-metal MDIO / register suites | 306ebcf0, 4ca95220, 2e1fa2b4, 5eb33d99, 71fdd29f, 619dd6ab, 5eff0fc0, c40fb15f, d2ab097a, b50cb2e7, 962ea58d, ff3000db, 69f4a74d, 76608eea, 3a448cf6, d3ca27cd, 8d731e9a, 76c8d6d8, bf22a2c6, 621eb77e | 03 |
| SDMA understanding -> SDMA AVV | 6901bec8, 5c973401, 90cc4254, 898b58f4, b1d843f1, 4834ff86, b69368e0, 810c606c, 7961ccf5, 648812c1, a5c5391c, f50a0d62, df2e962d, b03eab92, fb6e9314, 206c622d, 9cd804c4, a08bc3f3, cbf7ccbf, 49537e8a, 64777f15, 1ffdbcc7, 854803da, 32545721, 0ce774a4, 597de286 | 04 |
| FDB / learning / trap / VLAN / flooding | 94931042, d7409a3d, cc98a898, 8083aaaf, 64777f15, 7a12723f, a984b600, 56e2ad90, 5d28df63, d82d6768, 42991a6a, a93c1454, 87ea9e92, 3e095106 | 05 |
| FMR / CTF / mirroring | d7409a3d, 42991a6a, 80c0fe9c, 597de286 | 06 |
| Statistics | bb76c97c, 5c21a78a, 0b20415d, 8359bddf, 887190fd, 2c0792e6, be0a8bd0, 8fbde882 | 06 |
| PSFP / TSS | 597f4964, 35810add, 3037f299, 7a8536a7, a7927af6, 9d7f55db, 207ad18d, 5f53c067, 0054ba76, ed329670, 5ac967d6 | 06 |
| Throughput / benchmarks / TCM | 82684f90, 58aa1132, 42991a6a, 0ce774a4, 32545721, 597de286, 95dc7d36, 0054ba76, a393efbf, 5e6a71a7 | 07 |
| Board / FRQ / platform ports | 4a4a7286, 76c8d6d8, df5f2fdc, 283afe56, af5a6e45, 37fa0708, ea73af22, 1ffdbcc7, 854803da, 0b20415d, 8359bddf, 0b68ee4a, ed329670 | 07 |
| ZeBu | 846d40ca, 95dc7d36, 404818df, 845d97e4, 8c0da149, 5c9c9412, 79a470a6, b7143a78, 9d7f55db, 315c4246 | 07 |
| Jira / Confluence | 810c606c, 94931042, e0b6e0cc, fb207a31, 621eb77e, 81abe79c, 854803da, 0b20415d, bb76c97c, 597de286, 8fbde882, 845d97e4, 13205f4a, 87ea9e92, 3e095106, 79a470a6, a7927af6, 9d7f55db, a393efbf | 09 |
| Test plan workbook | ba78192b, 7a12723f, f4cc56d2, 42991a6a, 621eb77e, 8972242a, bb76c97c, 0ce774a4, 887190fd, be0a8bd0, 242d1ae1, 5c9c9412, 404818df, 7a8536a7, 5ac967d6 | 10 |
| Git history / PR / rebases | 6e95f29d, a68c6b26, 3c5f1883, 2ce2457b, 6a195b71, 42991a6a, 621eb77e, 2c0792e6, 597de286, 95dc7d36, 5141513f, 87ea9e92, b7143a78 | 11 |
| Deliverables (decks/reports) | dd88e6b3, bafc58f5, 31342f03, ad0f5015, 47a8fb3b, affdc2e6 | 10 |
| KT / handover | 13205f4a, 4aef02f1, 315c4246, f476f156 | 14 |
| Claude tooling (skills, settings, memory) | 29e912b0, af5a6e45, e0b6e0cc, 621eb77e, 81abe79c, 3e39c827, e527cb8e, b0911252, 66b51e63, 315c4246 | 12 |

## 5. Gaps
- No session content exists for 2026-06-08..2026-07-16 (pre-Claude; Copilot era) and for weeks with zero history entries (e.g. 2026-08-05..08-17 had few prompts; work continued per git).
- History-only sessions (148) have typed prompts only; their outcomes are inferred from later prompts, git commits and memory files (lower confidence).
- Session c7775fee deleted (see §2); session 47a8fb3b was excluded from the ~/claude_adarsh export (size) but survives in ~/.claude/projects [s:315c4246].
