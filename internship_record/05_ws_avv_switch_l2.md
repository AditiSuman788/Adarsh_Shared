# Workstream: AVV switch L2 tests (FDB, hash, flooding, CPU override, aging, learning, trap, VLAN)
scope: The Layer-2 part of the AVV (architecture validation and verification) suite for the Comcores 1G TSN switch (d74) on BumbleBee platforms, Oct..Dec 2026: framework (avv_init, avv_eth_common helpers, PC wire IDs), every L2 test (final ID, older IDs, method, results per platform), test-ID renumbering history, RTL/HW findings, related runs and open items. FMR, statistics and PSFP are in 06; SDMA tests in 04.
see_also: 00_INDEX.md, 01_profile_and_context.md, 02_timeline.md, 04_ws_avv_sdma.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 11_code_inventory_git_tests.md, 14_open_items_handover.md, 15_glossary.md

## 0. Reading notes
- Evidence tags: [s:xxxxxxxx] chat session, [c:hash] commit, [run:btc805/N] FRQ run on mipsbtc805 (unless another host is named), [m:name] Claude memory file, [hist:date] typed-prompt history (only source before 2026-10-19 for this area).
- Test IDs drifted several times. This file uses the FINAL IDs in `feat/avv_switch` HEAD `7275199e` (2026-12-30) [c:7275199e]; older IDs are given per test and in section 3. Statements quoted from a dated session use the IDs of that date and are marked "(ID at that time)".
- RTL releases: 722_0_003 = old board bitfile until ~2026-10-26; 723_0_005 = board RTL from 2026-10-26 on (bitfile `rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release` on btc804, then R-SoC `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx` on btc805) [m:fpga-run-flow] [s:597de286]; 723_0_006 read for fixes; 723_0_007 named by Comcores as fix release.
- Platform columns in results: P-SoC = Pseudo-SoC FPGA (column C), R-SoC = R-SoC FPGA btc805 (column D), ZeBu = ZeBu EP1 emulator (column E) of `~/test_plans/BB_SDK_AVV.xlsx` sheet "AVV TSN Switch" (snapshot 2026-12-28, static_sources Appendix A).

## 1. Timeline of this workstream
| Date | Event | Evidence |
|---|---|---|
| 2026-09-17..09-29 | Learning phase: FDB hardware table model (2 banks x 2 tables + CAM, cuckoo, hash type 4 bits), learning FIFO, aging banks, flood port mask, VLAN AFT/membership, full RTL frame flow; queues interleaved port then TC | [hist:2026-09-20 810c606c] [hist:2026-09-22 d7409a3d] |
| 2026-09-26..10-05 | Docs `~/Notes/FDB.md` (36 KB), `FrameParser.md`, `document2.md` (VLAN), `L2 Switch Fundamentals.md`; later Confluence pages 3515221421 L2 Switch Fundamentals, 3515221445 FDB Design, 3515646312 VLAN Handling | [hist:2026-09-27 4097f3c8] [s:13205f4a] |
| 2026-10-06 | AVV design decision: bare-metal + cco-api, Unity, one ELF, folder `tests/avv_tests` (renamed `tests/tests_avv` 2026-10-19) | [hist:2026-10-06 648812c1] [c:9fc3a95d] |
| 2026-10-14..10-18 | First FDB tests (bank A, bank B, CAM, capacity 516, remove table/CAM) in `avv_fdb.c` | [hist:2026-10-18 8083aaaf] [c:09548131] [c:97bf2a7c] [c:642dc489] [c:77d96a5d] |
| 2026-10-19 | BANK_B lookup bug (722) found; CAM persist / survives flush tests; helper functions; ID naming SWITCH_AVV_0NN; "AVV Switch" sheet created | [m:fdb-722-lookup-ignores-bank-b] [c:ac5079bc] [c:132ebe79] [c:1430e2d8] [s:7a12723f] |
| 2026-10-20 | Learning tests 013-015, 017; exact-match 012; FMR CONFIG_MODE init fix | [c:bc8d905e] [c:ebb9bd13] [c:6114641f] [c:6d3caa71] [c:0fd40b7e] [s:7a12723f] |
| 2026-10-21..10-24 | New trap group `avv_trap.c` (capacity/miss/TRAP_ALL/remove, untagged AFT, multiple rule match); TRAP_LLC_2 dead found | [c:2e391b3b] [c:a7f29814] [c:9253b17c] [c:fbff9b6e] [m:trap-llc-2-dead-in-rtl] |
| 2026-10-23..10-24 | `avv_fdb_prepare_entry`/`avv_fdb_execute` moved to eth_common, VID 1 for tests, AVV_TEST_PORT_1/_2 | [c:9e9639fe] [c:35819f62] [c:4576079d] [c:de64aba7] |
| 2026-10-25 | VLAN group `avv_vlan.c` (then IDs 037..049, 055..063); priority-tag VID 0 deviation found | [c:15aba88b] [m:priority-tag-no-pvid] |
| 2026-10-26..11-02 | Board moves to 723_0_005; port to 874_0_007 driver and 723_0_005 regmap; SWITCH_AVV_005 re-enabled (BANK_B fixed) | [c:8f88013d] [c:85ab2a75] |
| 2026-11-02..11-03 | Bug tests numbered downward from 999: SWITCH_AVV_999 trap_llc_tagged, SWITCH_AVV_998 ethertype_vlan_priority_bug | [s:7a12723f] [c:c11e3b29] |
| 2026-11-05 | Dual-port automation (port number in protocol) | [c:001693ee] |
| 2026-11-11..11-13 | Hash tests, forwarding/flooding, to-CPU override, aging, bank switch, VLAN flood/FID/member tests; CAN gateway echo and port-5 override RCAs; run 1054 = 92 tests 0 failures | [s:42991a6a] [run:btc805/968] [run:btc805/982] [run:btc805/1054] |
| 2026-11-16 | Jira CS-3671 (FLOOD_CONTROL to-CPU only port 5) filed | [m:jira-filed-port-state-cpu-exemption] [hist:2026-11-16 fb207a31] |
| 2026-11-18 | Squashed "temp commit" split into 12-13 commits; SWITCH_AVV_996 gateway echo reproducer; tests run on SDMA instance 1 | [s:42991a6a] [c:688cd33e] [c:d4058ec2] |
| 2026-11-19 | 016 multi-move + port-B drain; 086 (now 079) to 723_0_006 trap priority; ethertype trap tests re-enabled; gateway echo counted with inbound capture filter | [c:75598c5b] [c:903a16f1] [c:b404ab97] [c:66e40e5d] [c:4dae9517] |
| 2026-11-23 | Code IDs renumbered to match BB_SDK_AVV sheet; 071 (now 064) programs both LLC slots | [c:35758bb3] [c:2a6dd20d] |
| 2026-12-02 | Code-style cleanup of whole tests_avv; SWITCH_AVV_042 judged against 802.1Q | [c:11c766b3] [s:2c0792e6] |
| 2026-12-04 | SWITCH_AVV_080 changed to expect trapping (fails = bug); SDMA instance back to 0 | [s:be0a8bd0] [c:dfdbb4d8] [run:btc805/2102] |
| 2026-12-09 | AVV_CPU_PORT_IDX derived from CCO_CFG_SDMA_MGMT_INSTANCE_IDX (CCO_MGMT_CPU_PORT) | [c:7804af84] [s:95dc7d36] |
| 2026-12-10 | Feature-coverage table and Setup/Flow/Validation text rebuilt for all rows | [s:242d1ae1] |
| 2026-12-14..12-16 | ZeBu campaign: L2 tests 82/94 pass on 12-14 (all failures explained), 8 KB SDMA threshold RCA | [s:404818df] |
| 2026-12-15..12-17 | Confluence FDB page note "no learning on CPU ports"; VLAN Behaviour Tables; FLOOD_CONTROL and VID 0 Jiras; Comcores confirms VID 0 bug CS-3705 (fix 723_0_007) | [s:13205f4a] [s:87ea9e92] [s:3e095106] |
| 2026-12-30 | Full run 2659: 157 tests 17 failures, all predicted from the sheet | [s:5ac967d6] [run:btc805/2659] |

## 2. Framework used by the L2 tests

