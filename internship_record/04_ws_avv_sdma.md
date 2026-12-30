# Workstream: SDMA AVV suite (Stream DMA d89, 2026-10-06..2026-12-30)
scope: Design, every test (ID, name, purpose, status per platform), helpers, PC protocol use, queue sizing, memory placement (SRAM/TCM), IRQ, SDMA bugs/RCAs, FRQ runs, ID renumbering history, test-plan sheet "AVV SDMA". Switch-side AVV groups are in 05/06; PC automation, FRQ, ZeBu and benchmarks are detailed in 07; the bug catalogue with all IDs is 08.
see_also: 01_profile_and_context.md, 02_timeline.md, 03_ws_early_phy_register_tests.md, 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 11_code_inventory_git_tests.md, 14_open_items_handover.md, 15_glossary.md

## 0. Quick facts (final state 2026-12-30)

| Item | Value |
|---|---|
| Code | `tests/tests_avv/src/avv_sdma_egress.c` (11 TEST blocks, group `sdma_egress`), `avv_sdma_ingress.c` (14 TEST blocks, group `sdma_ingress`), helpers in `avv_eth_common.c/.h`, constants in `inc/avv_sdma.h` [static §1.6; code check] |
| Runner | `avv_main.c` runs groups sdma_egress, sdma_ingress, fdb, learning, trap, vlan, fmr, statistics, psfp, benchmark; commented out in runners: SDMA_AVV_017 disabled_queue, SDMA_AVV_026 all_ports_simultaneous_tx, both SDMA_AVV_997 reproducers [code check] |
| Test plan | `~/test_plans/BB_SDK_AVV.xlsx` sheet "AVV SDMA" (sheet26.xml): 28 rows SDMA_AVV_000..027; header row 45; columns A ID, B Name, C Pseudo-SoC FPGA, D R-SoC FPGA, E ZeBu, F Silicon, G Setup, H Test Flow, I Validation Criteria, J Notes, K Feature Groups [static §2.1] |
| Dashboard | P-SoC 27 applicable / 21 executed / 20 pass / 1 fail / 6 not run; R-SoC 28 / 26 / 25 / 1 / 0 blocked / 2 not run (exec 92.9 %, pass 96.2 %); ZeBu 28 / 21 / 21 / 0 / 7 not run; Silicon 0 [static §2.1] |
| Final deck numbers | SDMA 28 planned, 27 coded (incl. 000-003 via tests_baremetal), 25 R-SoC pass, 17 ZeBu pass (sheet later showed 21) [static §7] [s:47a8fb3b] |
| Last full FRQ regression | run 2659 (2026-12-30, btc805): 157 tests, 17 failures, none in SDMA groups [s:5ac967d6] |
| PR | #51 `feat/avv_sdma` "test: Add SDMA AVV tests (SDMA_AVV_004–022) with PC-side automation", merged 2026-11-05 (38/40 user commits); SDMA_AVV_021..026 landed via #66 `feat/avv_switch` (merged 2026-12-15) [static §1.2] [s:597de286] |
| Platforms | proFPGA btc804 (P-SoC, 722_0_003 then 723_0_005 bitfile), btc805 R-SoC Bumblebee (`release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx`, 10 MHz, RGMII 100M), ZeBu EP1 (kit `bb_emu_kit_v0758_20261126`) [static §4.1] [s:597de286] |

## 1. Design decisions (2026-10-03..2026-10-17)

- 2026-10-03 (7961ccf5): AVV SDMA tests get a separate ELF and folder, not inside tests_baremetal [hist:2026-10-03].
- 2026-10-06 (648812c1): bare-metal + cco-api (not FreeRTOS; "FreeRTOS without tasks" considered first), Unity, one ELF for all AVV, folder `tests/avv_tests` (renamed `tests/tests_avv` on 2026-10-19, commit `9fc3a95d`), own CMake preset `tests_avv`; minimal SDMA init; start with one egress test; RX by polling first (APLIC interrupt considered) [hist:2026-10-06] [c:9fc3a95d].
- 2026-10-07..08 (a5c5391c): `avv_init()`/`avv_deinit()` in `avv_eth_common.c` (minimal SDMA init, later all IPs); `FIELD_PREP` macros; first test sends one frame; pointers not advancing initially; list of config needed before egress (PHY, GBL, TX/RX MAC, from RTL); `cco_init` usable bare-metal; `avv_switch_bringup_cfg` flooding enable; AXI reset vs core reset; `avv_port_init`, GBL config, `mdio_init/enable`, PHY probe, link status (`cco_phy_get_status_as_str`); `avv_init` once before first test (`g_avv_ccod`); 3 s link wait; static aligned buffer vs `os_dma_alloc_coherent`; queue 8 = port 0 TC 1 needs PCP remap; `sdma_hal_send_frame` iov explained; PTP and clock init added to avv common (47b9a802) [hist:2026-10-07].
- First commits 2026-10-08: `ba29454a` "Add avv initialisation sequence", `9b0c67e6` "Add test (sdma_egress_frame_tx)", `e6b22240` osa_baremetal `os_flush_kernel_vmap_range` / `os_invalidate_kernel_vmap_range` [c:ba29454a] [c:9b0c67e6] [c:e6b22240].
- Test frames: EtherType 0x88B5 (Wireshark showed "Bogus IPv4" with earlier frames), board SA 00:11:11:11:44:55, PC-to-board DA 00:11:22:33:44:55 (`AVV_TEST_MAC`), 4-byte alignment [hist:2026-10-09] [s:7a12723f].
- 2026-10-10 (4a4a7286): plan for PC automation: board runs a shell-like listener, Linux PC sends test name over UART, PC counts captured frames and returns the count. Became `avv_automation.c` + `scripts/test_automation.py` (see 07) [hist:2026-10-10].
- 2026-10-13 (206c622d): cleanup plan — common init from main, common helpers in common.c, macros like `TEST_PORT=1` in `eth_common.h`, regmap includes in .h; use `time_init`, `os_fpga_ioread/write32` instead of `cco_mgmt_write`; egress tests reviewed one by one with "name — Verify ..." descriptions at top [hist:2026-10-13]. Notes-repo memory: draft first, apply on yes, one test at a time, SDMA macros in `avv_sdma.h` [static §3.3].
- 2026-10-14: TEST_FAIL()+TEST_ABORT() standard because Unity is built with `UNITY_EXCLUDE_SETJMP_H` (TEST_ABORT is `return`; failed asserts otherwise continue) (`6cbdca1e`); prints "%d" (later "%u" after 2026-12-14 review) and "%x" only [c:6cbdca1e] [s:95dc7d36] [m:printf-hex-no-0x-prefix].
- 2026-10-28: `os_fpga_ioread32/iowrite32` replaced by `avv_ioread32/avv_iowrite32` in tests_avv [hist:2026-10-28].

## 2. Framework pieces used by SDMA tests

### 2.1 Init (`avv_eth_common.c`, HEAD)