### 2.1 Files and groups
- Source dir `~/work/tests/tests_avv/` (earlier `tests/avv_tests`, renamed 2026-10-19 [c:9fc3a95d]). L2 files: `src/avv_fdb.c` (group fdb, 25 TESTs), `src/avv_learning.c` (learning, 5), `src/avv_trap.c` (trap, 20), `src/avv_vlan.c` (vlan, 29); headers `inc/avv_fdb.h`, `inc/avv_trap.h`, `inc/avv_vlan.h`; shared `src/avv_eth_common.c` / `inc/avv_eth_common.h`, `src/avv_automation.c` / `inc/avv_automation.h`, `src/avv_main.c`; PC side `scripts/test_automation.py` + `test_automation.sh` [static_sources §1.6] [c:7275199e].
- `avv_main.c` group order: sdma_egress, sdma_ingress, fdb, learning, trap, vlan, fmr, statistics, psfp, benchmark (verified in HEAD 2026-12-30).
- Unity fixture framework. Unity is built with `UNITY_EXCLUDE_SETJMP_H`, so a failed assert does not leave the test; style rule TEST_FAIL() + TEST_ABORT() [s:7a12723f] [s:32545721] [s:95dc7d36]; project skill `avv-test-style` (one statement per line, TEST_FAIL+TEST_ABORT, minimal edits) [s:7a12723f].
- Prints: TEST_PRINTF replaced by TEST_LOG_ERROR/INFO/DEBUG on 2026-12-02 (248 calls); Release (CONFIG_RELEASE) keeps only ERROR; INFO/DEBUG compiled out; LOG_BUFFER_SIZE 128 cut [c:f4c06fc5] [m:avv-prints-test-log-info]; `%u` for unsigned and bare `%x` for hex (PR review 2026-12-14) [c:8b6cbd60] [s:8c0da149].

### 2.2 Board-side constants (HEAD, verified in headers 2026-12-30)
| Macro | Value | Meaning |
|---|---|---|
| AVV_TEST_PORT_1 | 1U | PC-facing switch port (frames enter here) [c:de64aba7] |
| AVV_TEST_PORT_2 | 0U | forwarding sink, second NIC captures here |
| AVV_CPU_PORT_IDX | CCO_MGMT_CPU_PORT = CCO_SDMA_CPU_PORT(CCO_CFG_SDMA_MGMT_INSTANCE_IDX) | history: CCO_SDMA_CPU_PORT(0)=port 4 until 2026-11-18, (1)=port 5 from [c:d4058ec2], back to 0 on 2026-12-04 [c:dfdbb4d8], derived from config since [c:7804af84] |
| AVV_CPU_PORT_MASK | 1U << AVV_CPU_PORT_IDX | 0x10 for port 4 |
| AVV_TEST_MAC | 0x001122334455 | = PC INGRESS_DST_MAC |
| AVV_BOARD_MAC | 00:11:11:11:44:55 | SA of board frames |
| AVV_TEST_ETHERTYPE | 0x88B5 | test EtherType |
| AVV_FDB_BASE_MAC | 02:00:00:00:00:00 | DA base for FDB tests (PC DA = base + seq) |
| AVV_FDB_MCAST_MAC | 03:00:00:00:00:00 | multicast DA (I/G bit = key bit 40) |
| AVV_FDB_BCAST_MAC_BYTES | FF:FF:FF:FF:FF:FF | broadcast |
| AVV_LEARN_BASE_MAC | 02:11:22:33:44:55 | SA base for learning tests |
| AVV_FDB_VID / AVV_FDB_FID | 1 / 0 | test VID (VID 0 avoided) and FID [c:4576079d] |
| AVV_FDB_TABLE_ENTRIES / CAM / TOTAL | 512 / 4 / 516 | 2 tables x 256 buckets + 4 CAM |
| AVV_FDB_AGING_WORDS | 17 | (516+31)/32 aging words; bit = bucket*2 + table |
| AVV_FDB_AGING_TABLE0_MASK / TABLE1_MASK | 0x55555555 / 0xAAAAAAAA | even bits = table 0, odd = table 1 |
| AVV_LEARN_FIFO_DEPTH | (1U << P_LEARN_FIFO_BITS) - 1 = 15 | final code says 15; earlier sessions said 16 (superseded; KB 05_known_hw_issues "learning FIFO holds 15") [s:7a12723f] |
| AVV_VLAN_AFT_UNTAGGED_ONLY / TAGGED_ONLY / ADMIT_ALL | 0x0 / 0x1 / 0x3 | AFT field values |
| AVV_VLAN_TPID | 0x8100 | CFG_QINQ.tpid |
| AVV_VLAN_TEST_PVID / PCP / DEI | 200 / 1 / 1 | port-default test values |
| AVV_VLAN_TABLE_VID / OTHER_VID | 10 / 11 | VLAN table tests |
| AVV_VLAN_PRIO_TAG_VID / PCP / DEI | 0 / 3 / 0 | priority-tag test frame |
| AVV_VLAN_FLUSH_FIRST_VID / COUNT | 1 / 4095 | flush sweep skips VID 0 |
| AVV_TRAP_* | ethertypes IPv4 0x0800, IPv6 0x86DD, PTP 0x88F7, ARP 0x0806, LLDP 0x88CC; MAC_1 0A:11:22:33:44:55, MAC_2 0A:66:77:88:99:AA; LLC 0xAA/0xAA, 0x42/0x42, 0xF0/0xF0; VID_1 100, VID_2 200; PC VID 1; slots ethertype 4, MAC 2, LLC 2 | `inc/avv_trap.h` |
| AVV_SDMA_Q_INDEX(port, tc) | port + tc*P_N_TCS | queue index; CPU-port queue for port 1 TC0 = 1 |
| AVV_HW_SDMA_RX_Q_LEN / TX | 1<<14 (16 KB) | must exceed the 8 KB ingress drop threshold [m:sdma-ingress-queue-must-exceed-8k] |

### 2.3 `avv_init()` sequence and its fixes (`avv_eth_common.c`)
- `avv_init()` runs once before the first test (global `g_avv_ccod`), first written 2026-10-07..08 [hist:2026-10-07 a5c5391c] [c:ba29454a].
- Steps (as of HEAD; assembled from sessions): `cco_hw_reset()`; `avv_fmr_init()`; `avv_port_init()` (PCP->TC identity 0x76543210 on every port [c:fc5c3795], CFG_PCP regeneration identity 0x76543210 [s:5f53c067], CFG_FC_TC2FT 0x22222222 = Express [s:597de286], CPU port default PCP field 0xE [c:6cbdca1e], CFG_QINQ tpid 0x8100 [s:7a12723f]); `avv_phy_init()` (PHY probe, link check per port, resolved speed applied to GBL rate_sel and FMR PORT_SPEEDS; CPU/SDMA ports stay 1G) [c:ffc304f9]; `avv_sdma_init()` (queues for P_N_USED_ETH_PORTS x P_N_TCS, both ports, RX IRQ enabled) [c:af944c58]; CFG_CPU_PORT mask = AVV_CPU_PORT_MASK (avv_eth_common.c:225/230; run 2656 printed cfg_cpu_port 0x10) [s:ed329670]; `cco_stats_init()` (added for statistics, see 06).
- Fix 2026-10-20: AVV failed after a fresh bitstream until the `1g_switch_freertos` app ran once. Root cause: `avv_init()` called only `cco_hw_reset()`, never `cco_hw_init()`, so `D74_FORWARD_MODE_RESOLUTION_CONTROL` (block 0x51c, reg +0x4) CONFIG_MODE bit 8 stayed 0; `cco_hw_init()` (`third_party/drivers/cco874/cco.c:220-232`) writes CONFIG_MODE=1, CTF_ENABLE=0, CTF_RECEPTION=0xF. Added static `avv_fmr_init()` after `cco_hw_reset()`. Code-confirmed; cold-boot board confirmation not shown (confidence medium-high) [s:7a12723f].
- A first suspicion (missing LLP BIU enable `*0x0238d928 = 2`) was retracted: Unity UNITY_OUTPUT_START -> `test_framework_init()` already writes it (`tests/test_framework/unity_config.h:240-244`) [s:7a12723f].
- Fix 2026-10-28 (branch feat/avv_rgmii only, never merged): 874_3_007 `cco_hw_reset()` asserts GMII_RX.CLR on every Ethernet port; only `cco_link_status` releases it; AVV init released it explicitly [c:d76d15a0].
- Secondary gap noted, not fixed: `D74_FDB_LOOKUP_ENGINE_PORT_MASK` init (cco_port_init_cpu) [s:7a12723f].
- Board parameters: P_N_ETH_PORTS 3 (723 subsystem, ports 0-2), port 3 = CAN/1722 gateway (p8), port 4 = SDMA 0, port 5 = SDMA 1, P_N_PORTS 6, P_N_TCS 8, P_N_USED_ETH_PORTS 2 (two DP83865 PHYs wired) [s:bb76c97c] [s:5e6a71a7]. 722 driver params said P_N_ETH_PORTS 4, P_N_PORTS 5 (superseded) [s:7a12723f].

### 2.4 L2 helpers (avv_fdb.c, avv_eth_common.c, avv_learning.c, avv_trap.c, avv_vlan.c)
| Helper | Purpose | Evidence |
|---|---|---|
| `avv_fdb_prepare_entry(mac, fid, port_mask)` + `avv_fdb_execute(bucket, table, cam, ...)` | write INSERT_KEY/INSERT_FIELD then execute insert/delete; delete needs no prepare (RTL delete writes zeros, key regs unused) | [c:9e9639fe] [s:42991a6a] |
| `avv_fdb_config()` / `avv_fdb_init()` | vid2fid mapping (all VIDs -> FID 0), simple hash | [hist:2026-10-23 56e2ad90] [c:35819f62] |
| `avv_fdb_select_bank(wr_bank, rd_bank)` | BANK_SWITCH 0x13c4 BANK_WR bit0 (SW) / BANK_RD bit1 (HW); changed from 1-arg to 2-arg 2026-11-12 (21 callers) | [s:42991a6a] [s:3037f299] |
| `avv_fdb_flush()` | flush per bank; CAM entries deleted in teardown because FLUSH keeps CAM | [c:132ebe79] [m:fdb-flush-does-not-clear-cam] |
| `avv_fdb_rx_frames(q, count, ..., vid)` | request PC frames, drain CPU queue, count hits in `fdb_entry_hit[]`; `vid` param added 2026-11-11 (13 callers pass 0) | [c:132ebe79] [s:42991a6a] |
| `avv_fdb_rx_dropped()` | request frames, true if none reached SDMA | [c:132ebe79] |
| `avv_fdb_set_hash(simple, htype)`, `avv_fdb_rj_bucket(tid, htype, mac, fid)` | program CFG_HASH, compute rj65/rj66 bucket via `cco_hash_rj65_folded/rj66_folded` (cco_hash.c added to cco874_baremetal) | [s:42991a6a] |
| `avv_fdb_flooding_enable(en, mcast_disable, mcast_to_cpu, bcast_to_cpu)` | FLOOD_CONTROL 0x13c8 | [s:42991a6a] |
| `avv_fdb_select_age_bank`, `avv_fdb_aging_read`, `avv_fdb_aging_clear` | AGING_ADDR 0x13e4 (addr[15:0], READ bit16, WRITE bit17) / AGING_DATA | [s:42991a6a] |
| `avv_fdb_clear()` | remove all inserted entries (teardown) | [s:42991a6a] |
| `avv_learn_rx_frames()` | learning-frame requests and drain | [s:42991a6a] |
| `avv_trap_ethertype_set/llc_set/vlan_set/ethertype_clear`, `avv_trap_rx_frames(q, size, count)`, `avv_trap_recv_cb` with expected-frame context `g_avv_trap_frames[]` | trap programming via `cco_trap_*` driver (cco_trap.c added to cco874_baremetal), count-driven single request, per-frame check of DA/SA/TPID/PCP/VID/EtherType | [s:7a12723f] [c:98fdd148] [c:fbff9b6e] |
| `avv_vlan_filter_enable(en, flooding)`, `avv_vlan_egress_tagging_set()` | VLAN_CONTROL / CFG_VLAN_TXP | [s:42991a6a] [hist:2026-10-25 5d28df63] |
| `avv_sdma_drain_rx()` | TEST_SETUP of fdb/learning/trap/vlan asserts 0 stale frames in ingress queues ("stale frames in ingress queues") | [s:404818df] [s:845d97e4] |
| `avv_print_mac()`, `avv_ioread32/avv_iowrite32` | debug print; MMIO wrappers replacing os_fpga_ioread32/iowrite32 | [s:42991a6a] [hist:2026-10-28 bf22a2c6] |
- Style rules applied to all L2 code by the user: register writes in two statements `val = FIELD_PREP(...); avv_iowrite32(val, addr);` [m:register-write-two-statements]; no new helpers unless asked; flat per-step test bodies [s:42991a6a]; short one-clause step comments `// N. what is set: what is expected` [m:short-step-comments]; `&= 0xFFFFFFFFU` redundant mask removed (34 places) [c:c7302e8c].

### 2.5 PC side relevant to L2 (details in 07)
- Wire IDs `switch_NNN`; PC regex `TEST_ID_RE = (?:switch_|bench_)?\d{3}` — non-numeric IDs hang the board [s:7a12723f] [s:887190fd].
- Builders: `build_seq_frame`, `build_fdb_frame`, `fdb_send_frames` (DA = base + seq; kwargs `vid` default VLAN_VID=1, `dst_base`), `learn_send_frames` (`src_offset`), `build_trap_ethertype_frame/mac_frame/llc_frame/vlan_frame/llc_tagged_frame` (scapy Dot3/LLC for 802.3), `MCAST_BASE_MAC`, `BCAST_MAC`, `FDB_SAME_HASH_STRIDE`, `send_frames_all_ports` (PORT_ALL = 255) [s:7a12723f] [s:42991a6a].
- Capture: `FrameCapture` counts frames per NIC; own-SA filter (2026-11-14) dropped the gateway echo, replaced 2026-11-19 by kernel BPF `filter="inbound"` [s:a93c1454] [c:4dae9517].
- Ingress protocol: board "<ID>" -> PC "ready"; board "<port>, <frames>, <size>, <tc>, <vid>" request; "return count" = frames the PC sent; "return count, <port>" = frames captured on that NIC [s:47a8fb3b] [s:0ce774a4].
- Stray PC traffic contaminates CPU-queue counts: IPv4 broadcast UDP 192.168.1.255:1534 "TCF2" from 84:47:09:38:d7:2d matched the IPv4 ethertype trap; ARP/mDNS flooded to CPU in 998; mitigation `nmcli dev set enp44s0 managed no`, `ip addr flush`, `ip link set ... arp off`, disable IPv6, `multicast off` [s:7a12723f] [s:a93c1454] [s:32545721].

## 3. Test-ID renumbering history (L2)
### 3.1 Conventions
- Sheet "AVV Switch" (2026-10-19, `~/test_plans/BB_AVV_NW.xlsx`): IDs `SWITCH_AVV_0NN`, 000-003 reserved for register tests, FDB from 004, learning 013-018 [s:7a12723f].
- Bug-reproducer tests count down from 999 and must PASS while the bug exists (assert observed behaviour): SWITCH_AVV_999 (trap_llc_tagged, later normal ID 080), 998 (ethertype_vlan_priority_bug), 997 (fmr_ctf_forwarding_all_tcs dummy PC id, and SDMA_AVV_997), 996 (gateway_multicast_echo), 995 (FMR, later 102) [s:7a12723f] [s:42991a6a] [hist:2026-11-02 1ffdbcc7].
- Rule from 2026-11-17 on: functional tests assert the SPEC and fail as bug reminders; reproducers (99x) assert the bug [s:42991a6a].

### 3.2 Renumber events
| Date | Change | Evidence |
|---|---|---|
| 2026-10-19..10-25 | FDB 004-012, learning 013-017, trap 019-031, untagged trap 032-035, multiple rule match 036, VLAN 037-049 and 055-063 | [c:1430e2d8] [c:2e391b3b] [c:a7f29814] [c:9253b17c] [c:15aba88b] |
| 2026-11-11 | Hash tests get 019-021 (plan 019-025); trap 019-026 -> 069-076 (+50) | [s:42991a6a] [c:9192cb9b] |
| 2026-11-12 | Forwarding 026-034; trap 027-036 -> 077-086 (+50); aging/bank 035-037 | [s:42991a6a] |
| 2026-11-12..13 | VLAN 037-049 -> 038-050; new 051-055 (flood, FID); 055-063 -> 056-064; new 065, 066 | [s:42991a6a] [c:6d38daf2] |
| 2026-11-23 (pass 1, from ~/test_plans copy) | forwarding 026..034 -> 022..030, aging 035..037 -> 031..033, VLAN 038..066 -> 034..062, trap 069..086 -> 063..080, llc_tagged 999 -> 081 (67 renames) | [s:42991a6a] |
| 2026-11-23 (pass 2, from user-edited ~/BB_SDK_AVV copy; committed) | hash 018..020, forwarding 021..029, aging 030..032, VLAN 033..061, trap 062..080 (llc_tagged = 080); 996/997/998 kept (70 renames) | [s:42991a6a] [c:35758bb3] |
| 2026-12-04 | L2 IDs unchanged; FMR 995 -> 102, statistics -6, SDMA_AVV_010 row inserted in sheet (see 04, 06) | [s:be0a8bd0] [c:ecbaca12] |
- Sheet duplicates existed on plan-only rows (018, 022-025, 067/068, 073); the trap block in the sheet was shifted by one vs code until the 11-23 renumber because the sheet had an extra row `switch_trap_destination_port_mask` at 073 [s:42991a6a] [s:8972242a]. The update-test-plan skill matches by test NAME for this reason [m:update-test-plan-skill].