- `avv_init(ccod)`: memset ccod; `base_addr = HW_FPGA_BASE_ADDR`; `sdma_buf` = static 128-byte-aligned `sdma_dma_buf[AVV_CFG_SDMA_DMA_BUF_SIZE]` or `SOC_DTCM_BASE` when `AVV_SDMA_BUF_IN_TCM==1`; `num_ports = P_N_USED_ETH_PORTS`; `cco_hw_reset()`; clear `D74_SWITCH_CORE_GMII_RX_ADDR(i)` for all `P_N_ETH_PORTS` (874_3_007 `cco_hw_reset` leaves GMII RX in reset); `cco_trap_reset`; PHY addresses from `hw_phy_addrs`/`hw_phy_mdio_bus`; `avv_phy_init`; `avv_port_init`; `avv_sdma_init`; `avv_fdb_init`; `cco_stats_init(&g_avv_stats, ccod, txt, 0)` (fixed from an uninitialised/NULL `txt` pointer, commit `aa53c650`) [code check] [s:2c0792e6] [s:bb76c97c].
- `avv_port_init`: for all `P_N_PORTS`: PVID = port index, VLAN filtering on, AFT admit-all, default PCP 0, `CFG_QINQ.tpid = 0x8100`, `CFG_PCP` regen identity 0x76543210, `CFG_FC_PCP2TC` identity 0x76543210 (one traffic queue per PCP; commit `fc5c3795` 2026-10-14), `CFG_ETS_TC2FT` and `CFG_FC_TC2FT` = 0x22222222 (express; 723 reset 0 = preemptable never transmits without Qbu verify), forwarding enabled; CPU-port default PCP once 0xE (= PCP 7 / DEI 0 encoding `pcp<<1|dei`, commit `6cbdca1e`), now commented out [code check] [c:fc5c3795].
- PHY speed handling (2026-12-02, `ffc304f9`/`88d818cb`): check link up per Ethernet port; apply PHY-resolved speed to GBL (`rate_sel`) and FMR `PORT_SPEEDS`; CPU ports keep FMR 1G (reset); FMR speed only gates cut-through [c:ffc304f9] [s:2c0792e6].
- FMR CONFIG_MODE: AVV init originally called only `cco_hw_reset()`, never `cco_hw_init()`, so `D74_FORWARD_MODE_RESOLUTION_CONTROL.CONFIG_MODE` (bit 8) was 0 after a fresh bitstream and nothing was received until an app (1g_switch_freertos) ran once; fixed 2026-10-20 with `avv_fmr_init()` (code-confirmed; board confirmation not shown) [s:7a12723f]. HEAD no longer has `avv_fmr_init`; driver FMR calls (`cco_fmr_control_update` always writes config_mode=1) cover it (inferred, medium confidence) [s:42991a6a].
- `avv_sdma_init`: SDMA instance `CCO_CFG_SDMA_MGMT_INSTANCE_IDX`; `sdma_hal_quiesce()` ("SDMA has no global reset"); for each used Ethernet port x `AVV_SDMA_TCM_N_TCS` TCs: ingress queue at slot offset in RX area, egress queue in TX area; sequence `sdma_hal_enable_queue_config(.., true)` -> `sdma_hal_init_queue(..)` -> `sdma_hal_enable_queue_config(.., false)` -> `sdma_hal_enable_queue_int` (ingress) [code check]. Extended to every used ETH port on 2026-11-13 (`af944c58` "set up SDMA queues for every used ETH port in avv_sdma_init()"); per-test queue setups removed from SDMA 022 and FMR tests then [c:af944c58] [s:42991a6a].
- HAL init order was learned on 2026-08-31 (`sdma_hal_enable_queue_config` -> `sdma_hal_config_queue` -> `sdma_hal_init_queue`) [hist:2026-08-31].

### 2.2 Constants (`inc/avv_sdma.h`, `inc/avv_eth_common.h`, HEAD)

| Macro | Value |
|---|---|
| `AVV_SDMA_MIN_FRAME_LEN` / `TYPICAL` / `MAX` | 64 / 512 / 1518 |
| `AVV_SDMA_TX_TIMEOUT_US`, `AVV_SDMA_RX_TIMEOUT_US`, `AVV_SDMA_HALT_WAIT_US` | 1000 (raised to 1 s for ZeBu runs only, 2026-12-15) |
| `AVV_SDMA_INGRESS_RX_WAIT_US`, `AVV_SDMA_IRQ_POLL_TIMEOUT_US` | 2 s |
| `AVV_SDMA_LONG_DURATION_FRAME_COUNT` | 200 |
| `AVV_SDMA_TX_RX_FRAME_COUNT` | 15 |
| `AVV_SDMA_ALL_PORTS_ROUNDS` | 3 |
| `AVV_SDMA_ALL_PORTS_SLOT` | ALIGN(8 + 512, 8) = 520 |
| `AVV_SDMA_ALL_PORTS_FRAMES` | 16 KiB / 520 - 1 = 30 |
| `AVV_SDMA_INGRESS_DROP_THRESHOLD` | 8 * 1024 |
| `AVV_TEST_PORT_1` / `AVV_TEST_PORT_2` | 1 (PC-facing) / 0 (forwarding sink); introduced 2026-10-24 `de64aba7`, renamed from `AVV_TEST_PORT` 2026-11-02 `cedadfdf` |
| `AVV_CPU_PORT_IDX` | `CCO_MGMT_CPU_PORT` (= `CCO_SDMA_CPU_PORT(CCO_CFG_SDMA_MGMT_INSTANCE_IDX)`, commit `7804af84` 2026-12-09) |
| `AVV_SDMA_Q_INDEX(port, tc)` | `port + tc * P_N_TCS` (queues interleaved by port then TC) |
| `AVV_HW_SDMA_RX_Q_LEN`, `AVV_HW_SDMA_TX_Q_LEN` | `1 << 14` (16 KiB) |
| `AVV_SDMA_BUF_IN_TCM` | default 0; 1 -> `AVV_SDMA_TCM_N_TCS = 1` and buffer at `SOC_DTCM_BASE` |
| `AVV_SDMA_RX_AREA_SIZE` / `TX_AREA_SIZE` | Q_LEN x TCM_N_TCS x `P_N_USED_ETH_PORTS` |
| `AVV_CFG_SDMA_DMA_BUF_SIZE` | RX + TX area = 512 KiB in SRAM mode |

[code check] [c:de64aba7] [c:cedadfdf] [c:7804af84]

### 2.3 Receive helper `avv_sdma_recv_frame(q_index, ctx, cb)`

- Own minimal receive written because the driver `sdma_hal_recv_frames()` writes SW_READ_PTR = start of the last consumed descriptor, so the ingress IRQ never clears (bug, §5.1). Shared version moved to `avv_eth_common` (`aeaf33dc`, 2026-10-14) with `avv_sdma_rx_ctx_t` [c:aeaf33dc] [m:sdma-recv-swreadptr-bug].
- Behaviour (HEAD): walks descriptors while `frame_len_1 != 0 && frame_len_1 == frame_len_2`; returns false only for a corrupt descriptor (`len > max_frame_size`); handles wrap with two iovs; next descriptor at `ALIGN(data_off + len, 8) & q_len_mask`; writes `SW_READ_PTR = last_byte_off >> 3` (end of processed frame, 8-byte units); batches the pointer write every 4 KiB or 15 frames (`086476f5` 2026-10-17 "update SW_READ_PTR periodically while draining") and at the end. It does not wait for frames; callers poll the RX int vector or use fixed waits [code check] [c:086476f5] [s:5f53c067].
- Not updated: `q_desc_offset` (harmless for AVV; one-line addition offered) [s:32545721].
- RX context fields (2026-10-14/15): smac, dmac, tpid, pcp, dei, vid, EtherType, first payload word; MAC printed via `UnityPrintNumberHex` because `%02x` is unsupported (`a168e379`, `32fd51ba`); later `avv_print_mac()`, TEST_LOG_DEBUG (`AVV_PRINT_HDR` macro, 2026-11-05) [c:a168e379] [hist:2026-10-15] [hist:2026-11-05].
- Pointer prediction `avv_sdma_rx_wr_ptr_after_frames()` (`05242d0e` 2026-10-17 "predict ingress HW_WRITE_PTR from next descriptor, stop resetting queues"): HW_WRITE_PTR points to the 8-byte unit holding the last byte written; off-by-one after wrap fixed [c:05242d0e] [hist:2026-10-16].
- `avv_sdma_drain_rx()` added in TEST_SETUP of fdb/learning/trap/vlan as `TEST_ASSERT_EQUAL_UINT32_MESSAGE(0, avv_sdma_drain_rx(), "stale frames in ingress queues")` (ZeBu campaign 2026-12-14..16, commit `16317905`) [s:404818df] [s:845d97e4].

### 2.4 Send helper `avv_sdma_send_and_wait(q_index, num_iov, iov, rd_ptr, wr_ptr)`