### 3.3 Final -> older ID map (L2)
| Final | Name | 11-12..11-23 ID | Oct ID |
|---|---|---|---|
| 004-012 | FDB management | same | same |
| 013-017 | learning | same | same |
| 018 | switch_hash_generation | 019 | - |
| 019 | switch_hash_configuration_mismatch | 020 | - |
| 020 | switch_hash_simple_ignores_vid2fid | 021 | - |
| 021-029 | forwarding/flooding (see 4.4) | 026-034 | - |
| 030-032 | aging, bank switch | 035-037 | - |
| 033-045 | VLAN ingress/table | 038-050 | 037-049 |
| 046-050 | VLAN flood, FID | 051-055 | - |
| 051-059 | VLAN egress | 056-064 | 055-063 |
| 060-061 | VLAN member port | 065-066 | - |
| 062-069 | trap capacity/miss | 069-076 | 019-026 |
| 070-074 | TRAP_ALL, rule remove | 077-081 | 027-031 |
| 075-078 | trap untagged AFT | 082-085 | 032-035 |
| 079 | switch_trap_multiple_rule_match | 086 | 036 |
| 080 | switch_trap_llc_tagged | 999 (from 11-02) | - |
| 996 | switch_gateway_multicast_echo | 996 | - |
| 998 | switch_trap_ethertype_vlan_priority_bug | 998 | - |

## 4. Tests by area (final IDs; results P-SoC / R-SoC / ZeBu from the 2026-12-28 sheet)

### 4.1 FDB management (`avv_fdb.c`, group fdb)
| ID | Name | Method | P/R/Z | Notes |
|---|---|---|---|---|
| SWITCH_AVV_004 | switch_fdb_insert_table_bank_a | miss step (frame not at CPU), insert DA base MAC in bank A table, PC frames reach CPU queue | Pass/Pass/Pass | first FDB test 2026-10-18 [c:09548131] |
| SWITCH_AVV_005 | switch_fdb_insert_table_bank_b | same in bank B | Fail/Pass/Pass | failed on 722: lookup always bank 0 (RTL ternary swap `d74_fdb_lookup_engine.sv:182`); fixed in 723; re-enabled 2026-11-02 [m:fdb-722-lookup-ignores-bank-b] [c:85ab2a75]; run 1212 failure "frame 1: sequence number 31355 out of range" = SDMA aligner corruption from earlier queue-reset tests, not FDB (0x7A7B = pad bytes 142/143) [run:btc805/1212] [s:42991a6a] |
| SWITCH_AVV_006 | switch_fdb_insert_cam | CAM insert (CAM index = INSERT_ADDR.HASH[1:0], table field ignored) | Pass/Pass/Pass | [m:fdb-722-lookup-ignores-bank-b] |
| SWITCH_AVV_007 | switch_fdb_capacity_limit | fill 512 table + 4 CAM entries, 516 frames, every hit counted in `fdb_entry_hit[]` | Pass/Pass/Not Run (ZeBu follow-up 12-15: Fail 339/512 and 355/512 on retry) | on 722 bank 1 first got 4/516; ZeBu loss attributed to SDMA queue overflow at slow CPU (inferred, user left as Fail) [s:404818df] |
| SWITCH_AVV_008 | switch_fdb_entry_remove_table | insert, hit, delete (no prepare needed), miss | Pass/Pass/Pass | [s:42991a6a] |
| SWITCH_AVV_009 | switch_fdb_entry_remove_cam | same for CAM | Pass/Pass/Pass | |
| SWITCH_AVV_010 | switch_fdb_cam_persist_bank_switch | CAM entry, toggle bank A->B->A, entry still hit | Pass/Pass/Pass | ZeBu first runs 2-3 of 4 frames = 8 KB ingress threshold; pass with 16 KB [s:404818df] |
| SWITCH_AVV_011 | switch_fdb_cam_survives_flush | table + CAM entries, flush bank table, CAM still hits | Pass/Pass/Pass | proves FLUSH keeps CAM [m:fdb-flush-does-not-clear-cam] |
| SWITCH_AVV_012 | switch_fdb_exact_match_same_hash | two MACs same bucket; lookup needs exact MAC | Pass/Pass/Pass | [c:0fd40b7e] |
| SWITCH_AVV_996 | switch_gateway_multicast_echo | reproducer: multicast DA with flood mask 0 -> queue 1 = 1, port 0 = 2, port 1 = 1 untagged echo, gateway queue `AVV_SDMA_Q_INDEX(P_N_ETH_PORTS,0)` = 1; with mask bit 3 set: 1/1/0/0 | passes while bug exists | [c:688cd33e] [s:42991a6a]; run 1201 failed "Expected 1 Was 0 frames echoed back on port 1" until own-SA capture filter replaced by inbound BPF [run:btc805/1201] [s:a93c1454] |
- Redundancy review 2026-11-17: planned `lookup_hit_table`, `lookup_hit_cam`, `lookup_miss`, `dual_table_lookup_hit` are covered by 004-011 / 012 / 028 (now 023) — recommended "covered"; sheet rows later removed [s:621eb77e] [s:242d1ae1].

### 4.2 Hash (`avv_fdb.c`)
| ID | Name | Method | P/R/Z |
|---|---|---|---|
| SWITCH_AVV_018 | switch_hash_generation | for htype values compute rj65 (table 0) / rj66 (table 1) bucket in SW, insert there, frame must hit; teardown restores simple hash | Not Run/Pass/Pass |
| SWITCH_AVV_019 | switch_hash_configuration_mismatch | steps 1-5: mode mismatch (simple vs rj), salt mismatch (htype), match | Not Run/Pass/Pass |
| SWITCH_AVV_020 | switch_hash_simple_ignores_vid2fid | one DMAC; VID 1 -> FID 0, VID 2 -> FID 1 via CFG_VID2FID; {FID0,MAC} in table 0 and {FID1,MAC} in table 1 at same simple bucket 0x00; both frames reach CPU; VID2FID restored inside the test | Not Run/Pass/Pass |
- CFG_HASH (frame parser 0x60): htype[7:4], simple[0]. htype is a 4-bit salt XORed into the rj65/rj66 LFSR key (16 variants), not an algorithm selector; P_N_HASH = 2 (cuckoo, rj65 table 0, rj66 table 1); simple=1 -> bucket = MAC[7:0] (last wire octet), FID excluded from the index but kept in stored key/compare; the simple bit must match the driver compile-time setting (`CCO_CFG_FDB_USE_SIMPLE_HASH` default 0, cco_config.h:223-231) or all lookups break [s:42991a6a] [s:7a12723f].
- Precomputed buckets for 02:00:00:00:00:00 FID 0: htype 0 rj65 0x0d / rj66 0x62; htype 1 0xef/0xa9; htype 5 0x17/0xdb; htype F 0x1b/0x87; simple 0x00; rj65 FID 1 = 0x4a [s:42991a6a].
- First 021 draft used rj as control; user rejected ("why using rj?") [s:42991a6a].

### 4.3 Learning (`avv_learning.c`)
- Registers (722 driver view): FDB lookup engine base 0x178; LEARN_FIFO +0x8 (READ bit0 strobe pop, EMPTY bit2, FULL bit3), LEARN_OUT0 +0xc = MAC[31:0], LEARN_OUT1 +0x10 = {mac_move[31], VID[30:19], port[18:16], MAC[47:32]}; no count register [s:7a12723f] [s:2c0792e6]. (In the 723 switch-window map the FDB lookup engine block is at 0x13a8 [s:bb76c97c]; both offsets are as quoted by the sessions.)
| ID | Name | Method | P/R/Z | Notes |
|---|---|---|---|---|
| SWITCH_AVV_013 | switch_learning_fifo_new_source_mac | new SA -> one learning event | Pass/Pass/Pass | [c:bc8d905e] |
| SWITCH_AVV_014 | switch_learning_fifo_field_extraction | 16 new SAs, fields and order match | Pass/Pass/Pass | run 1213 hang: `continue` in `avv_learn_rx_frames` skipped the timeout while IRQ set without consumable descriptor (same pattern in `avv_fdb_rx_frames`, avv_fdb.c:116) [run:btc805/1213] [s:42991a6a] |
| SWITCH_AVV_015 | switch_learning_fifo_full | 32 frames distinct SA, FULL set, then exactly FIFO-depth entries, then empty | Pass/Pass/Pass | depth 15 in final macro (16 in 10-20 session) |
| SWITCH_AVV_016 | switch_learning_mac_move_update | learn SA on one port, insert, then same SA from the other physical port -> mac_move event and port update; repeated several times | Not Run/Pass/Pass | first design (SA sent by SDMA via CPU port) invalid: RTL `learn_wr` gated by `learn_port < P_N_ETH_PORTS` (722 d74_fdb_lookup_engine.sv:764-775; 005 878-881; 006 895-898) -> CPU port never learns; board "Expected 4 Was 1" was stale OUT1 [s:7a12723f] [s:13205f4a]; redesigned with two PHYs 2026-11-11 [hist:2026-11-11 68e86b87] [c:a12a76f3]; multi-move [c:75598c5b]; port-B queue drain so frames do not leak into 099 (now 092) [c:903a16f1] [run:btc805/1225] |
| SWITCH_AVV_017 | switch_learning_duplicate_source_mac | learned + inserted SA sent again -> no event | Pass/Pass/Pass | [c:6d3caa71] |
- SWITCH_AVV_018 switch_learning_fifo_ordering (sheet, Oct) dropped as redundant with 014/015 [s:621eb77e].
- Learning before the FMR init fix: 013/014/015/017 all "Expected N Was 0" on 2026-10-20 [s:7a12723f].