- Introduced as `sdma_send_and_wait_for_completion()` in `c7fc3f85` (2026-10-10, with frame-size and wraparound tests; "Fix SDMA queue buffer sizing and queue slot allocation") [c:c7fc3f85].
- `avv_sdma_build_frame(frame, len)` builds the board test frame [code check].

### 2.5 PC protocol as used by SDMA tests (details in 07)

- Egress: board sends test ID, PC replies "capture started"; frames go SDMA -> port -> NIC; `return count,<port>` -> frames captured (`avv_auto_egress_captured_frames(port)`); `end test` [s:47a8fb3b].
- Ingress: test ID -> "ready"; frame request `<port>, <frames>, <size>[, <tc>[, <vid>]]` (`avv_auto_ingress_send_frames(port, count, size, tc)`); `return count` -> frames the PC sent (`avv_auto_ingress_recv_count()`) [s:47a8fb3b] [s:0ce774a4].
- Wire ID regex on PC `TEST_ID_RE = (?:switch_|bench_)?\d{3}`; SDMA IDs travel as bare 3-digit strings ("004", "011", "014", ...) [s:887190fd] [s:7a12723f].
- UART ctrl hooks: `099ab57f` (2026-10-13) added stub `avv_uart_ctrl` (send_test_id / get_rx_count / send_done) to egress tests whose frames reach the wire; removed as no-op stubs in `32fd51ba` (2026-10-15). User's rhetorical test on 10-13: egress_frame_tx did not need it ("you failed") -> memory judge-before-applying-pattern [c:099ab57f] [c:32fd51ba] [m:judge-before-applying-pattern].
- Board hangs forever if the PC listener is not running (no handshake timeout) [s:32545721] [s:0b68ee4a].

## 3. Test catalogue (final IDs)

Status columns from `BB_SDK_AVV.xlsx` Appendix A (C = P-SoC FPGA, D = R-SoC FPGA, E = ZeBu) [static App.A]. "Runner" = active in HEAD runner.

| ID | Name | File | Purpose (final) | C / D / E | Runner | Added (commit) |
|---|---|---|---|---|---|---|
| SDMA_AVV_000 | sdma_reg_reset_default_values | tests_baremetal `test_sdma.c` | register reset values (no AVV TEST) | Pass / Pass / Pass | n/a | `6c86e18f` 2026-07-25 |
| SDMA_AVV_001 | sdma_reg_read_write_access | tests_baremetal `test_sdma.c` | RW register access | Pass / Pass / Pass | n/a | `1b30cf0b` |
| SDMA_AVV_002 | sdma_reg_strobe_bit_self_clear | tests_baremetal | strobe self-clear | Pass / Pass / Pass | n/a | `53cfdb07` |
| SDMA_AVV_003 | sdma_reg_reserved_field_handling | tests_baremetal | reserved fields | Pass / Pass / Pass | n/a | — |
| SDMA_AVV_004 | sdma_egress_frame_tx | avv_sdma_egress.c | one frame per queue transmitted, PC counts it | Pass / Pass / Pass | yes | `9b0c67e6` 2026-10-08 |
| SDMA_AVV_005 | sdma_egress_frame_size_variation | avv_sdma_egress.c | 64 and 1522 (later 64/512/1518) byte frames sent | Pass / Pass / Pass | yes | `c7fc3f85` 2026-10-10 |
| SDMA_AVV_006 | sdma_egress_queue_wraparound | avv_sdma_egress.c | frames spanning ring end; 6 x 1.5 KB in 8 KB ring, slot ALIGN(8+1522,8)=1536, HW_READ_PTR wraps (e.g. 0x1E90 -> 0x490) | Pass / Pass / Pass | yes | `c7fc3f85` |
| SDMA_AVV_007 | sdma_egress_disabled_queue | avv_sdma_egress.c | SW_WRITE_PTR advances, HW_READ_PTR stays while queue disabled; no frame on wire; queue reset after | Pass / Pass / Pass | yes | `76de4dba` 2026-10-10 |
| SDMA_AVV_008 | sdma_halt_q_egress_fault | avv_sdma_egress.c | corrupted descriptor (len_1 != len_2) sets HALT_Q_EGRESS; valid frame behind it not sent; drain before disable | Pass / Pass / Pass | yes | `55afceab` 2026-10-12 |
| SDMA_AVV_009 | sdma_halt_q_egress_fault_recovery | avv_sdma_egress.c | halt, recover, transmission resumes (Comcores procedure) | Not Run / Pass / Pass | yes | `55afceab` |
| SDMA_AVV_010 | sdma_ingress_polling | avv_sdma_ingress.c | one frame per PCP 0..7 on port 1, poll MSIX pending vector until all 8 bits set, drain each queue, pending bit clears; 2 rounds | Not Run / Pass / Pass | yes | `9117b8e1` 2026-10-14 (as interrupt_generation; renamed 2026-11-24) |
| SDMA_AVV_011 | sdma_ingress_interrupt_generation | avv_sdma_ingress.c | real APLIC interrupt: frame in any queue of either test port raises the interrupt exactly once, pending bit names the queue, quiet after drain + re-arm | Pass / Pass / Pass | yes | `b53a2492` 2026-11-24 |
| SDMA_AVV_012 | sdma_ingress_frame_rx | avv_sdma_ingress.c | HW writes frame data, updates queue status and HW_WRITE_PTR (predicted) | Pass / Pass / Pass | yes | `9117b8e1`/`fc5c3795` |
| SDMA_AVV_013 | sdma_ingress_queue_exhaustion | avv_sdma_ingress.c | frames dropped when free space < 8 KiB drop threshold; `frames_to_threshold = (Q_LEN - 8K)/ALIGN(8+1518,8) + 1` | Pass / Pass / Pass | yes | `9117b8e1` |
| SDMA_AVV_014 | sdma_ingress_queue_recovery | avv_sdma_ingress.c | accepting resumes only when free space exceeds the threshold | Fail / Pass / Pass | yes | split from 013 (2026-10-14/15) |
| SDMA_AVV_015 | sdma_ingress_frame_size_variation | avv_sdma_ingress.c | min/typical/max (64/512/1518; 512 added in `aeaf33dc`) | Pass / Pass / Pass | yes | `9117b8e1` |
| SDMA_AVV_016 | sdma_ingress_queue_wraparound | avv_sdma_ingress.c | frames spanning ring end received correctly | Pass / Pass / Pass | yes | `9117b8e1` (batched 10-17) |
| SDMA_AVV_017 | sdma_ingress_disabled_queue | avv_sdma_ingress.c | frames not accepted while ingress queue disabled; re-enable without reset | Not Run / Fail / Not Run | commented | fb6e9314 2026-10-13 |
| SDMA_AVV_018 | sdma_ingress_correct_descriptor | avv_sdma_ingress.c | descriptor frame_len_1 == frame_len_2, per TC on port 1 | Pass / Pass / Pass | yes | fb6e9314 2026-10-13 |
| SDMA_AVV_019 | sdma_self_port_loopback | avv_sdma_egress.c | SDMA egress -> CPU port -> SDMA ingress (CPU port loopback; own 32 KiB `loopback_q_buf`); nothing on Ethernet ports | Pass / Pass / Pass | yes | `f84d3e59` 2026-10-09 (as test_sdma_only_loopback; renamed `0b051f93` 10-13) |
| SDMA_AVV_020 | sdma_cpu_port_misconfiguration_drop | avv_sdma_egress.c | flooding off + CPU port unmarked: no Ethernet port transmits; re-mark CPU port -> frame leaves on port 1 | Pass / Pass / Pass | yes | `a344af37` 2026-10-12 |
| SDMA_AVV_021 | sdma_long_duration_tx | avv_sdma_egress.c | 200 frames x 3 sizes x 8 TCs from port 1 queues, PC count matches | Pass / Pass / Not Run | yes | present by 2026-10-19 (then SDMA_AVV_020); 200-frame long run debugged 2026-10-27 (502b845b); commit not identified |
| SDMA_AVV_022 | sdma_long_duration_rx | avv_sdma_ingress.c | 200 frames per size per TC received with draining, byte count, IRQ clear | Pass / Pass / Not Run | yes | `cdf88a97` 2026-10-27 |
| SDMA_AVV_023 | sdma_cpu_port_unmarked_fdb_forwarding | avv_sdma_egress.c | SDMA port not marked in `d74_frame_parser.CFG_CPU_PORT`: SDMA frame goes through FDB lookup and leaves on the FDB entry port | Pass / Pass / Pass | yes | `4576079d` 2026-10-23 |
| SDMA_AVV_024 | sdma_long_duration_tx_rx | avv_sdma_ingress.c | simultaneous send and receive on every TC of every port, no loss (15 frames per TC) | Not Run / Pass / Not Run | yes | `23bb3a1a` 2026-11-25 |
| SDMA_AVV_025 | sdma_all_ports_simultaneous_rx | avv_sdma_ingress.c | burst on all ports and TCs at once (PC 16 threads), queues drained one after another, 3 rounds | Not Run / Pass / Not Run | yes | `23bb3a1a` |
| SDMA_AVV_026 | sheet: sdma_all_ports_basic_tx_rx; code: sdma_all_ports_simultaneous_tx | avv_sdma_egress.c | fill every egress queue by hand with SW_WRITE_PTR held back, release all at once, 3 rounds, no loss | Not Run / Not Run / Not Run | commented (`ec732ec4`/`a1bcbf8b` 2026-12-03 "Comment out failing(flaky) test") | `23bb3a1a` |
| SDMA_AVV_027 | sdma_bidirectional_loopback | — | planned only | Not Run / Not Run / Not Run | n/a | — |
| SDMA_AVV_997 | sdma_ingress_queue_reset_frame_corruption | avv_sdma_ingress.c | bug reproducer: 32 rounds of `sdma_hal_reset_queue()` + one max-size frame; assert at least one corrupted header (reuses PC "014") | no sheet row | commented (`da6ebc9e` 2026-11-19) | `b2f0a1eb` 2026-11-02; deterministic `c11e3b29` 11-03 |
| SDMA_AVV_997 | sdma_ingress_queue_reset_frame_corruption_eg_2 | avv_sdma_ingress.c | deterministic one-shot: must run first after bitfile load; 61 x 120 B (description says 60) rotate the aligner free pool, reset queue, 1 x 1518 B; assert length 1518 and DA != test MAC | no sheet row | commented | `41a87c8c`/`40cbd07c` 2026-11-18 |

Notes:
- Egress tests 004-009/019-021 have no header description in code; purposes above come from commit messages, step comments and the plan [code check] [static §1.5].
- SDMA_AVV_000-003 rows show Pass but are covered only by generic tests_baremetal tests (`test_sdma_reg_readonly/writeonly/readwrite`) [s:242d1ae1].
- Wire IDs: `fmr_ctf_forwarding_all_tcs` once used "switch_997"; SDMA 997 reproducers use PC handler "013" (2026-11-02) then "014" (after 2026-11-24 renumber) [s:7a12723f] [code check].

## 4. ID and naming history

| Date | Change | Evidence |
|---|---|---|
| 2026-10-08..15 | first names `test_sdma_*` (e.g. `test_sdma_egress_disabled_queue`, `test_sdma_only_loopback` -> `test_sdma_self_port_loopback` on 10-13) | [c:76de4dba] [c:0b051f93] |
| 2026-10-16 | automation test IDs: 015 sdma_ingress_interrupt_generation, 016 ...; "SDMA_AVV_016_sdma_ingress_frame_rx fail Expected 0x41 Was 0x40" (pointer prediction); "SDMA_AVV_017 exhaustion 50 s" | [hist:2026-10-16] |
| 2026-10-19 | names were `SDMA_AVV_009..031_test_...` with collision (both `sdma_self_port_loopback` and `sdma_ingress_correct_descriptor` = 022, PC used "024" workaround); renamed 18 tests to AVV_SDMA_004..021 then prefix SDMA_AVV_ (Claude's blind `sed s/AVV_SDMA_/SDMA_AVV_/g` corrupted macros such as `AVV_SDMA_MIN_FRAME_LEN`, `AVV_SDMA_Q_INDEX`; reverted individually). Result: egress 004-009; ingress 010 interrupt_generation, 011 frame_rx, 012 exhaustion, 013 recovery, 014 size_variation, 015 wraparound, 016 disabled_queue, 017 correct_descriptor; 018 self_port_loopback, 019 misconfiguration_drop, 020 long_duration_tx, 021 long_duration_rx (mapping of 010-016 inferred from the 2026-11-24 renumber, medium confidence) | [s:7a12723f] [s:32545721] |
| 2026-10-19 | `1430e2d8` "Follow proper naming conventions for test_names, with proper ID's"; `f6df8032` proper test_ids | [c:1430e2d8] |
| 2026-10-23 | SDMA_AVV_022_sdma_cpu_port_unmarked_fdb_forwarding added | [c:4576079d] |
| 2026-10-27 | SDMA_AVV_021_sdma_long_duration_rx committed (`cdf88a97`) | [c:cdf88a97] |
| 2026-11-02 | bug-test convention: IDs counted down from 999; SDMA_AVV_997 | [s:7a12723f] |
| 2026-11-24 | renumber to user table 000-027 (avv_sdma_ingress.c 34 edits, avv_sdma_egress.c 13, switch_benchmark.c 1, test_automation.py dispatch 004-023): 011 frame_rx->012, 012 exhaustion->013, 013 recovery->014, 014 size_variation->015, 015 wraparound->016, 016 disabled_queue->017, 017 correct_descriptor->018, 018 self_port_loopback->019, 019 misconfiguration_drop->020, 020 long_duration_tx->021, 021 long_duration_rx->022, 022 cpu_port_unmarked->023; new 011 real-IRQ test; 010 = polling; 024-027 new | [s:32545721] |
| 2026-12-04 | sheet lacked SDMA_AVV_010_sdma_ingress_polling (sheet = code - 1 for 011..025); row inserted at 56, IDs now match code | [s:be0a8bd0] |

Earlier plan variants: BB_AVV_NW.xlsx (2026-10-27) had 52 IDs SDMA_AVV_000.. / SWITCH_AVV_..018 [static §2.2]; on 2026-10-19 seven "Software Tests" were moved from RD_NW_SDK_AVV_Plan.xlsx into `AVV_SDMA.xlsx` as SDMA_AVV_026 sdma_ingress_queue_init, 027 sdma_egress_queue_init, 028 sdma_queue_enable_disable, 029 sdma_queue_reset, 030 sdma_invalid_queue_configuration, 031 sdma_undersize_frame_egress, 032 sdma_oversized_frame_egress (later dropped from the final 28-row sheet) [s:7a12723f].

## 5. SDMA findings, bugs and RCAs

### 5.1 Receive path: driver SW_READ_PTR semantics (722, HW-confirmed 2026-10-13; also in 723 and 007 driver)

- `sdma_hal_recv_frames()` (`cco_sdma_hal.c:505, 595-603`) writes SW_READ_PTR = start of last consumed descriptor (as SDMA manual §4.4 describes); RTL clears MSIX_IRQ_INGRESS only when SW_READ_PTR == HW_WRITE_PTR (`d89_q_state_mem.sv:369-370`); HW_WRITE_PTR = 8-byte unit holding the last byte of the last frame -> with the HAL the ingress IRQ never clears; drop threshold over-counted by one frame [m:sdma-recv-swreadptr-bug].
- Confirmed with `sdma_ingress_drop_on_full_queue` using `avv_sdma_recv_frame()` (end of frame): IRQ cleared; with 8 KiB queues the second unread frame dropped ("2222" never seen, "3333" received after drain) [m:sdma-recv-swreadptr-bug].
- Found in b03eab92 (2026-10-12..13); IRQ set/clear text corrected 2026-10-19 (36a1ef5d); 1g_switch app uses a shadow copy; `sdma_hal_recv` never sets equal (64777f15, 2026-10-18) [hist:2026-10-12] [hist:2026-10-18].
- Ingress IRQ clear needs HW_WRITE_PTR == SW_READ_PTR also on 723_0_005 (2026-11-05); Jira drafted 2026-11-06 (`jira.md`), also present in 007 driver [hist:2026-11-05..06]. Comcores ticket CS-3654 "SDMA ingress MSI-X IRQ bit never clears, sdma_hal_recv_frames() doesn't bring SW_READ_PTR to HW_WRITE_PTR" (In Progress as of 2026-11-17) [s:621eb77e] [s:7a12723f].

### 5.2 Disabled (not-ready) ingress queue parks the frame (722) -> dropped in 723

- RTL 722 (2026-10-15): with Q_READY_INGRESS=0 the frame is still accepted (tready lacks q_ready); no not-ready drop in 722 (`d89_ingress_datapath.sv:98/111/115` only drop threshold; 723 adds `~q_ready` at :101); request parks in 16-deep FIFO; q-state RAM reads gated by q_ready (`d89_q_state_ro_mem_arb.sv:32`, `d89_q_state_ingress_hw_wr_arb.sv:36`); on re-enable frame published (HW_WRITE_PTR 0 -> 0x8 within 1 ms). Inferred: all ingress queues stall, reset doesn't flush, up to ~16 frames held; `q_in_use_ingress` register in the manual exists in neither release [m:sdma-722-notready-queue-holds-frame].
- Documented in `~/Notes/SDMA.md` (Issue1, 2026-10-19) and `tests/tests_avv/docs/avv_known_issues` (2026-10-23..25) and Confluence AVV Findings page 3571122483 issue 1; final deck: "fixed 723_0_005" [static §5] [hist:2026-10-23] [static §7].
- Test SDMA_AVV_017 (then 016) failing; PR text 2026-10-26 said "expected to pass on 723_0_005"; R-SoC sheet still Fail; runner line commented on 2026-11-19 because the test resets the ingress queue, which triggers §5.4 corruption in later tests [hist:2026-10-26] [c:da6ebc9e] [static App.A].

### 5.3 8 KiB ingress drop threshold (IP limitation)

- 2026-10-16: drop threshold 8192 observed with a 16384-byte queue (`left_bytes = 7216`); queues raised to 16 KiB [hist:2026-10-16].
- RTL: `P_IGR_DROP_THRESHOLD = 1024` words (8 KiB), hard-coded in 723_0_005 `hdl/ip/cco/d00089_stream_dma/ip/cco/grm/sv/d89_stream_dma_param_pkg.sv:42`; register 0x940 (reset 0x400) in 723_0_006; free = q_size - (hw_wr - sw_rd) (`d89_q_state_mem.sv:562-576`); drop when free < 1024 words; silent drop at first beat (`d89_ingress_datapath.sv:108,127`); no drop counter or IRQ in 005 [m:sdma-ingress-queue-must-exceed-8k] [s:404818df].
- Rule: ingress queue must be > 8 KiB + one max frame; use 16 KiB (`1<<14`). With an 8 KiB queue the queue only accepts into an empty queue; bursts lose all frames after the first. Re-discovered on ZeBu 2026-12-14 when the user's working tree had `AVV_HW_SDMA_RX_Q_LEN (1 << 13)`; fixed via 16 KiB + ZeBu-only 1 MB image with `.zebu_sram1` marker at 0x100F0000 [m:sdma-ingress-queue-must-exceed-8k] [s:404818df].
- Confluence AVV Findings issue 2; final deck: "IP limitation"; "Functionality gaps: no ingress-overflow drop indication" [static §4.2] [static §7].
- Tests SDMA_AVV_013/014 encode the threshold via `AVV_SDMA_INGRESS_DROP_THRESHOLD` [code check].
- Earlier (Sep) Comcores question: ingress overflow — discard or overwrite, no error register (CS-3581) [hist:2026-09-16].

### 5.4 First frame after a queue reset gets its header overwritten (aligner static-block alias; CS-3647; fixed in 723_0_006)

- First observation 2026-10-16: "first-frame-all-zeros" RCA started (uncached memory suspected) [hist:2026-10-16]. Superseded description: KB (`05_known_hw_issues.md`) and some notes say "header overwritten with zeros"; the board-confirmed signature (2026-10-17) is that the header (desc+8..+127) is a later 128-byte chunk of the same frame [m:sdma-722-queue-reset-static-block-alias].
- Mechanism (RTL, 722 and 723_0_005): HAL writes HW_WRITE_PTR while Q_READY=0 -> single_queue_reset (`d89_q_state_ingress_hw_wr_arb.sv:40`) clears only `queue_accessed[q]` (`d89_128byte_aligner.sv:295-297`); next SOF reuses static block q<<4 already freed into the free-pointer FIFO (aligner:363-368; `d89_mm_reader.sv:188-193`); `d89_free_pointer_buffer.sv` has no duplicate check. Proof: PC pads `i & 0xFF`; frame-1 header of 017 tc5 = DA 67:68:69:6A:6B:6C ... EtherType 0x7374 payload 0x75767778 (frame byte 896). Deterministic per runner order (017 tc0/tc2/tc5). Explains `if(tc == 6) continue;` in commit 91c05d5 [m:sdma-722-queue-reset-static-block-alias].
- `sdma_hal_reset_queue` does not zero pointers (2026-10-16/17); "aligner story" in `~/Notes/SDMA.md` Issue2 [hist:2026-10-16..17].
- Refined pool model (2026-11-17, 854803da): 11-bit pointer, block = 16 words -> IDs 0..127; `C_N_POINTERS = 2**(P_IGR_PTR_WIDTH-4)-1 = 127`; blocks 0..63 = static per-queue start blocks (q_sel<<4 when `queue_accessed[q]==0`); free pool init from P_N_QS+2 = 66 to 126 -> 61 entries; blocks 64, 65, 127 never used; 120 B frame + 8 B descriptor = one block; 128 B frame spills one word. Python bookkeeping model built. User's sequence (reprogram, 60 x 120 B, reset, 1 x 1518 B: 191 words pops blocks 126, 1, 66..74) -> second spill overwrites own header [s:854803da].
- "32 rounds" calculation (2026-11-03, session 1ffdbcc7): one reset gives ~1-in-20 chance; each reset + multi-block frame adds a duplicate; ~30 copies fill half ring -> near-certain collision [s:621eb77e].
- Reproducers: SDMA_AVV_997 (300 x 512 B control, `sdma_hal_reset_queue()`, 300 again; later 500/1000 frames + global sequence counter; then 32 rounds) `b2f0a1eb` (11-02), `c11e3b29` (11-03, deterministic); `_eg_2` `41a87c8c` (11-18) [c:b2f0a1eb] [c:c11e3b29] [c:41a87c8c] [hist:2026-11-02].
- Cross-test effect: FRQ run 1212 (2026-11-19) SWITCH_AVV_005 failed "frame 1: sequence number 31355 out of range" (31355 = 0x7A7B = pad bytes 142/143) because earlier ingress tests reset queues; run 1213 hang in SWITCH_AVV_014 (`continue` in receive loop skips timeout when IRQ set but no consumable descriptor). Fix: `da6ebc9e` "Comment out tests with the bugs" (SDMA_AVV_016 disabled queue + both 997) [s:42991a6a] [c:da6ebc9e].
- Board run of `_eg_2`: never validated (runs 1093-1106 silent because CMake cache had `CONFIG_PLATFORM=ravendrive`; then btc805 PHY probe -5 / RX dead; runs 1135, 1142 "Expected 60 Was 0") [s:854803da] [m:check-cmake-platform-before-frq].
- Comcores: CS-3647 "SDMA ingress frame content corrupted after ingress queue reset" (comment with deterministic steps: notes "reprogramming bitstream mandatory; switching path not involved"). Comcores (Carlo, 2026-11-18) could not reproduce on ZCU102 with current RTL + SW 008 (300 x 512 B, 50 resets, 15,693 frames; 200 resets at line rate) and asked to use `cco_api_dma_reset_queue()` (takes lock vs RX path) instead of `sdma_hal_reset_queue()`; Adarsh replied to retest after integration and asked them to repeat on 723_0_005. Write-ups for Comcores (Christopher, 2026-11-11): corruption seen on ingress queues, no halted queues, middle of 300 frames. Later Carlo replied on the Findings page: reproduced on 005, fixed in 006 [s:854803da] [hist:2026-11-11] [s:13205f4a].
- 723_0_006 RTL diff (2026-11-19): on single-queue reset 006 no longer clears `queue_accessed`; sets a per-queue `queue_rebase` flag, keeps stored end pointer; next SOF continues in kept end block at word 0 -> static block never reused, no duplicate pool entry. Release note doesn't list CS-3647. Conclusion: fixed in 006; 997 assertions would fail on 006 -> invert/annotate [s:854803da].
- Final deck: issue 7 "ingress header corrupted after queue reset — fixed 723_0_006 CS-3647"; Confluence Findings page earlier listed #7 "723_0_005 not yet reported" [static §7] [static §4.2].
- Recommendation never raised: `sdma_hal_reset_queue` clears Q_READY before drain [s:13205f4a].

### 5.5 Ingress interrupt is a 1-clock pulse (HW-confirmed 2026-11-24)

- RTL 723_0_005 `d89_q_state_mem.sv:481`: `assign ingress_interrupt_o = hw_write_ptr_init_done_i & (~delayed_hw_write_pointer_ack & hw_write_ptr_if.wr_ack);` -> one clock per HW_WRITE_PTR write, any queue, not gated by `msix_irq_enable_ingress`; routed at `c23_1g_tsn_switch_subsystem.sv:642` (`sdma_irq_ingress_o[i]`); MSIX pending bits (`d89_q_state_mem.sv:536`) are separate latched state; egress line same pattern on hw_read_ptr [s:32545721] [m:sdma-ingress-irq-is-pulse].
- RavenDrive `irq_map.h` sets APLIC sources 600/601 (logical 609/610 = `IRQ_APLIC_ETH_SS_INGRESS_INTERRUPT_O_0/_1`) to LEVEL_RISING -> ISR never runs (runs 1449/1450 timeout at line 253; run 1459 with edge lines commented still no ISR). Fix in the test only (user: don't change hal.c): `PlatformIRQ_SetAplicSourceMode(..., APLIC_SRC_MODE_EDGE_RISING)` after `board_hal_sdma_rx_irq_init()` and after every re-enable (`aplic_path_register` reapplies the map's LEVEL mode); drain queues before re-arm; `tests/tests_avv/CMakeLists.txt` links `RavenDrive::platform_irq` [s:32545721].
- Claude had first claimed the wire is level ("stays high until SW_READ_PTR catches up"); corrected by RTL [s:32545721].
- Run 1461: ISR worked; failure "Expected 0x200 Was 0x2" because the PC "010"/"011" handler sent frame n with TC n ignoring the request TC; handler fixed [s:32545721].
- Also: `%lu` on uint64_t prints wrong on rv32 ilp32 (register-pair ABI) -> `%llx` [s:32545721] [s:42991a6a].
- Related platform facts: all 11 SDMA instances feed one `axi_intc_0` -> one GIC SPI on the Zynq reference; `lwip_glue.h:16` hard-defines `CCO_ETH_RX_USE_INTERRUPT 0u` (polling) overriding the .c default; HAL ISR cannot tell the SDMA instance; `irq_map.h` defaults and `lwip_glue` path still LEVEL (open) [s:32545721] [s:13205f4a].
- Used in the final deck and end-term report case study ("missing receive interrupt") and resume bullets [static §7] [s:31342f03].

### 5.6 Register access hazards

- SW_READ_PTR (and SW_WRITE_PTR, queue base/size) are write-only; reading them jams the SDMA register port (board hang "Interrupt occurred!" in ZeBu dbg1 2026-12-14); recovery needs ETH_SS reset at FRQ run start (NETWORK_HARDWARE.md §6) [m:sdma-ingress-queue-must-exceed-8k] [s:404818df] [s:597de286].
- User's bad HW_WRITE_PTR read `(uint32_t *)base + 0x100` = base+0x400 = SW_WRITE_PTR[0]; correct `(uint8_t *)base + D89_STREAM_DMA_CORE_HW_WRITE_PTR_ADDR(q_index)` (HW_WRITE_PTR base 0x100, 64 entries; SW_READ_PTR base 0x0; INGRESS_BASE_ADDR 0x200; D89 RANGE 0x938; values in 8-byte units) [s:597de286].
- Early: SW_WRITE_PTR suspected write-only although doc says RW (2026-07-25); HW_*_PTR documented RO but driver writes them; 723 re-audit shows hw_write_ptr/hw_read_ptr RW [hist:2026-07-25] [hist:2026-08-25] [m:reg-audit-723-branch].
- 2026-09-01..02: FreeRTOS test trapped when reading HW write pointer of queue 1 (see 03 §7).

### 5.7 Egress halt (HALT_Q_EGRESS) and recovery

- HALT_Q_EGRESS bit set when SDMA rejects a descriptor (frame_len_1 != frame_len_2, or frame not fitting the read request; HAL doc `cco_sdma_hal.h:508`); SDMA_AVV_008 triggers it deliberately [s:597de286].
- 2026-09-16 Comcores Jira questions on HALT_Q_EGRESS trigger conditions / no API to detect and clear (CS-3581) [hist:2026-09-16]. 2026-10-02/08: HALT egress recovery procedure searched in code, doxygen, 723 and 722 manuals [hist:2026-10-02].
- Recovery procedure from Comcores (2026-11-05): detect, stop producing, wait `in_flight == sw_write`, guard, ...; applied to SDMA_AVV_008/009 in `001693ee` "Enable dual port operation ... sdma 008/009: wait for the halted queue to drain before reset, following the reset procedure told by comcores" [hist:2026-11-05] [c:001693ee].
- `85ab2a75` (2026-11-02) "Re-enable SWITCH_AVV_005 and SDMA_AVV_009 - Both tests are fixed and verified on TSN release 723_0_005" [c:85ab2a75]. `0121f106` (2026-11-02) removed redundant SDMA_AVV_008/009/019 egress halt checks from the unified PC script [c:0121f106].
- FRQ btc804 runs 6130, 6161 (2026-11-03..06): port 0 vs port 1, queue 8 vs 16 halt behaviour [hist:2026-11-03].

### 5.8 Egress scheduling and the SDMA_AVV_026 halt (open, suspected RTL)

- RTL 723_0_005 (2026-11-24): single egress scheduler, 64-deep request FIFO, single AXI read path, single AXIS output; scans 64-bit not-empty vector in windows of 8 queues (window = one TC across ports), picks highest set index (port 1 before port 0); whole backlog of a queue issued as one service command; 2 KB reorder buffer; frames leave in queue order; only the two SDMA instances are truly parallel [s:0ce774a4].
- SDMA_AVV_026 history: user rejected first draft (queue-config hold, `sdma_hal_send_frame`); final design: manual memcpy of 8-byte descriptor (len 512/512) + data with wrap handling, zero terminator, hold SW_WRITE_PTR, release all 16 queues back-to-back; HAL shadow `q_offset/q_desc_offset/q_desc` resync; HW_READ_PTR free-space wait before each memcpy (`free = (rd - off - 1) & mask`, need slot + 8) [s:32545721].
- Runs and observations:
  - 1468: "Expected 720 Was 240" — step 3 HAL shadow advance commented in working tree; port 0 lost ~100 of 240 [s:0ce774a4].
  - 1502/1503: losses traced to PC AF_PACKET buffer; PC capture socket set to 16 MB `SO_RCVBUFFORCE` (fallback 33 on Python 3.12; later SO_RCVBUF on ZeBu) -> 1510-1512 standalone 720/720 pass [s:32545721].
  - 1523, 1542, 1548: fails only after other tests (e.g. 004): "round 2 port 0 tc 0 (q 0): no room, sw_wr 0x3BE8 hw_rd 0x3D60 in_flight 0x39E0 halt 0x1"; Claude's terminator-race theory disproved by run 1548 ("see i was right"); user hypothesis: non-128-B-aligned start offsets (0x90 after test 004) trigger it [s:32545721].
  - 1889-1934 (2026-12-03): test bugs fixed (wait loop used 1 ms timeout but compared 2 s, overwriting unsent frames; `tc < 1` debug edits; uint8_t reverse loop infinite; `%lx` on uint64 halt vector; avv_init PHY/port init commented out in 1909); with timeouts fixed, run 1922 shows q1 halted with intact ring; runs 1926-1934 deterministic: q0 sends 5 frames / 1704 B on port 0 (= 13 x 128 B read bursts, wrong sizes) while HW_READ_PTR advances over the whole ring; port 5 enqueued 37 = 2 (004) + 30 (q1) + 5 (q0); cache ruled out (pmacfg0 = 0x202 uncached, `SOC_SRAM0_CACHEABLE=0`); WRED not configured; frame buffer 1024 x 64 B = 64 KB [s:597de286].
  - Conclusion: probable SDMA RTL bug when a second egress queue is released while another is still sending; mechanism suspected in `d89_desc_tracker.sv` (descriptor checked only where `q_id_cnt[q] == block_cnt_w[3:0]`; `extra_blocks` latched only when idle). Not filed with Comcores; test commented out (`ec732ec4`) [s:597de286] [s:13205f4a]. Medium-high confidence it is SDMA behaviour; mechanism unproven.

### 5.9 Two SDMA instances, CPU port selection and side effects

- 723 build: ports 0-2 Ethernet, 3 CAN gateway, 4 = SDMA 0, 5 = SDMA 1; `P_N_SDMAS=2`; per-instance stride `STUBD89_SDMA_STRIDE 0x938`; per-instance MSIX_IRQ_ENABLE_EGRESS 0x918 / INGRESS 0x920 [s:81abe79c] [s:bb76c97c].
- Manual contradiction: 874-00028 rev 1.09 Table 2-3 says P_N_CPU_PORTS "Only 1 supported" while delivered config has 3; Jira "Clarification on the purpose and usage model of the two SDMA instances (switch ports 4 and 5)" drafted 2026-11-17 (5 questions) [s:81abe79c].
- Instance changes: 2026-11-11 run 712 — only CPU macro changed to instance 1 -> all egress tests 0 frames (must change both `AVV_CPU_PORT_IDX` and `CCO_CFG_SDMA_MGMT_INSTANCE_IDX`); `d4058ec2` (2026-11-18) "run tests_avv on SDMA instance 1 (switch port 5)"; `dfdbb4d8` (2026-12-04) "Change SDMA instance from 1 to 0"; `7804af84` (12-09) derive CPU port from the config. With instance 0, the to-CPU override (SWITCH_AVV_027/028) and PORT_STATE CPU exemption (SWITCH_AVV_087) fail because RTL hard-wires `P_N_PORTS-1` (port 5); see 05/06 and 08 [s:42991a6a] [c:d4058ec2] [c:dfdbb4d8] [s:be0a8bd0].
- CPU-port statistics count every SDMA frame as unicast (mcast/bcast counters never increment on ports 3-5), CPU-port byte counts exclude FCS, untagged SDMA frames gain the CPU-port PVID tag on egress (+4 bytes) — details in 06 [s:bb76c97c].
- Senior's DV test `ethss_sdma_fabric_loopback` ("send on SDMA0 queue 0 reaches SDMA1") compared with SDMA_AVV_022/023 (722 has one SDMA); md doc written 2026-10-28; Confluence Findings page v4 includes the comparison [hist:2026-10-13] [hist:2026-10-28] [static §4.2].

### 5.10 Smaller SDMA facts

- Queue index to port/TC: queue 0 -> port 0 TC0, queue 8 -> port 0 TC1 (interleaved); documented on Confluence "List of things that could only be understood from Comcores RTL" [hist:2026-09-29] [hist:2026-10-07].
- With PCP2TC at reset all frames landed on queue 1 (2026-10-14); Wireshark showed PCP 3 for PCP 7 frames because `vlan_default_pcp = 0xE` encodes pcp<<1|DEI [hist:2026-10-14].
- Descriptors 8-byte aligned (`DEF_FRAME_DESCRIPTOR_ALIGNMENT 8`, `cco_sdma_hal.h:45`); only queue base 128-byte aligned (`DEF_QUEUE_BASE_ALIGNMENT`); 128 B = internal `d89_128byte_aligner` block; `p_limit` uses max frame rounded to 128 [s:42991a6a].
- Fill level formula `level = ((SW_write_ptr – HW_read_ptr) << 3) & (queue_size – 1)` [hist:2026-09-25]; suspected wrap-around bug in driver overflow check `p_bytes = (hw_offset - sw_offset) & q_len_mask` (2026-09-16, not confirmed) [hist:2026-09-16].
- `free_bytes = (rd_off - off - 1) & q_len_mask` (the -1 keeps full != empty); `to_end = (q_end - q_base) - data_off` (bytes to physical wrap) [s:597de286].
- Interrupts after changing `AVV_HW_SDMA_RX_Q_LEN` / `AVV_CFG_SDMA_DMA_BUF_SIZE` ((1<<7) vs (1<<14) * P_N_USED_ETH_PORTS * 2 * P_N_TCS) — user found it himself (2026-10-09); 60-byte frames allowed; SDMA-to-SDMA frame not received, HW_WR=0x11 after two frames; trap at `lhu a5,0(s3)` PC 0x60000ea6 (2026-10-09) [hist:2026-10-09].
- SDMA has no length check in the switch; driver `sdma_hal_send_frame` rejects > queue max_frame_size (`DEF_MAX_ETH_FRAME_SIZE` -> 1538 B); 60 B SDMA frame -> valid 64 B on wire, 40 B -> 44 B runt [s:bb76c97c].
- Old vs new release switch-core addresses differ (2026-10-15); SDMA base 0xac0000 [hist:2026-10-15] [hist:2026-10-05].

## 6. Queue sizes and memory placement

| Date | State | Evidence |
|---|---|---|
| 2026-07-28 (register tests) | `SDMA_QUEUE_SIZE_BYTES` 8 KB | [hist:2026-07-28] |
| 2026-10-10 | egress wraparound test assumed 8 KB queue | [hist:2026-10-09] |
| 2026-10-16 | 16 KiB queues after 8 KiB drop threshold found | [hist:2026-10-16] |
| 2026-11-13 | queues for both used ports x 8 TCs; DMA buffer 128 KB -> 256 KB at 0x10034300 in 1 MB SRAM | [s:42991a6a] |
| 2026-11-17 | RX/TX 16K x 8 TCs x 2 ports = 256K each, `sdma_dma_buf` 512K; image 726-733 KB of 1 MB SRAM (`__sram_length` 1 MB) | [s:854803da] |
| 2026-11-20 | Bumblebee DTCM/UTCM experiment: ingress in DTCM, egress in UTCM (256 KiB each), `SOC_DTCM_BASE = SOC_CORVI_BASE + 0x100000`, `SOC_UTCM_BASE = +0x200000`, `SOC_CORVI_BASE = 0x02000000`; edited `bb_soc.h` and `avv_eth_common.c`, built (not committed in that form) | [s:82684f90] |
| 2026-11-18..20 | SRAM cacheable build (`BB_SOC_SRAM0_CACHEABLE`) hung at UART1 handshake (runs 1325-1328); uncached build fine (1329) | [s:82684f90] |
| 2026-12-11 / 12-15 | ZeBu 512 KB SRAM_0 limit: 8 KB queues fit but hit the drop threshold; 16 KB need 1 MB image + `.zebu_sram1` marker; final: SRAM_0-only documented as limitation | [s:95dc7d36] [s:404818df] [s:845d97e4] |
| 2026-12-29 | `70300058` `AVV_SDMA_BUF_IN_TCM==1`: one TC per port in DTCM (64 KiB), SRAM cached; precedent `apps/sdma_tcm_queues` on dev (raw physical pointers, `SOC_TCM_SIZE 0x40000`); egress offset overflow bug caught in review | [c:70300058] [s:a393efbf] |
| 2026-12-29 | `aa1c589a` three ELFs: `tests_avv_all` (SRAM, uncached, all groups), `tests_avv_bench_sram` (SRAM, uncached, benchmark only), `tests_avv_bench_tcm` (DTCM, SRAM cacheable, benchmark only); `soc_cacheable` clone of soc.c; sizes all 855,100 B (81.55 %), bench_sram 855,116, bench_tcm 330,700 (31.5 %) | [c:aa1c589a] [s:5e6a71a7] |
| 2026-12-30 | full suite + PSFP: 967,288 B of 1 MB (92.25 %); breakdown `sdma_dma_buf` 512 KB, `g_avv_ccod` 147 KB, `.text` 139 KB, `loopback_q_buf` 32 KB (avv_sdma_egress.c:447), `gw_rxq_buf` 16 KB | [s:ed329670] |

## 7. SDMA throughput (summary; full detail in 07)

- RX bench `bench_001_rx_throughput_sweep` (pktgen at 1..100 Mbit/s x sizes 64..1518), TX bench `bench_002_tx_throughput_sweep` (header-only SDMA stream, PC tshark) in `switch_benchmark.c` [static §1.6].
- Run 1408 (2026-11-23, 8 MHz core): RX saturates at ~52,263 frames / 5 s (~10.4 kpps); 64 B 5.35, 128 B 10.70, 256 B 21.40, 512 B 42.81, 1024 B 85.62, 1518 B 97.53 Mbit/s [static §6] [s:42991a6a].
- rx_throughput first test: 76,035 frames, 78,163,980 bytes in 10 s = 62.5 Mbit/s; `mcycle` reads 0 on this RV32 core [s:42991a6a].
- 10 MHz R-SoC, SRAM uncached (run 2577/2584, 2026-12-28): RX 64 B 3.49 ... 1518 B 82.21 Mbit/s (~6.8k fps ceiling; earlier 85.40; 98.71 in run 1950 not reproducible); TX ~1,118 fps regardless of size (port 1: 64 B 0.57 ... 1518 B 13.44 Mbit/s) [s:0054ba76].
- DTCM queues + cached SRAM (run 2610): 64 B RX 36.29 Mbit/s (vs 3.49), TX ~8-14x higher; Confluence "Comcores TSN Switch Performance Benchmarks" page 3678602812 v5 [s:a393efbf].
- TX per-frame overhead ~810 us vs RX ~100 us noted (2026-11-25) [s:32545721].

## 8. FRQ runs touching SDMA tests (selection)

| Run | Date | Result | Evidence |
|---|---|---|---|
| btc804 5724, 5712 | ~2026-11-02 | used for first Excel update | [hist:2026-11-02] |
| btc805 710 | 2026-11-06 | first R-SoC sheet update: 69 tests 0 fail (18 SDMA Pass) | [s:621eb77e] |
| 1054 | 2026-11-13 | 92 tests 0 failures (18 SDMA: 004-015, 017-022 old numbering) | [s:42991a6a] |
| 1093-1106 | 2026-11-17 | silent board (stale `CONFIG_PLATFORM=ravendrive`), then PHY probe -5 | [s:854803da] |
| 1135, 1142 | 2026-11-18 | eg_2 "Expected 60 Was 0" | [s:854803da] |
| 1212, 1213 | 2026-11-19 | cross-test corruption from queue resets; hang | [s:42991a6a] |
| 1449, 1450, 1459, 1461 | 2026-11-24 | SDMA_AVV_011 IRQ RCA, pass with EDGE_RISING | [s:32545721] |
| 1468, 1502-1548 | 2026-11-24..25 | SDMA_AVV_026 debug | [s:32545721] [s:0ce774a4] |
| 1713 | 2026-12-01 | 10M: SDMA_AVV_004 egress pass, 012 fails (RX dead at 10M) | [s:8359bddf] |
| 1889-1934 | 2026-12-03 | SDMA_AVV_026 deep debug | [s:597de286] |
| 2101 | 2026-12-04 | 143 tests 16 failures; SDMA_AVV_013 recovery Fail->Pass, 023/024 Not Run->Pass | [s:be0a8bd0] |
| 2659 | 2026-12-30 | 157 tests 17 failures, all SDMA pass | [s:5ac967d6] |

## 9. ZeBu (SDMA part)

- First ZeBu AVV result 2026-12-10: "2 Tests 0 Failures" (sdma_egress + sdma_ingress 012 subset) [s:95dc7d36].
- 2026-12-11 logs: SDMA_AVV_012, 015, 018, 020, 023 Pass written to column E [s:5c9c9412].
- 2026-12-15 run 04 sdma: 17/17 Pass (004-016, 018, 019, 020, 023) after timing changes (TX/RX/HALT timeouts 1 ms -> 1 s; settle before PC capture count 1 s in 004/005/009 and 6 s in 006; 1 s after ISR poll in 011; before drop check 013/014; AXI wait 10 -> 1000 us in 008/009; diff `~/zebu_logs/2026-12-15/sel/sdma_timing.diff`); 268M clocks [s:404818df].
- Final sheet column E: 21 Pass, 7 Not Run (017, 021, 022, 024-027) [static §2.1].

## 10. Confluence / Jira artefacts for SDMA

- Confluence SDMA design page 3523215739 (from `~/Notes/SDMA.md`) [static §5].
- Confluence AVV Findings page 3571122483 (created 2026-11-02, "AVV Findings Facts and Issues Identified During Testing 722_0_003 Release", later "BB1.0 TSN Switch Subsystem IPs AVV Findings ..."): SDMA issues 1 (disabled queue parks frame), 2 (8 KB free space), 7 (reset corruption); DV-test comparison [hist:2026-11-02] [static §4.2].
- Comcores tickets: CS-3581 (halt/overflow), CS-3647 (reset corruption), CS-3654 (IRQ/SW_READ_PTR); two-SDMA purpose draft; sdma_ingress_queue_reset_frame_corruption write-up (300 frames x 512 B; descriptor length correct but content lost) [s:621eb77e] [hist:2026-11-02].
- SDMA AVV Jira/PR text: PR title/description for SDMA AVV suite noted `SDMA_AVV_016_sdma_ingress_disabled_queue` failing, expected to pass on 723_0_005 (2026-10-26/27) [hist:2026-10-26].

## 11. Open items (SDMA)

- SDMA_AVV_026 multi-queue egress halt: root cause and Comcores ticket pending; IN_FLIGHT_HW_READ_PTR check and "wait q1 drain before q0 release" confirming run proposed [s:597de286].
- SDMA_AVV_017 disabled queue: Fail on R-SoC; runner commented [static App.A].
- SDMA_AVV_997 reproducers: invert/annotate for 723_0_006; retest with SW 008 and `cco_api_dma_reset_queue()` [s:854803da].
- Platform IRQ: `irq_map.h` ETH_SS ingress sources should be EDGE_RISING; `lwip_glue` same; only fixed inside SDMA_AVV_011 [s:32545721].
- SDMA_AVV_027 bidirectional_loopback not implemented; SDMA_AVV_026 sheet name differs from code [s:242d1ae1].
- Queue size vs SRAM budget (16 KiB needed, 512 KB SRAM_0 limit on ZeBu; 1 MB on FPGA) [s:845d97e4].
- Board-side receive loops with `continue` can hang when the IRQ bit is set but no consumable descriptor (avv_learning.c:92 / avv_fdb.c:124) [s:13205f4a].
- See 14_open_items_handover.md.