### 4.4 Forwarding, flooding and to-CPU override (`avv_fdb.c`)
- FLOOD_CONTROL 0x13c8: flooding_en[0], vlan_en[1], multicast_disable[2], multicast_to_cpu[3], broadcast_to_cpu[4]; PORT_MASK 0x13ac is a flood DISABLE mask: flood vector = ~mask minus ingress (`d74_switch_lookup_engine.sv:330-385`) [s:42991a6a] [s:87ea9e92].
- Every test excludes port 3 (gateway) from flooding: `flood_exclude_all = (1U << P_N_PORTS) - 1` then clear included bits (values printed 0x2f, 0x2e, 0x1f, 0x3f); PORT_MASK = 0 restored in TEST_TEAR_DOWN(fdb) [s:42991a6a].
- Test step pattern required by the user: write mask; `avv_auto_ingress_send_frames`; `recv_count` assert; `os_udelay(AVV_SDMA_INGRESS_RX_WAIT_US)`; unconditional `avv_sdma_recv_frame`; assert frames; `fdb_entry_hit`; IRQ bit clear; `avv_auto_egress_captured_frames(port 0)` [s:42991a6a].
| ID | Name (11-12 ID) | Method | P/R/Z | Notes |
|---|---|---|---|---|
| SWITCH_AVV_021 | switch_unicast_known_forwarding (026) | FDB hit -> only learned port | Not Run/Pass/Pass | ZeBu basic test [s:8c0da149] |
| SWITCH_AVV_022 | switch_unicast_unknown_flood_port_mask (027) | several masks, flood set exact | Not Run/Pass/Pass | |
| SWITCH_AVV_023 | switch_unicast_unknown_flood_disabled_drop (028) | flooding_en 0 -> dropped | Not Run/Pass/Pass | |
| SWITCH_AVV_024 | switch_multicast_known_forwarding (029) | multicast FDB entry groups: both, CPU only, port 0 only (empty group removed by user) | Not Run/Pass/Pass | known multicast uses entry mask; empty mask = drop |
| SWITCH_AVV_025 | switch_multicast_unknown_flood_port_mask (030) | flood masks | Not Run/Pass/Pass | run 968 fail "port 0 expected 1 was 2" = gateway echo |
| SWITCH_AVV_026 | switch_broadcast_flood_port_mask (031) | flood masks | Not Run/Pass/Pass | same echo in run 968 |
| SWITCH_AVV_027 | switch_broadcast_cpu_override (032) | broadcast_to_cpu=1 -> CPU queue only, for every mask (flood_include[] array) | Not Run/Fail/Fail | RTL bug: override sets only `flood_vector_c[P_N_PORTS-1]` = port 5 (SDMA 1), PORT_MASK ignored (`d74_switch_lookup_engine.sv:331-340`); HW-confirmed run 982; CS-3671 filed 2026-11-16, fix 723_0_007 [m:flood-to-cpu-override-port5] [run:btc805/982] |
| SWITCH_AVV_028 | switch_multicast_cpu_override (033) | same for multicast_to_cpu | Not Run/Fail/Fail | same |
| SWITCH_AVV_029 | switch_multicast_unknown_flood_disabled_independent (034) | request 0 multicast DA, request 1 unicast; mcast dropped, unicast floods | Not Run/Pass/Pass | |
- Superseded belief: 032/033 (now 027/028) were first written to assert RTL behaviour (frame goes to port 5, queue 0 empty) and passed; when the user moved CPU to SDMA 1 (run 1061 "Expected 0 Was 1 frames in sdma queue 0") he called it out; rewritten 2026-11-17 to assert spec (1 frame in CPU queue, 0 on port 0 for every mask) with comment about the hard-wired P_N_PORTS-1 [run:btc805/1061] [s:42991a6a].
- With CPU = SDMA 1 (2026-11-18..12-04) 027/028 passed; with CPU = SDMA 0 (from [c:dfdbb4d8]) they fail again (runs 2101/2102, "frames in sdma queue 0: Expected 1 Was 0", avv_fdb.c:1154/1209) [run:btc805/2101] [s:be0a8bd0].
- Test-helper bug fixed 2026-11-12: `avv_eth_tx_bc_frames` (avv_eth_common.c:455) computed the port-5 broadcast counter address as 0x2574 (outside egress stats block ending 0x2504) -> bus stall in run 981; correct `ES_STATISTICS_MEM_ADDR(port) + TX_BCAST_PKT_COUNT_LOCAL_ADDR` (port 0 0x24b0, port 5 0x2500); port-5 counter asserts then removed by the user because CPU-port egress stats count every frame as unicast [run:btc805/981] [run:btc805/982] [s:42991a6a].
- FLOODING_EN is the master gate for every miss including broadcast (lines 366-378): cannot disable unknown-unicast flooding while still flooding broadcast; driver header `cco_fdb.h:437` says flooding_en affects only unknown unicast. Judged a limitation vs 802.1Q; untested workaround = static FDB entry for ff:ff:ff:ff:ff:ff per FID; Jira drafted 2026-12-16 "FLOOD_CONTROL: disable unknown unicast flooding and still flood broadcast" (filing status unclear) [s:42991a6a] [s:87ea9e92] [s:13205f4a].
- MULTICAST_DISABLE use suggested but not tested [s:42991a6a].

### 4.5 Aging and bank switch (`avv_fdb.c`)
- RTL (723_0_005 `d74_fdb_lookup_engine.sv`): aging FIFO written only on SOURCE-address lookup hit (lines 881-885, le_key_source, key_found || cam_exist); bit = bucket*2 + table (751, 815), CAM entry i at bit 540+i; 17 x 32-bit words; two aging banks: BANK_SWITCH.age_bank (bit 4) selects the bank HW writes, register interface reads/clears the other (722-745); same as `cco_fdb_hw_get_aging` / `cco_fdb_hw_switch_aging_bank` [s:42991a6a].
| ID | Name (11-12 ID) | Method | P/R/Z | Notes |
|---|---|---|---|---|
| SWITCH_AVV_030 | switch_aging_seen_bit_update (035) | fill all 512 table entries (SA = LEARN_BASE + n, port 1), DA in CAM slot 0, 10 rounds of one 512-frame request, toggle age_bank, words 0-15 = 0xffffffff, word 16 = 0, clear; ~30-40 s | Not Run/Pass/Not Run (ZeBu follow-up Fail 339/512) | first version per-entry x10 = 5120 UART round trips 10-15 min, rejected as "extremely slow" [s:42991a6a] [s:404818df] |
| SWITCH_AVV_031 | switch_aging_dual_bank_operation (036) | round 1 table-0 SAs (256 frames) in bank 0 -> 0x55555555 words 0-15; round 2 table-1 SAs (src_offset 256) in bank 1 -> 0xAAAAAAAA | Not Run/Pass/Not Run (ZeBu Fail 219/256) | user kept only rounds 1-2 |
| SWITCH_AVV_032 | switch_bank_switch_operation (037) | (0,0) insert old MAC -> received; SW bank B (1,0) insert new MAC (BASE+0x100, same bucket) -> old still received; HW to B (1,1) -> old dropped, new received | Not Run/Pass/Not Run | |
- FDB banking findings: insert writes SW bank (BANK_WR), lookup reads BANK_RD; 722 lookup ignored bank (bug, fixed 723); CAM is bank-independent [m:fdb-722-lookup-ignores-bank-b].

### 4.6 VLAN (`avv_vlan.c`, group vlan)
- Created 2026-10-25 [c:15aba88b]; frame requests gained an optional 4th field `vid` via `avv_auto_ingress_send_vlan_frames(frames, size, vid)` [hist:2026-10-25 5d28df63]. VLAN table stores inverted non-member mask (D74_FDB_LOOKUP_ENGINE_VLAN_CONTROL_1/2) [s:bb76c97c]. CPU port PVID 4 keeps the VLAN tag at the CPU [s:bb76c97c] [s:2c0792e6].
| ID | Name | P/R/Z | Notes |
|---|---|---|---|
| SWITCH_AVV_033 | switch_vlan_accept_tagged_tagged_only | Pass/Pass/Pass | AFT tagged only; TPID = CFG_QINQ.tpid |
| SWITCH_AVV_034 | switch_vlan_drop_untagged_tagged_only | Pass/Pass/Pass | |
| SWITCH_AVV_035 | switch_vlan_drop_tagged_untagged_only | Pass/Pass/Pass | AFT 0 drops non-zero-VID tagged frames (frm_drop_vld, d74_frame_parser.sv:566-567) [s:7a12723f] |
| SWITCH_AVV_036 | switch_vlan_accept_untagged_untagged_only | Pass/Pass/Pass | PVID assigned |
| SWITCH_AVV_037 | switch_vlan_accept_tagged_admit_all | Pass/Pass/Pass | |
| SWITCH_AVV_038 | switch_vlan_accept_untagged_admit_all | Pass/Pass/Pass | |
| SWITCH_AVV_039 | switch_vlan_tagged_unaffected_by_vlan_processing | Pass/Pass/Pass | own VID/PCP/DEI kept |
| SWITCH_AVV_040 | switch_vlan_untagged_assigned_port_defaults | Pass/Pass/Pass | PVID 200, PCP 1, DEI 1 |
| SWITCH_AVV_041 | switch_vlan_priority_tagged_accept_afts | Pass/Pass/Pass | same VID 0 assumption as 042 [s:2c0792e6] |
| SWITCH_AVV_042 | switch_vlan_priority_tagged_unaffected_by_vlan_processing | Pass/Pass/Pass | asserts current behaviour (VID 0 kept); per 802.1Q a priority-tagged frame must get the PVID; user judged the plan text wrong 2026-12-02; Comcores confirmed bug CS-3705, fixed in 723_0_007 (with CFG_VLAN.en=1 frame gets PVID, keeps PCP/DEI) -> test must expect PVID on 007 [s:2c0792e6] [s:87ea9e92] [s:3e095106] [m:priority-tag-no-pvid] |
| SWITCH_AVV_043 | switch_vlan_add_entry | Pass/Pass/Pass | VID 10 |
| SWITCH_AVV_044 | switch_vlan_remove_entry | Pass/Pass/Pass | |
| SWITCH_AVV_045 | switch_vlan_flush_table | Pass/Pass/Not Run (ZeBu Fail 1389/4095, 1404 on retry) | fill 4095 VIDs from VID 1 (VID 0 skipped, `g_avv_vlan_vid_seen[0]` asserted false), flush, none forwarded |
| SWITCH_AVV_046 | switch_broadcast_flood | Not Run/Pass/Pass | 4 VID-10 membership cases (ingress+CPU+port0, ingress+CPU, ingress+port0, ingress only); PORT_MASK 0 so only the VLAN row restricts; DA checked with TEST_ASSERT_EQUAL_HEX8_ARRAY [s:42991a6a] |
| SWITCH_AVV_047 | switch_unknown_ucast_flood | Not Run/Pass/Pass | |
| SWITCH_AVV_048 | switch_unknown_mcast_flood | Not Run/Pass/Pass | |
| SWITCH_AVV_049 | switch_fdb_hit_valid_fid | Not Run/Pass/Pass | VID 10 -> FID 5, entry {FID5, AVV_TEST_MAC} |
| SWITCH_AVV_050 | switch_fdb_miss_invalid_fid | Not Run/Pass/Pass | VID 10 -> FID 6 -> miss (control step removed by user) |
| SWITCH_AVV_051 | switch_vlan_egress_tagged_keeps_tag | Pass/Pass/Pass | egress CFG_VLAN_TXP V_TAGGED |
| SWITCH_AVV_052 | switch_vlan_egress_tagged_native_vid_stripped | Pass/Pass/Pass | VID == egress PVID -> untagged |
| SWITCH_AVV_053 | switch_vlan_egress_tagged_untagged_ingress_inserts_pvid | Pass/Pass/Pass | |
| SWITCH_AVV_054 | switch_vlan_egress_tagged_untagged_ingress_vlan_disabled_bypass | Pass/Pass/Pass | |
| SWITCH_AVV_055 | switch_vlan_egress_prio_tagged_forces_vid_zero | Pass/Pass/Pass | TAG_PRI port type (Comcores option) |
| SWITCH_AVV_056 | switch_vlan_egress_prio_tagged_untagged_ingress_inserts_prio_tag | Pass/Pass/Pass | |
| SWITCH_AVV_057 | switch_vlan_egress_prio_tagged_untagged_ingress_vlan_disabled_bypass | Pass/Pass/Pass | |
| SWITCH_AVV_058 | switch_vlan_egress_untagged_strips_tag | Pass/Pass/Pass | 4 bytes shorter |
| SWITCH_AVV_059 | switch_vlan_egress_untagged_untagged_ingress_stays_untagged | Pass/Pass/Pass | |
| SWITCH_AVV_060 | switch_vlan_forward_member_port | Not Run/Pass/Pass | known unicast checked against VLAN membership (`d74_switch_lookup_engine.sv:349-357, 367-369`) [s:42991a6a] |
| SWITCH_AVV_061 | switch_vlan_drop_nonmember_port | Not Run/Pass/Pass | port 0 member, entry -> CPU only, expect drop; overlaps 048 steps 2/4 |
- VLAN Behaviour Tables (ingress: tagged/untagged x AFT x EN -> admitted, internal VID, PCP; egress: V_TAGGED/TAG_PRI x arrived tagged/untagged x VID==P_VID -> Remove/Modify/Insert/Bypass) published on Confluence 3515646312 v4-v6 from RTL (`d74_frame_parser.sv` 536-647/717, `d74_fbs_tx_manager.sv` 733-777); priority-tag tables note "RTL differs from 802.1Q; found in 005, fixed in 007"; "Switch VID" renamed "Internal VID" [s:13205f4a].
- Writing 0 to CFG_VLAN sets AFT=0 (untagged only) -> VID-tagged frames dropped; AFT tagged-only also drops VID 0 frames [s:7a12723f].
- VLAN egress runner lines were commented in the user's tree on 2026-11-13; all VLAN tests passed in run 1054 [run:btc805/1054].

### 4.7 Trap (`avv_trap.c`, group trap)
- Driver `third_party/drivers/cco874/cco_trap.h/.c` (CCO_TRAP_ETHERTYPE_MAX 4, MAC_MAX 2, LLC_MAX 2, no VLAN API); `cco_trap.c` was missing from the cco874_baremetal CMake list and was added [s:7a12723f]. Driver `remove()` only clears HW if this boot's `insert()` set `slot_used[]` -> stale LLC rules (0x4242, 0xAAAA) survived reboot; tests later used own static set/clear helpers [s:7a12723f] [c:98fdd148].
- Common setup (user design): FDB entry AVV_TEST_MAC -> port 0 so the CPU sees frames only by trapping; frames DA = INGRESS_DST_MAC; VLAN processing disabled by a write-only full CFG_VLAN value (PVID = test port, AFT = 0x3, EN = 0) in setup, EN = 1 in teardown (write 0 broke AFT; read-modify-write hung the board because RAM registers are write-only on 722) [s:7a12723f].
- Trap destination fields: rule DST = port MASK ("dst port 0" means `1U << 0`, not empty mask); TRAP_ALL dst is a port INDEX [s:7a12723f].
- Trap priority in the parser (summary): cfg_cpu_port_mask > TRAP_ALL > MAC > Ethertype > VLAN > LLC (doc before 723_0_006); 723_0_006 documentation order CPU > TRAP_ALL > MAC > VLAN > EtherType > LLC, used by 079 since [c:b404ab97] [s:42991a6a].
| ID | Name | Method | P/R/Z | Notes |
|---|---|---|---|---|
| SWITCH_AVV_062 | switch_trap_ethertype_rule_capacity | 4 slots IPv4 0x0800, IPv6 0x86DD, PTP 0x88F7, ARP 0x0806 -> CPU; LLDP 0x88CC untrapped | Fail/Fail/Fail | 0x8100 originally used but collides with CFG_QINQ.tpid 0x8100 (misparse) -> replaced by 0x88F7 [s:7a12723f]; failure "trapped also forwarded to FDB port" (avv_trap.c:311, run 1955) = ethertype trap on tagged frame also delivered to FDB destination, CS-3612, fix in 723_0_006 per final deck [s:be0a8bd0] [static_sources §7]; ZeBu log "ethertype mismatch got 88f7 expected 86dd" [s:95dc7d36] |
| SWITCH_AVV_063 | switch_trap_mac_rule_capacity | MAC1, MAC2 (FDB entries for both -> port 0) | Pass/Pass/Pass | |
| SWITCH_AVV_064 | switch_trap_llc_rule_capacity | both LLC slots (0xAA/0xAA slot 0, 0x42/0x42 slot 1), expect 2 | Fail/Fail/Fail | TRAP_LLC_2 dead: parser uses only cfg_trap_llc_1_* (722 d74_frame_parser.sv:626-631; 723 786-788); board "Expected 2 Was 1"; CS-3611, fix 723_0_006 [m:trap-llc-2-dead-in-rtl] [c:2a6dd20d]; between 10-22 and 11-23 the test used 1 rule (passed) |
| SWITCH_AVV_065 | switch_trap_vlan_rule_capacity | VID 100 (one VLAN rule per port) | Pass/Pass/Pass | CFG_TRAP_VLAN RAM indexed by ingress channel (`cfg_trap_vlan_rd_addr_i = channel_id`, d74_frame_parser.sv:170/172) -> one VLAN trap per port, not 5 rules [s:7a12723f] |
| SWITCH_AVV_066 | switch_trap_ethertype_miss_forwarding | unconfigured ethertype not trapped | Fail/Fail/Fail | ethertype family (see 062); earlier "Expected 4 Was 5" = stray PC IPv4 broadcast [s:7a12723f] |
| SWITCH_AVV_067 | switch_trap_mac_miss_forwarding | | Pass/Pass/Pass | |
| SWITCH_AVV_068 | switch_trap_llc_miss_forwarding | 0xF0/0xF0 (NetBIOS) not trapped | Pass/Pass/Pass | |
| SWITCH_AVV_069 | switch_trap_vlan_miss_forwarding | | Pass/Pass/Pass | |
| SWITCH_AVV_070 | switch_trap_all_per_port | CFG_TRAP_ALL on test port -> CPU (dst = AVV_CPU_PORT_IDX), one request of all frame types (14, later 13) | Pass/Pass/Pass | |
| SWITCH_AVV_071 | switch_trap_ethertype_rule_remove | FDB -> CPU, rules -> port 0 (expect 0 at CPU), remove rules in loop, expect N at CPU | Fail/Fail/Fail | ethertype family; old 028 "Expected 0 Was 4" unresolved in Oct (trap vs FDB destination exclusivity flip-flopped in analysis: lookup gates FDB dst behind ~out_frm_trapped vs FMR OR `port_ram_out.dst_port | in_dsc_if.dst_port | mirror_port`) [s:7a12723f]; Jira draft 2026-10-25 "FDB lookup consulted when ethertype trap hits on tagged frame?" [hist:2026-10-25 d82d6768] |
| SWITCH_AVV_072 | switch_trap_mac_rule_remove | | Pass/Pass/Pass | |
| SWITCH_AVV_073 | switch_trap_llc_rule_remove | | Pass/Pass/Pass | |
| SWITCH_AVV_074 | switch_trap_vlan_rule_remove | | Pass/Pass/Pass | step 0 disables TRAP_ALL and 5 TRAP_VLAN slots defensively |
| SWITCH_AVV_075 | switch_trap_untagged_aft_untagged_only | VLAN on, AFT untagged-only: MAC/EtherType/LLC trap untagged frames | Pass/Pass/Pass | [c:a7f29814] |
| SWITCH_AVV_076 | switch_trap_untagged_aft_admit_all | | Pass/Pass/Pass | |
| SWITCH_AVV_077 | switch_trap_untagged_vlan_disabled_aft_untagged_only | VLAN off: VLAN rule does not trap | Pass/Pass/Pass | |
| SWITCH_AVV_078 | switch_trap_untagged_vlan_disabled_aft_admit_all | | Pass/Pass/Pass | |
| SWITCH_AVV_079 | switch_trap_multiple_rule_match | one frame matching MAC/ethertype/VLAN rules; steps: TRAP_ALL wins, MAC wins, VLAN wins, ethertype last (order per 723_0_006 doc) | Fail/Fail/Fail | failure at avv_trap.c:992 (run 1955); sheet column J still listed MAC > EtherType > VLAN (mismatch noted 2026-12-10) [s:be0a8bd0] [s:242d1ae1] |
| SWITCH_AVV_080 | switch_trap_llc_tagged | tagged 802.3/LLC frame (VID 100, DSAP/SSAP 0xAA) must be trapped to CPU and 0 on port 0 | Not Run/Fail/Not Run (ZeBu follow-up Fail 0/1) | was reproducer SWITCH_AVV_999 asserting NOT trapped (passed); since 2026-12-04 asserts spec -> fails (run 2102 avv_trap.c:1015 "Expected 1 Was 0"); RTL samples DSAP/SSAP only for untagged frames (`~v_tag_vld_d`, d74_frame_parser.sv:822-823); Jira CS-3673 (final deck: fix 723_0_006); user mail to manager Prasad 2026-11-18 asking if feature is required [s:7a12723f] [s:be0a8bd0] [s:81abe79c] [run:btc805/2102] |
| SWITCH_AVV_998 | switch_trap_ethertype_vlan_priority_bug | ethertype rule -> CPU, VLAN rule -> AVV_TEST_PORT_2; frame matching both goes to VLAN destination; asserts the observed behaviour (0 at CPU) | passes | written 2026-11-02 when the doc said Ethertype > VLAN; 723_0_006 doc fix makes VLAN > EtherType (issue 8 "doc fix") so the "bug" is now documented behaviour; 998 still encodes the old order [s:7a12723f] [s:42991a6a]; runs 1523/1527 showed "header mismatch" lines from PC ARP/mDNS floods and `g_avv_trap_frames[0]` never filled so its CPU assert cannot fail [s:32545721] |
- Other trap facts: ethertype trap ignores DA/flooding; trapped frames arrived VID 0 while forwarded frames had VID 1 (PVID) [s:7a12723f]; tagged LLC: scapy `Ether()` without type defaults 0x9000, 802.3 frames need Dot3 (len < 1536) [s:7a12723f]; trap test descriptions rewritten 2026-10-20 ("trap frames whose ethertype/MAC/LLC/VLAN ID matches the rule correctly") [s:7a12723f]; `~/work/tests/tests_avv/docs/trap_debugging.md` tables (trap priority, AFT rules, offsets, "rules are global") [hist:2026-10-23 56e2ad90]; "ethertype + VLAN trap masks ORed in FMR (OR bug)" was an October hypothesis [hist:2026-10-23 56e2ad90].
- Redundancy 2026-11-17: `switch_trap_destination_port_mask` covered by remove tests and capacity tests; gap = no multi-port mask test (CPU|port) [s:621eb77e].

### 4.8 Related SDMA-side L2 test
- SDMA_AVV_023 sdma_cpu_port_unmarked_fdb_forwarding: when the SDMA port is not marked in CFG_CPU_PORT, an SDMA frame goes through FDB lookup; see 04 [c:4576079d].

## 5. Findings (L2) — final truth, with superseded beliefs
| # | Finding | Release | Evidence type | Status |
|---|---|---|---|---|
| L1 | FDB lookup always reads bank 0 (BANK_B ignored for lookup), insert correct | 722 only | RTL + board 2026-10-19 | fixed in 723; SWITCH_AVV_005 passes on 723_0_005 [m:fdb-722-lookup-ignores-bank-b] |
| L2 | FDB FLUSH clears only the SW-write bank tables, never CAM | 722 + 723 | RTL, test 011 | design behaviour; teardown deletes CAM entries [m:fdb-flush-does-not-clear-cam] |
| L3 | Simple hash bucket = {fid,mac}[7:0] = last MAC octet for both tables; FID ignored for bucket but part of match key | 722, 723 | RTL (`d74_frame_parser.sv:317`, `d74_switch_lookup_engine.sv:324`, `d74_fdb_lookup_engine.sv:414`) | answered 2026-10-20 [s:7a12723f] |
| L4 | htype is a salt, not algorithm; simple bit must match driver build | 723_0_005 | RTL + driver | [s:42991a6a] |
| L5 | CPU ports never generate learning events (`learn_port < P_N_ETH_PORTS`) | 722, 005, 006 | RTL + board | by design; note published on Confluence FDB page 3515221445 v4 [s:13205f4a] |
| L6 | MULTICAST/BROADCAST_TO_CPU deliver only to port 5 (SDMA 1), PORT_MASK ignored | 723_0_005 | RTL + run 982 | CS-3671, fix 723_0_007 (final deck) [m:flood-to-cpu-override-port5] |
| L7 | FLOODING_EN gates broadcast and unknown multicast too | 723_0_005 | RTL | limitation; Jira drafted 2026-12-16, status unclear [s:87ea9e92] |
| L8 | CAN gateway (port 3, p8) accepts every I/G DA by default (multi_broad_cast starts 1, `p8_gw_axis_slv_32bit.sv:429-449`), AXIS routing reset 0 sends it back to the switch, which floods it again (port 0 two copies, port 1 untagged echo) | 723_0_005 | RTL + run 968 + user capture | CS-3678 "SW configuration" (final deck); tests exclude port 3; reproducer 996 [m:can-gateway-echoes-multicast] |
| L9 | TRAP_LLC_2 never traps | 722 + 723_0_004/005 | RTL + board | CS-3611, fix 723_0_006 [m:trap-llc-2-dead-in-rtl] |
| L10 | LLC DSAP/SSAP sampled only on untagged frames | 722, 723_0_005 | RTL + board (080/999) | CS-3673, fix 723_0_006 (deck); earlier labelled "IP limitation" [s:7a12723f] [s:be0a8bd0] |
| L11 | Ethertype trap on a tagged frame also reaches the FDB destination | 723_0_005 | board (062/066/071) | CS-3612 (Waiting for customer on 2026-11-17; deck: fix 723_0_006) [s:621eb77e] |
| L12 | VLAN trap wins over Ethertype trap | 723_0_005 | board (998) | resolved as documentation fix in 723_0_006 (VLAN > EtherType) |
| L13 | Ethertype trap value 0x8100 collides with CFG_QINQ tpid | 722 | board + RTL | workaround 0x88F7 [s:7a12723f] |
| L14 | CFG_TRAP_VLAN RAM indexed by ingress channel: one VLAN trap per port | 722 | RTL | [s:7a12723f] |
| L15 | Frame-parser RAM registers (CFG_VLAN, CFG_TRAP_ALL, CFG_TRAP_VLAN(_DST), CFG_QINQ/CFG_PCP) write-only, read hangs the bus | 722 | RTL (`i6_d74_frame_parser_ip2bus_slv.sv:375-392`) + board | readable (RW) in 723 per register audit [m:reg-audit-723-branch] |
| L16 | Priority-tagged (VID 0) frames keep VID 0, no PVID | 722, 723_0_005 | RTL + board + Comcores | CS-3705 confirmed bug, fix 723_0_007 [s:3e095106] [m:priority-tag-no-pvid] |
| L17 | FMR CONFIG_MODE not set by AVV init | test framework | code | fixed `avv_fmr_init()` [s:7a12723f] |
| L18 | Driver `cco_trap_*_remove()` relies on per-boot bookkeeping | driver | board | worked around [s:7a12723f] |
| L19 | Learning FIFO effective depth 15 entries | 723 | code/KB | macro AVV_LEARN_FIFO_DEPTH; earlier "16" superseded |
| L20 | AVV receive loops: `continue` skipping timeout -> hang (avv_learning.c:92, avv_fdb.c:124 in KT list); ZeBu: `waited_us` accumulates across bursts | test code | runs 1213, ZeBu | suggested fixes, not confirmed applied [s:42991a6a] [s:13205f4a] [s:404818df] |
- Not-L2 but observed in L2 runs: SDMA aligner header-overwrite after queue reset poisoned later FDB tests (run 1212); 8 KB SDMA ingress queue drops bursts on ZeBu (see 04, 08).

## 6. Runs relevant to L2
| Run | Date | Result / significance | Evidence |
|---|---|---|---|
| btc804 5724, 5712 | 2026-11-02 | sheet update source | [hist:2026-11-02 f4cc56d2] |
| 710 | 2026-11-06 | first R-SoC sheet update: 69 tests 0 fail (18 SDMA + 49 switch Not Run->Pass) | [s:621eb77e] |
| 968 | 2026-11-12 | 030/031/032 (then IDs) port 0 "expected 1 was 2" = gateway echo | [s:42991a6a] |
| 981 | 2026-11-12 | halt in 032 on bad stats address | [s:42991a6a] |
| 982 | 2026-11-12 | 8/10 pass; 032/033 fail only on port-5 counter; confirms port-5 override | [s:42991a6a] |
| 1054 | 2026-11-13 | 92 tests 0 failures (74 switch, 18 SDMA); sheet update 23 cells | [s:42991a6a] [s:621eb77e] |
| 1061 | 2026-11-17 | 94 tests 2 failures (032/033 after CPU moved to SDMA 1) | [s:42991a6a] [s:621eb77e] |
| 1201 | 2026-11-19 | 996 fail due to own-SA capture filter | [s:a93c1454] |
| 1212, 1213, 1218, 1220, 1225 | 2026-11-19 | 005/009 corruption, 014 hang, 070 VID mismatch, 099 leftovers from 016; 1225 0 failures | [s:42991a6a] |
| 1523, 1527 | 2026-11-25 | 998 header-mismatch from PC broadcast | [s:32545721] |
| 1845, 1955 | 2026-12-02/03 | 135 tests 11 failures each (trap 5, stats 5, ...) | [s:597de286] [s:be0a8bd0] |
| 2045 | 2026-12-03 | 137 tests 10 failures (trap 062,064,066,071,079; stats 5) | [s:597de286] |
| 2101 | 2026-12-04 | 143 tests 16 failures (027/028 Pass->Fail after SDMA 0) | [s:be0a8bd0] |
| 2102 | 2026-12-04 | 143 tests 17 failures (080 now fails as intended) | [s:be0a8bd0] |
| 2644 / 2659 | 2026-12-30 | 143 / 157 tests; 2659: 17 failures, L2 failures 027, 028, 062, 064, 066, 071, 079, 080 | [s:5ac967d6] |
| ZeBu 2026-12-14 runs 01-13 | 2026-12-14 | fdb 15/19 then 17/19; learning 3/5 then 5/5; vlan_a 13/13, vlan_b 13/13; trap 13/18 | [s:404818df] |
| ZeBu 2026-12-15/16 | 2026-12-15..16 | new: 043, 044 pass; 007, 030, 031, 045, 080 fail; 029 pass | [s:404818df] |

## 7. Documents, sheets and Jiras touching L2
- Test plan sheets: "AVV Switch" in `~/test_plans/BB_AVV_NW.xlsx` (2026-10-19, 19 tests 000-018) [s:7a12723f]; rewritten forwarding/trap descriptions in `~/test_plans/RD_NW_SDK_AVV_Plan.xlsx` (2026-10-20) [s:7a12723f]; "AVV TSN Switch" (sheet27) of `~/test_plans/BB_SDK_AVV.xlsx` (column D from runs 710, 1054, 1061, 2101, 2102; coverage table rows 13-80 rebuilt 2026-12-10 with real status labels: 027/028 Failed, ethertype trap rules Failed, 079 Failed, 080 Failed) [s:242d1ae1]; `~/work/SWITCH_AVV_COVERAGE_README.md` (2026-11-17, 11 feature groups) [s:8972242a].
- Known-issues doc `tests/tests_avv/docs/avv_known_issues_722.md` (issue 5 = priority tag) [m:priority-tag-no-pvid].
- Confluence: FDB Design 3515221445 (learning-on-CPU note v4), VLAN Handling 3515646312 (behaviour tables v4-v6), AVV Findings 3571122483 (in the final-deck numbering of its issue table, issues 3, 4, 5, 6, 8, 9, 10, 12 are L2; page row numbers may differ) [s:13205f4a] [s:3e095106].
- Comcores tickets (L2): CS-3611 LLC rule 2; CS-3612 ethertype trap + FDB; CS-3671 FLOOD_CONTROL to-CPU; CS-3673 tagged LLC; CS-3678 gateway echo; CS-3705 VID 0; drafted: FLOOD_CONTROL flooding_en (12-16), gateway echo (11-23, rewritten at observed-fact level), ethertype-remove/FDB (10-25), FDB bank A/B naming (09-21) [static_sources §7] [s:7a12723f] [s:87ea9e92] [hist:2026-09-21 94931042]. See 09.

## 8. Open items (L2, as of 2026-12-30)
- 027/028 and 079-family failures waiting for 723_0_006/007 bitfiles; retest planned on P-SoC 006 with SW 874_3_008 (Jira drafted 2026-12-11) [s:5c9c9412].
- SWITCH_AVV_042 (and 041) must be rewritten to expect PVID when 723_0_007 is available [s:2c0792e6].
- SWITCH_AVV_998 still encodes the pre-006 priority order; SWITCH_AVV_080 expects trap (fails on 005) [s:42991a6a] [s:be0a8bd0].
- FLOOD_CONTROL flooding_en Jira filing status unknown [s:87ea9e92].
- Receive-loop `continue` timeout fix (avv_learning.c / avv_fdb.c) not confirmed applied [s:13205f4a].
- ZeBu large-burst tests 007, 030, 031, 045 left Fail (PC send faster than ZeBu CPU drains; proposed PC gap 50 ms when ZEBU_ETH_DIR set, not applied) [s:404818df].
- Possible LLC DSAP/SSAP byte swap in extraction unverified [s:7a12723f]; multi-port trap destination mask test idea not implemented [s:621eb77e].
- Sheet stale notes: row 92 note, 079 priority text in column J [s:242d1ae1].
