# STATIC (NON-CHAT) SOURCES — Adarsh Kumar Malviya internship record

Extracted 2026-12-30 from: git repo `~/work`, Claude memory dirs, knowledge bases (`~/claude`, `~/claude_adarsh`), `~/Notes`, `~/docs`, `~/some_imp_files`, `~/test_plans`, `~/zebu_logs`, `~/presentations`, `~/Adarsh_Shared`, Confluence snapshots (`~/confluence-work`, `~/conf_tmp`). Everything here is read from files; nothing invented. "(unclear)" marks gaps.

## 0. IDENTITY / CONTEXT (from reports, decks, resume)

- Name: Adarsh Kumar Malviya, roll 2023UEE1046, B.Tech Electrical Engineering (minor CSE), MNIT Jaipur (Aug 2023–present), CGPA 8.45 (resume `~/presentations/temp/Adarsh_resume.pdf`). Resume also: LeetCode 2000+ (Knight), Codeforces 1400+ (Specialist), IICPC rank 947/13000+, projects "Secure E-commerce Platform with JWT and RBAC", "Travel Recommendation System" (TF-IDF + cosine + collaborative filtering); mentor at C2C club MNIT. Contact details are present in the PDF (not copied here).
- Internship: Embedded Systems Intern, networking team, MIPS (a GlobalFoundries company), 8 June 2026 to 31 December 2026 (end-term report abstract and deck slide 1). Git activity 2026-06-29 .. 2026-12-30.
- People: Mentor Swapnil Agarwal/Agrawal (GitHub `sagrawal-mips`, "Swapnil Agrawal (MIPS)", merges almost all PRs); Reporting Manager Prasad Jondhale; college supervisor Dr. Anil Swarnkar (MNIT EE). Team members seen in git: Ganesh Pandit (gpandit), Madhan Kumar S / madhank, Abishek SS, sasaha (FRQ service author), vkadam1 (FPGA/Vivado projects), nalex (profpgascripts owner), cgogulamudi (ZeBu kit owner), sawinashe-mips (hackathon repo). Comcores contacts seen: "Javier" (reply on rate_sel / RX FIFO questions in `~/Notes/RX_PORT_LAYER.md`), "Christopher" (queue drop_count reasons, `~/docs/queue_drop_count_reasons.md`).
- Product: BumbleBee (BB) automotive MCU SoC; platforms R-SoC FPGA (proFPGA btc804/btc805), P-SoC FPGA ("Pseudo-SoC"), ZeBu EP1 emulator (mipseph801/802). IP: Comcores "1G TSN Switch Subsystem" (c23; switch d74, Stream DMA d89, MDIO c22, PCS d21, xMII, CAN gateway p8, MACsec); driver "cco874" (SW drop `1GTSNSWITCH_SW_SRC_874_3_00X_MIPS`).
- Final presentation title: "Pre-Silicon Validation of the 1G TSN Ethernet Switch IP for BumbleBee with an Automated Test Framework", given 23 December 2026.

---

## 1. GIT REPO `~/work` (swp-sdk-ravendrive-nw)

Remote `git@github.com:MIPS/swp-sdk-ravendrive-nw.git`; second remote `comcores` = `MIPS/swp-comcores-rtos`. Submodule `external/swp-sdk-ravendrive`. Current branch `feat/avv_switch` HEAD `7275199e` (2026-12-30). Note: `origin/main` = `131d1a52` (2026-06-02); the integration branch is `dev`/`origin/dev` (tip `92aacef7` 2026-12-17, PR #64).

### 1.1 Counts
- 637 commits by author Malviya/Adarsh across all refs (`git log --all`), 276 distinct subjects (most commits exist 2-6× due to rebases/cherry-picks across branches). Date range 2026-06-29..2026-12-30.
- User-touched paths (non-merge): `tests/tests_baremetal/src|inc`, `tests/tests_avv/{src,inc,scripts}` (also old dir names `tests/avv_tests`, `tests/tests_mannual`→`tests_manual`), `third_party/drivers/cco874` (mostly via merges of upstream integration), `middleware/diag_test/{bringup.c,bringup.h,diag.c}`, `bsp/product/soc`, `bsp/profpga_18gb/inc`, `bsp/product/m8500`, test YAMLs (`tests_avv-nw.test.yaml`, `tests_baremetal-nw.test.yaml`, `tests_freertos-nw.test.yaml`).
- Authorship by directory (`git log --format=%an -- <dir>`): `tests/tests_avv` 84 Adarsh / 4 Ganesh / 2 sagrawal / 1 madhank (essentially user-owned); `tests/tests_baremetal` 114 Adarsh (largest author); `tests/loopback_tests` 0 Adarsh (sagrawal/madhank); `apps` 11 Adarsh.
- Current `tests/tests_avv` size: 12,346 lines (src 11 .c files + `switch_benchmark.c`, 7 headers, `scripts/test_automation.py` 1405 lines + `test_automation.sh` 76 lines).

### 1.2 Merged PRs containing user commits (merge commit → user commits / total)
| PR | Branch | Merged | User/Total | Content |
|---|---|---|---|---|
| #10 | feature/tests-comcores-port | 2026-07-30 | 14/14 | PHY tests (autoneg, reset, probe, link-down, status), u64 mul/div test, Unity 64-bit, freertos test fixes |
| #17 | fix/copilot-pr-review | 2026-07-30 | 7/7 | Copilot review fixes (trailing spaces, cco_free in teardown) |
| #19 | fix/build-breakage | 2026-07-30 | 1/1 | `f0b3cc51` remove invalid cco_free() check, add unity_fixture.h |
| #21 | test/u64-mul-div | 2026-08-03 | 1/1 | `bee0db21` hex printing |
| #18 | test/sram-execution-and-linker-validation | 2026-09-01 | 16/14 | ROM/SRAM ELF split, SRAM 1 MB R/W test, helloworld from SRAM |
| #23 | feature/test-Eth-SS | 2026-09-08 (merged by amalviya-mips) | 61/61 | Register R/W/WO/strobe tests for every switch submodule + SDMA |
| #27 | test/mram-execution-linker | 2026-09-08 | 7/7 | MRAM linker script, helloworld_mram, MRAM 4 MB fix, `_write` fixes |
| #28 | feat/osal-implementation-freertos | 2026-09-08 | 28/76 | (contains user commits via shared history) |
| #26 | feature/phy-test-cases | 2026-09-09 | 18/17 | 2-PHY autoneg, loopback autoneg, custom speed no-autoneg, manual tests file |
| #29 | feat/freertos | 2026-09-11 | 12/87 | shared |
| #31 | fix/switch_reg_rw | 2026-09-16 | 4/4 | MAC FIFO clear per lane, MAC_CONF_0 base fix, macros |
| #52 | fix_test_baremetal/integrate-rel-874_3_007 | 2026-10-27 | 1/1 | `423a9295` fix reg R/W expected values (874_3_007) |
| #50 | feat/eth_bringup | 2026-11-03 | 1/1 | `8fee56f6` bring-up commands (PHY TX engine, link check + raw SDMA packet) |
| #51 | feat/avv_sdma | 2026-11-05 | 38/40 | SDMA AVV suite + FDB/learning/trap/VLAN initial + automation |
| #49 | feat/integrate-rel-874_3_006 | 2026-11-11 | 1/32 | `c8736c95` limit PHY/MDIO to 2 PHYs |
| #66 | feat/avv_switch | 2026-12-15 | 76/77 | Switch AVV groups (fdb, learning, trap, vlan, fmr, statistics, benchmark), SDMA 021-026, 10 MHz clock, SRAM link |
PRs without user commits (team): #1-#5, #7-#9, #11, #13, #16, #20, #22, #25, #30, #32, #33, #40-#43, #45, #48, #56, #60, #64, #67.

### 1.3 User branches (first/last user commit; purpose; merge state)
Branches with user commits not in `origin/dev` (open/unmerged work) are marked OPEN.
| Branch | Last user commit | Purpose / notes |
|---|---|---|
| `feat/avv_switch` (+origin) | 2026-12-30 `7275199e` | Main AVV branch; PR #66 merged 2026-12-15; after that: `3ed2b407` bench_002 fix (12-28), `70300058` SDMA queues in TCM for benchmarks (12-29), `aa1c589a` 3 ELFs (tests_avv_all / _bench_sram / _bench_tcm) (12-29), `7275199e` PSFP tests SWITCH_AVV_138..151 (12-30). OPEN (post-merge commits). |
| `feat/psfp-avv` | 2026-12-29 | PSFP work branch (contains aa1c589a, 70300058); stash@{0} WIP on it. OPEN |
| `feat/diag-bringup-recv` (+origin) | 2026-12-29 `95cda0df` | diag_test bring-up command recv support (middleware/diag_test/bringup.c +236 lines, diag.c). OPEN. stash@{1} |
| `test/zebu-avv-runs` (+origin) | 2026-12-15 | ZeBu bring-up `16317905` "ZeBu networking bring-up for AVV tests – ZeBu PHYs on MDIO bus 0 at 0..2 – FW DONE ends the ZeBu run"; `870612a0` run only 10 basic tests with 8 KB queues, reverted by `2a0cac1f`. OPEN |
| `feat/zebu-networking-bringup-backup`, `feat/avv_switch_backup` | 2026-12-15 / 12-14 | backups; contain `2bf58a15` "Drop hardcoded bumblebee clock macros so Zebu uses CONFIG_SOC_CLK_HZ", `1956c1c6` merge dev. KT doc names the live branch `feat/zebu-networking-bringup` (not present locally under that name; local has `-backup` and `test/zebu-avv-runs`). |
| `feat/regression-testing-rsoc` (+origin), `regression-testing-rsoc` | 2026-11-17 | `978d75ba` enable RSoC regression: new `tests_avv-nw.test.yaml`, UART 115200→9600 in existing yamls; `b8a4bdde` test timeout 1000 s. OPEN |
| `feat/rsoc_10MHz_port` | 2026-11-19 | `caa8a436` core clock 8→10 MHz for `bb_release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx` (merged to dev via #66) |
| `feat-avv/rsoc` | 2026-11-05 | Bumblebee port of tests_avv (`d47834d7`), dual port operation (`001693ee`) |
| `feat-avv/integrate-rel-874_0_007` | 2026-11-02 | port AVV to 874_0_007 driver + 723_0_005 regmap; SDMA reset-corruption reproducer |
| `0-a` | 2026-11-03 | SDMA_AVV_997 deterministic + trap 998/999 (`c11e3b29`) |
| `avv_switch`, `feat/avv_switch_zebu` | 2026-11-16 | `9315621e` switch tests_avv to renamed soc API (bb_soc→soc), `41a18a63` restore test_phy.h; merges of origin/feat/zfsoc-testing and feat/integrate-rel-874_3_007 |
| `feat/avv_rgmii` | 2026-10-28 | RGMII/100M bring-up bisect: `d76d15a0` release GMII RX reset in avv_port_init; `992fa861` RGMII_AVV_000 port/PHY dump + RGMII_AVV_008 PHY loopback; `6deb6f3b` -DAVV_LINK_MBPS / -DAVV_IFACE_GMII options; `b961d3b4` RGMII_AVV_001..007 manual group; `4ec2f132` port to 874_3_007 + import 723_0_005 regmaps (6 MACsec, P_CF_EN=1; re-register ti_dp83865 in probe table); `a35a571e` btc804 automation update. Co-authored-by Claude Fable 5.1. OPEN (never merged) |
| `test/reg-audit-723_0_005` | 2026-10-28 `b5e86ac5` | Align baremetal register tests with 723_0_005 (table RAMs RW not WO). OPEN |
| `test/integrate-rel-874_3_007` | 2026-10-26 | `100b013f` apply stash; merge feat/avv_switch |
| `feat/avv_statistics` | 2026-10-20 `236b30fa` | "Initial Commit" of statistics tests (avv_eth_common.c, avv_sdma_egress.c +197). OPEN |
| `feat/avv_sdma` | 2026-11-04 | merged via #51 |
| `fix/comcores-regmap-update` | 2026-10-29 | `03a34b85` check RX MAC FIFO_CLEAR_DONE only on ports with a PHY |
| `feat/eth_bringup` | 2026-10-03 | merged #50 |
| `fix/fpga-2eth-bringup` | 2026-09-28 | 2 PHYs limit |
| `fix/switch_reg_rw` | 2026-09-16 | #31 |
| `feature/phy-test-cases` | 2026-09-09 | #26 |
| `feature/test-Eth-SS` | 2026-09-07 | #23 |
| `fix/rom-exec-build-break-and-sram-bug` | 2026-09-07 `ee19d734` | separate ROM/SRAM test coverage, avoid SRAM self-overwrite. OPEN |
| `test/mram-execution-linker` | 2026-09-07 | #27 |
| `test/sram-execution-and-linker-validation` | 2026-08-24 | #18 |
| `feature/lookback-tests` | 2026-08-12 | branch name for register tests (merged as part of test-Eth-SS); `584f9459` merge dev |
| `test/u64-mul-div` | 2026-08-03 | #21 |
| `fix/build-breakage` | 2026-07-30 | #19 |
| `feature/tests-comcores-port` | 2026-07-29 | #10 |
| `fix/copilot-pr-review` | 2026-07-29 | #17 |
| `temp/phy-test-cases` | 2026-07-20 `e462e433` | temp commit: phy_dp83865 group built for SRAM, not tested. OPEN |
| `backup/pre-reword`, `backup/pre-reword2`, `backup/pre-split` | 2026-11-18/19 | history-rewrite backups (pre-split has `9623b97f` "temp commit") |
Other team branches that merely contain user commits (via dev): origin/feat/10base-t1s*, bumblebee-comcores*, vcu118*, integrate-rel-874_3_008, t1s-door-node-demo, fix/qbv-clock-jump-loopback-test, fix/tsnss-10baset1s-folders, feat/zfsoc-testing, feat/phy-bringup-test, feat/rsoc-v0.4.1, feat/freertos, fix/lwip-stack, etc.
Stashes: `stash@{0}` WIP on feat/psfp-avv (aa1c589a base); `stash@{1}` "WIP diag-bringup-recv before switching to feat/avv_switch for benchmark run"; `stash@{2}` "unsaved changes of psfp" on feat/avv_switch.

### 1.4 Workstreams (chronological grouping of the 276 distinct commits)
1. **Unity/test-framework fixes & misc unit tests (2026-06-29..08-04)**: `267b2dc7`, `4d61a1d5` void prototypes; `afa3e9cd`/`d906b859` cco_data init from cco_config; README binary paths; `963890ac` test for `os_mul_u64_u64_div_u64()` → `test_misc.c`; `4ae66a66` enable 64-bit in Unity; `bee0db21` hex prints.
2. **PHY DP83865 tests (07-02..09-09)**: `6dfb71d3` autoneg test; `8daaee71` probe; `ea97836c` reset; `759ba4e5` link-down; `dad8daa6` status/config report; `4b8ad313` register read covering all DP83865 regs, write-readback, `SET_TEST_ERR_ON_FAILURE()`; `0eb46aed` autoneg of 2 PHYs on FPGA (08-24); `8828790b` loopback autoneg (08-25); `290037cb` custom speed with autoneg disabled (09-08); `e658cc32` manual tests in separate file (`tests_manual`); `4ed8c697` enable 1000 Mbps in custom speed; `c8736c95` limit PHY/MDIO to 2 PHYs wired on FPGA (09-28).
3. **Memory/execution-region tests (07-25..09-07)**: `96d1dc7b` helloworld from SRAM; `b0fb685b` R/W whole 1 MB SRAM; `db105ec9` separate ELF files for ROM and SRAM execution (map/bin/disasm, selective placement); `9cf466df` MRAM linker script + MRAM execution; `2b73e403` helloworld_mram; `67f1e02b` MRAM 8→4 MB; `ee19d734` ROM/SRAM coverage split (open).
4. **Switch/SDMA register tests (07-25..09-16; "Eth-SS" PR #23)**: SDMA RO/WO/RW (`1b30cf0b`, `1f966dfd`, `6c86e18f`, `affcf88f`); switch core (`50ac7232`); frame parser (`8e24f0f2`); lookup engine (`3df01123`); strobe-macro tests (`7a4fb677`, `53cfdb07`); TPU_FC wrapper filter statistics + stream instance (`b23ca70c`, `11ec3bb3`); congestion mgmt (`06a258b9`); frame classification (`a22d7094`); traffic policing core (`744cd38b`); gate processing (`2818115c`); egress/queue/ingress statistics (`f31ec3d1`, `1819b55c`, `de05779b`); tx_ports_layer (`d84f177e`); forward mode resolution (`1a37e8a5`); REU instance table + stats (`4ed9a4e3`); frame buffer system (`3b4ea00d`); RX port layer (`a8c8f728`); TSS (`fe85a768`), TOD (`a1d7b8e1`); TAS/CBS/ETS (`99f55b27`, `9d423037`, `eaf15743`); MDIO + GBL (`1bcadd4b`); "correct register access test based on driver implementation" series (08-12); uncomment working CBS/REU/filter-stats/CB+QCI regs (08-20); `ff3d0b74` LE_CB_EXECUTE_STROBE = Execute bit; `9cbc4c09` TEST_RW_REG_NO_RESTORE macro; `2f58b855`/`cddba26b` clear MAC FIFO per lane via MAC_CONF_0; `423a9295` expected values for 874_3_007 (10-26); `b5e86ac5` 723_0_005 audit (open).
5. **Bring-up / diag commands**: `8fee56f6` (10-03) PHY transmitter engine + link-check + raw SDMA packet commands; `95cda0df` (12-29) recv support for diag_test bringup.
6. **SDMA AVV (10-08..11-25)**: `ba29454a` AVV init sequence; `e6b22240` osa_baremetal `os_flush/invalidate_kernel_vmap_range`; `9b0c67e6` sdma_egress_frame_tx; `f84d3e59` SDMA-only loopback (renamed sdma_self_port_loopback `0b051f93`); `76de4dba` egress disabled queue; `c7fc3f85` frame size (64/1522) + wraparound, `sdma_send_and_wait_for_completion()`, EtherType 0x88B5; `a344af37` cpu_port_misconfiguration_drop; `55afceab` egress halt recovery; `099ab57f` UART ctrl stubs (later removed `32fd51ba`); `9117b8e1` ingress interrupt/wraparound/frame-size/exhaustion/recovery; `fc5c3795` rework ingress + identity PCP→TC; `aeaf33dc` shared `avv_sdma_recv_frame()` (SW_READ_PTR = end of frame); `6cbdca1e` TEST_ABORT after TEST_FAIL, CPU port default PCP 0xE; `57e5320a` all traffic classes; `086476f5` periodic SW_READ_PTR update; `05242d0e` predict HW_WRITE_PTR, stop resetting queues; `5d1fdd92` SDMA automation scripts + PHY driver fixes; `9fc3a95d` rename avv_tests→tests_avv; `4576079d` SDMA_AVV_022 cpu_port_unmarked_fdb_forwarding + VID 0→1; `cdf88a97` SDMA_AVV_021 long_duration_rx; `b2f0a1eb`/`41a87c8c`/`c11e3b29` SDMA_AVV_997 queue-reset corruption reproducers; `85ab2a75` re-enable SWITCH_AVV_005 and SDMA_AVV_009 (fixed on 723_0_005); `001693ee` dual port + sdma 008/009 wait for halted queue to drain before reset (procedure from Comcores); `da6ebc9e` comment out SDMA_AVV_016 disabled_queue / 997 / 997_eg_2 (resetting ingress corrupts later tests); `b53a2492` SDMA_AVV_011 interrupt generation (11-24); `23bb3a1a` SDMA_AVV_024..026 robustness; `a1bcbf8b` comment out flaky test; `dfdbb4d8` SDMA instance 1→0 (12-04) (earlier `d4058ec2` ran on SDMA instance 1 = port 5, 11-18); `7804af84` derive CPU port from CCO_CFG_SDMA_MGMT_INSTANCE_IDX.
7. **Switch AVV FDB/learning/hash/forwarding (10-18..11-19)**: fdb bank A/B/CAM inserts, capacity, remove table/CAM, cam_persist_bank_switch, cam_survives_flush (10-18/19); helpers `avv_fdb_select_bank`, `avv_fdb_flush`, `avv_fdb_rx_frames`, `avv_fdb_rx_dropped` (`132ebe79`); SWITCH_AVV_012 exact match same hash; learning 013-015, 017 (10-20), 016 MAC move (11-18, refined 11-19); hash 019-021 (11-18); forwarding/flooding 026-034 (11-18); aging + bank switch 035-037 (11-18); `c7302e8c` drop redundant 32-bit mask; SWITCH_AVV_996 CAN gateway multicast echo reproducer (`688cd33e`), echo counted with inbound capture filter (`4dae9517`).
8. **Trap (10-22..11-23)**: `2e391b3b` trap tests (capacity/miss/all-per-port/remove); `de64aba7` AVV_TEST_PORT_1 (PC-facing) / AVV_TEST_PORT_2 (forwarding sink); SWITCH_AVV_032-035 untagged/AFT, 036 multiple rule match; `fbff9b6e` trap recv callback with expected-frame context; renumber to 069-086 (`9192cb9b`); `b404ab97` 086 updated to documented priority in 723_0_006; `66e40e5d` re-enable ethertype trap tests to show known failures; `2a6dd20d` configure both LLC slots in 071.
9. **VLAN (10-25..11-18)**: `15aba88b` vlan group 037-049, 055-063 (AFT/PVID, membership table, egress tagging; 4th frame-request field vid); `6d38daf2` renumber + flood/FID tests 051-055, 065-066.
10. **FMR (11-18..12-04)**: `4d7e022c` FMR group 093/094 + fmr_ctf_forwarding_all_tcs; `7cec1cf3` mirroring 098-102; `55d7de3b` 096, 098-101 and 995 (mirror port forwarding disabled); `e7aba11c` CTF frames 10000 per TC.
11. **Statistics (12-02..12-03)**: `f7ad91c8` ingress/egress/queue counter tests (110-142 list); `c11b747f` remove 110/125 core_reset_zero, renumber, fix 121 (force PHY loopback speed) and 123 (drain queue); `821d1eb2` use `cco_stats_clear_port_stats`.
12. **Test-plan alignment / style**: `35758bb3` renumber to match BB_SDK_AVV sheet (11-23); `ecbaca12` renumber with correct IDs (12-04); `f4c06fc5` TEST_PRINTF→TEST_LOG_ERROR/INFO/DEBUG; `8b6cbd60` TEST_LOG_* and %u everywhere; `11c766b3` split nested statements, one-line comments; `e710ee30` macros for common things.
13. **PC automation**: `5d1fdd92` scripts; `205f4087` btc804 script for Python 3.6 (btc805 has 3.10); `8d016470` protocol update; `0121f106` unify per-host scripts into one shared script.
14. **Platform ports / RTL drops**: `8f88013d` port AVV to 874_0_007 driver + 723_0_005 regmap; `d47834d7` Bumblebee port (bb_soc bring-up, RGMII 100M, 512K uncached SRAM, 9600 UART1 automation); `caa8a436` 8→10 MHz; `ffc304f9` AVV init uses PHY link status and resolved speeds (CPU-port FMR speed stays 1G); `f49e737e` ETH_SS init failure = test failure; `26c8b6d8`/`03ddabd4` PHY driver table cleanup (duplicate DP83865 entries, grouping TI drivers); `13416695` benchmark across PSoC and RSoC.
15. **Benchmarks/throughput (11-24..12-29)**: `5fb2e54f` baremetal RX throughput (temp); `e3b8651c` timing via TIME_* APIs, tshark starts 1 s into bench_002 stream; `3ed2b407` bench_002 TX throughput via NIC result handshake + FCS accounting; `70300058` SDMA queues in TCM; `aa1c589a` 3 ELFs per AVV preset.
16. **ZeBu**: `16317905`, `870612a0`/`2a0cac1f`, `2bf58a15` (see branches).
17. **PSFP (12-30)**: `7275199e` SWITCH_AVV_138-151.

### 1.5 Full deduplicated commit list (date | hashes | where | subject — body)
"dev" = reachable from origin/dev (merged); otherwise the containing non-backup branches.

| Date | Hashes | Where | Subject — body |
|---|---|---|---|
| 2026-06-29 | 267b2dc7 | dev | fix : declare UNITY_OUTPUT_FLUSH_HEADER_DECLARATION with (void) to avoid -Wstrict-prototypes |
| 2026-06-29 | 4d61a1d5 | dev | fix: use proper void prototype for test_framework_flush |
| 2026-06-29 | 6680e0aa | dev | docs(readme): update README with correct .elf binary paths |
| 2026-06-30 | afa3e9cd | dev | fix: Properly initialize cco_data from cco_config |
| 2026-07-02 | d906b859 | dev | fix: Properly initialize cco_data from cco_config and check errors using UNITY_Framework Macros |
| 2026-07-02 | 778359b6 | dev | docs(README): update Readme file with correct binary paths |
| 2026-07-02 | 6dfb71d3,345f66ed | dev | feature: Add test for AutoNegotiation |
| 2026-07-08 | f5ac915f,4e47c836 | dev | fix: Remove syntax errors from test_phy.c file (errors in autonegotiation code) |
| 2026-07-08 | 4a3479c0,2631b03f | dev | fix: Add test file test_os_mul_u64_u64_div_u64.c in CMakeLists.txt |
| 2026-07-08 | 1f92bda8,a6c74c23 | dev | fix: Add test group for os_mul_u64_u64_div_u64() in test_main.c file |
| 2026-07-08 | 963890ac,c119eb52 | dev | feature: Add test for checking correctness of os_mul_u64_u64_div_u64() funtion |
| 2026-07-10 | 717195d5 | dev | fix: update test name to test_os_mul_u64_u64_div_u64_returns_expected_results |
| 2026-07-10 | 353b8905 | dev | fix: Rename test_group os_mul_u64_u64_div_u64 to test_misc |
| 2026-07-10 | 240d9acc | dev | fix: remove test_phy.c changes as a part of PR#6 |
| 2026-07-13 | dad8daa6,9cfccfeb | dev | test: add PHY status and configuration reporting test |
| 2026-07-13 | 759ba4e5,f864c50d | dev | test: add PHY link-down detection test |
| 2026-07-13 | 8daaee71,acb47d08 | dev | test: Add PHY probe test |
| 2026-07-13 | ea97836c,2eeb828f | dev | test: add PHY reset test |
| 2026-07-13 | a3244af3,1e421780 | dev | test: simplify and improve readability of PHY auto-negotiation test — - Improve readability and maintainability of test_phy_autoNegotiation - Remove redundant PHY address initialization already handled in TEST_SETUP - Replace print statements with TEST_PRINTF for consistent test logging - Clean up formatting by removin |
| 2026-07-13 | 4b8ad313,971d8ea4 | dev | test: improve PHY register test coverage and cleanup — - Remove redundant cco_mdio.h and cco_phy.h includes - Add SET_TEST_ERR_ON_FAILURE() macro to simplify test status handling - Initialize PHY addresses in TEST_SETUP - Refactor test_phy_reg_read for improved readability and maintainability - Extend te |
| 2026-07-20 | e462e433 | temp/phy-test-cases | temp: Temporary commit the files and store the changes - This consist of successfull build code of TEST_GROUP phy_dp83865, executing from the sram region - Testing is not done yet |
| 2026-07-24 | 66df793c | dev | test: Add more test-cases |
| 2026-07-24 | 9b47e9b2 | dev | fix: Apply Copilot review suggestions |
| 2026-07-24 | 4ae66a66 | dev | fix: Enable support for 64-bit in UNITY Framework |
| 2026-07-24 | d843060b | dev | fix: Remove extra spaces from the code |
| 2026-07-25 | 96d1dc7b,080b247f | dev | test: Execute the helloworld program from SRAM region |
| 2026-07-25 | b0fb685b,8627e42c | dev | test: Add test to read and write whole SRAM region of 1MB |
| 2026-07-25 | 7653c5a4,e44866a6 | dev | fix: Remove extra spaces from the code. |
| 2026-07-25 | 1b30cf0b,e7e460f0 | dev | test: Add test-cases for SDMA read-write registers |
| 2026-07-25 | 1f966dfd,f1fc496f | dev | test: Add test-cases for SDMA write-only registers |
| 2026-07-25 | 6c86e18f,2c92deb8 | dev | test: Add test-cases for SDMA read-only registers |
| 2026-07-25 | affcf88f,78d9008a | dev | test: Add test_sdma.c file to test read/write of all sdma registers |
| 2026-07-25 | 098f5950 | dev | fix: Update length of SRAM region to 1MB |
| 2026-07-27 | 50ac7232,45d148e9 | dev | test: Add test for Switch CORE module registers |
| 2026-07-28 | 2c66d7bd,6dc326bc | dev | test: replace magic numbers with named macros in switch core reg tests |
| 2026-07-28 | 09c7ec4f,333d4ecf | dev | test: replace magic numbers with named macros in SDMA reg tests |
| 2026-07-29 | 8401a13f,bee5cc8e | dev | fix: Make SRAM Ptr as volatile to perform intended loads/stores |
| 2026-07-29 | 60401511,a6bd8ac3 | dev | fix: Make pointer "gSRAMRegion" as const |
| 2026-07-29 | b6604087,73521fc8 | dev | fix: Replace magic numbers with readable macros |
| 2026-07-29 | 237b5ce0,2373d243 | dev | fix: Remove new-line charecter from the TEST_PRINTF() |
| 2026-07-29 | 97fbd379,817d373b | dev | fix: Remove blank lines, follow proper indentation and remove unwanted files |
| 2026-07-29 | 4fc93e88,5c2eaea5 | dev | fix: Use "TEST_PRINTF" instead of "TEST_MESSAGE" in test_SRAM.c |
| 2026-07-29 | db105ec9,b269cc7e | dev | feat: Generate separate ELF files for ROM and SRAM execution - Generate memory map, binary, and disassembly outputs for both targets - Allow selective code placement in ROM, SRAM, or both regions |
| 2026-07-29 | 8e24f0f2,bc2377b6 | dev | test: Add test for all registers of Frame Parser Module of Switch |
| 2026-07-29 | 95e8dd54 | dev | fix: Follow proper indentation for "TEST_SETUP" and "TEST_TEAR_DOWN" block |
| 2026-07-29 | 3ae682e2 | dev | test: Add uart and sram test also |
| 2026-07-29 | 846b60f4 | dev | fix: Address PR issues - Remove trailing spaces from "/tests_freertos/src/test_eth_common.c" - Call "cco_free()" in TEST_TEAR_DOWN for cleanup in "/tests_freertos/src/test_phy.c" |
| 2026-07-30 | 3df01123,e592a3f0 | dev | test: Add test cases for lookup-engine submodule |
| 2026-07-30 | f0b3cc51 | dev | fix: resolve test build errors - Remove invalid return value check for "cco_free()" - Add missing "unity_fixture.h" include |
| 2026-07-31 | 7a4fb677,424d7b03 | dev | test: Use defined Macros for register tests of SWITCH_FP_LE - Define new tests Macro for strobe registers - Use new Macros for testing SWITCH_FP_LE |
| 2026-07-31 | c0396243,be2505de | dev | test: Add generalised Macro's for test - Update the SDMA tests - Update the SWITCH_CORE tests |
| 2026-07-31 | b66f7c1d,4e21f336 | dev | fix: Write clean code for SDMA and SWITCH_CORE tests - Declare macros for reading/writing of registers - Follow proper indentation and trim extra blank spaces |
| 2026-07-31 | b8e1da68 | dev | test: add test_misc.c to unit test build |
| 2026-08-03 | bee0db21 | dev | fix: Print numbers in hexadecimal format to improve readability - remove extra new lines |
| 2026-08-04 | 3b566d58,1fa3d614 | dev | fix: Explicit conversion of variables to remove ambiguity while comparing values using UNITY assertions |
| 2026-08-04 | 244744ed,73623d05 | dev | fix: add volatile qualifier to SRAM pointer cast |
| 2026-08-04 | 53cfdb07,536c2a94 | dev | test: replace RO/RW tests with strobe tests for registers containing strobe bits |
| 2026-08-05 | b23ca70c,b477c895 | dev | test: Add test cases for Filter Statistics submodule of d74_tpu_fc_wrapper |
| 2026-08-05 | 11ec3bb3,29b0afa9 | dev | test: Add test for Stream Instance submodule of d74_tpu_fc_wrapper |
| 2026-08-05 | 83e0ed80,6f2a6ea1 | dev | fix: Code cleanup - Remove unwanted comments - Remove extra spaces and follow proper indentation |
| 2026-08-07 | 06a258b9,30a892d4 | dev | test: Add test cases for Congestion Management |
| 2026-08-07 | a22d7094,cddc314b | dev | feature: Add test for Frame Classification |
| 2026-08-07 | 8e3bc090,a61d3d7f | dev | fix: Remove extra comments and lines from files |
| 2026-08-07 | 744cd38b,faf1bcfc | dev | test: Add test for Traffic Policing Core module |
| 2026-08-07 | 2818115c,878aad9a | dev | test: Add tests for Gate processing registers |
| 2026-08-07 | 584f9459 | feature/lookback-tests | Merge branch 'dev' into feature/test-Eth-SS - Sync latest updates from dev, including Time-Keeping changes |
| 2026-08-09 | f31ec3d1,ef268c2b | dev | test: Add test for Egress Statistics module |
| 2026-08-09 | 1819b55c,6864cae2 | dev | test: Add test for Queue Statistics module |
| 2026-08-09 | de05779b,928a7297 | dev | test: Add test for Ingress Statistics module |
| 2026-08-09 | d84f177e,cc862e85 | dev | test: Add test for d74_tx_ports_layer module |
| 2026-08-09 | 1a37e8a5,2e4c7d04 | dev | test: Add test for forward mode resolution module |
| 2026-08-09 | 4ed9a4e3,b9e5fe09 | dev | test: Add test for REU instance table and REU statistics - Add test in test_main.c file - Modify read-write test style |
| 2026-08-09 | c524b7af,b979f808 | dev | Merge branch 'dev' into test/sram-execution-and-linker-validation |
| 2026-08-10 | 3b4ea00d,db63a3e1 | dev | test: Add test for Frame Buffer System module |
| 2026-08-10 | 6e438300,653458f8 | dev | fix:Add MAC_Indication Register to READ-WRITE registers test |
| 2026-08-10 | a8c8f728,c8248b20 | dev | test: Add test for RX Port Layer module |
| 2026-08-11 | fe85a768,8debf092 | dev | test: Add test for TSS submodule for d74_tss module |
| 2026-08-11 | e99c0f4f,8d558d12 | dev | fix: Comment non-working module(CBS) |
| 2026-08-11 | 99f55b27,8491ed5c | dev | test: Add test for TAS, submodule of d74_egress_traffic_scheduler |
| 2026-08-11 | 9d423037,5c3e9486 | dev | test: Add test for CBS,submodule of d74_egress_traffic_scheduler |
| 2026-08-11 | eaf15743,cf378928 | dev | test: Add test for ETS submodule of d74_egress_traffic_scheduler |
| 2026-08-12 | dc2a37ee,75c16f5a | dev | fix: Use Correct register access test based on driver implementation for Egress Traffic Scheduler |
| 2026-08-12 | e460d6b4,c222d774 | dev | fix: Use Correct register access test based on driver implementation for Egress Statistics |
| 2026-08-12 | 464b5f6f,9ca859bf | dev | fix: Use Correct register access test based on driver implementation for Queue Statistics |
| 2026-08-12 | c97ef085,86f5f1b5 | dev | fix: Use Correct register access test based on driver implementation for Ingress Statistics |
| 2026-08-12 | b3f8cc0b,00e69717 | dev | fix: Use Correct register access test based on driver implementation for TPU_FC_WRAPPER |
| 2026-08-12 | aeb64210,715c1a09 | dev | fix: Use Correct register access test based on driver implementation |
| 2026-08-18 | e8eb1bd9 | dev | fix: Add todo comment for register currently not working |
| 2026-08-18 | edc7877d | dev | fix: Address Copilot PR comments - improve TX MAC test coverage - Rename macros of switch_rx_ports_layer for better readability |
| 2026-08-18 | 3c99f22c | dev | fix: replace hardcoded value with macros defined in header file |
| 2026-08-18 | f91907e4 | dev | fix: enhance SDMA debug logs and move common macros - Print queue index along with SDMA HW write/read pointer logs - Add written/read-back values in WO and RW register tests - Move common test macros to test_common.h |
| 2026-08-20 | c0698e59 | dev | fix: Uncomment the working CBS module registers |
| 2026-08-20 | 58e2dbfa | dev | fix: Do Read-only test for statistics registers |
| 2026-08-20 | 4d35a704 | dev | fix: Uncomment working REU_IT and REU_CORE register |
| 2026-08-20 | 9f82bf13 | dev | fix: Uncomment working filter statistics register |
| 2026-08-20 | 45a1391b | dev | fix: Uncomment working registers of CB and QCI lookup engine |
| 2026-08-21 | 9f2062d9 | dev | fix: Do read-write tests for tx_mac_port register |
| 2026-08-24 | a9c32d95,5d692f58 | dev | fix: Define EXEC_REGION_ROM and EXEC_REGION_SRAM explicitly for all builds |
| 2026-08-24 | 0eb46aed | dev | test: Add test for auto-negotiation of 2 PHY's available on FPGA |
| 2026-08-25 | 050f0dd4 | dev | fix: Add stb initialization required for WO_STROBE tests |
| 2026-08-25 | 45cdf915 | dev | fix: Add a todo comment for registers not matching their documented behaviour |
| 2026-08-25 | a1d7b8e1 | dev | test: Add test for TOD submodule of TSS module |
| 2026-08-25 | 8828790b | dev | test: Add loopback auto-negotiation test |
| 2026-09-02 | 1bcadd4b | dev | test: Add test for MDIO and GBL registers |
| 2026-09-02 | ad2c6ae1 | dev | fix: Add all test files in CMakeLists.txt |
| 2026-09-02 | 9cf466df | dev | feat(linker): add MRAM linker script and enable MRAM execution |
| 2026-09-04 | 3765c125 | dev | fix: Address copilot review coments return error for unsupported file descriptors in _write report full buffer length after successful UART write |
| 2026-09-04 | 98911542 | dev | fix: Rename file to smallcase |
| 2026-09-04 | 8357e3e0 | dev | build: add helloworld_mram to bare-metal application build list |
| 2026-09-04 | 67f1e02b | dev | fix: correct MRAM region size from 8MB to 4MB |
| 2026-09-04 | 2b73e403 | dev | feat: add MRAM hello world application for execution validation |
| 2026-09-07 | 0751526c | dev | fix: avoid multiple return statements for _write |
| 2026-09-07 | ee19d734 | fix/rom-exec-build-break-and-sram-bug | fix: separate ROM/SRAM test coverage and avoid SRAM self-overwrite |
| 2026-09-07 | 1b0ca009 | dev | fix: Include "test_common.h" file for register read-write macros |
| 2026-09-07 | e658cc32 | dev | test: Add mannual tests in seperate file |
| 2026-09-07 | f77d0f11 | dev | fix: assign test groups to ROM and SRAM execution regions |
| 2026-09-07 | e81e7b98 | dev | fix: Address copilot pr review comments - Update "set_test_err_on_failure" macro by adding assert statement - Add NULL terminator to driver table array - Update faulty comments - validate exact negotiated link speed for custom auto-negotiation tests |
| 2026-09-07 | 7bb24e59 | dev | fix: add cco_phy.h via target_include_directories |
| 2026-09-07 | e1b35e7e | dev | fix: Rename "gEthData" variable to "ccod" as used in driver codes |
| 2026-09-07 | 9cbc4c09 | dev | test: add TEST_RW_REG_NO_RESTORE macro for staged register programming |
| 2026-09-07 | ff3d0b74 | dev | fix: Change LE_CB_EXECUTE_STROBE value from Flush bit to Execute bit |
| 2026-09-07 | 6b686386 | dev | fix: Remove hard coded values from comment |
| 2026-09-08 | 290037cb | dev | test: Add custom speed test with auto-negotiation disabled for PHY |
| 2026-09-08 | a6a49b53 | dev | Merge branch 'dev' into feature/phy-test-cases |
| 2026-09-08 | 4ed8c697 | dev | fix: Address the Pr review comments - Rename the file for manual tests - Enable 1000Mbps speed for PHY's in custom speed tests |
| 2026-09-09 | b4aadcb9,ae695452 | dev | fix: Use "-" hypen instead of "—" em-dash |
| 2026-09-10 | 2f58b855 | dev | fix: clear MAC fifo for each and every lane |
| 2026-09-11 | cddba26b | dev | fix: Change register from D74_RX_PORTS_LAYER_MAC_CONF_1_BASE_ADDR to D74_RX_PORTS_LAYER_MAC_CONF_0_BASE_ADDR so as to clear fifo of all MAC's |
| 2026-09-16 | ccbb5448 | dev | fix: Address PR review comments - Follow proper indentation - Use macro's instead of hardcoded values |
| 2026-09-16 | bba9fdbe | dev | fix: Use predefined macros for number of ethernet ports instead of hard-coded values. |
| 2026-09-28 | c8736c95,a1fdb5ad,8aba68c6… | dev | fix: Limit PHY/MDIO access to 2 PHYs wired on FPGA Board |
| 2026-10-03 | 8fee56f6,3410d0b6 | dev | feat: Add commands for bringup activity - Add command to start phy transmitter engine and send packets out of PHY - Add command to check PHY link and send raw packet out from SDMA. |
| 2026-10-08 | 9b0c67e6,799a2f69,29239128 | dev | feat: Add test (sdma_egress_frame_tx) |
| 2026-10-08 | ba29454a,501c9d73,5e69b6c4 | dev | feat: Add avv initialisation sequence |
| 2026-10-08 | e6b22240,df8412f3,2ed49add | dev | feat: Add API function calls for osa_baremetal - os_flush_kernel_vmap_range - os_invalidate_kernel_vmap_range |
| 2026-10-09 | f84d3e59,b92ffdee,5b67b45b | dev | feat: Add SDMA only Loopback test |
| 2026-10-10 | 76de4dba,efb96846,4fb83da0 | dev | feat: add SDMA egress disabled-queue test — - Add test_sdma_egress_disabled_queue - Verify SW write pointer advances while HW read pointer remains unchanged - Restore queues to normal mode after validation - Add wraparound test description |
| 2026-10-10 | c7fc3f85,0699fde0,f67df843 | dev | feat: add SDMA frame size and queue wraparound tests — - Add egress frame size variation test for 64B and 1522B frames - Add egress queue wraparound validation test - Introduce sdma_send_and_wait_for_completion() helper - Fix SDMA queue buffer sizing and queue slot allocation - Register all SDMA tests an |
| 2026-10-12 | a344af37,17d37eae,5a640510 | dev | feat: Add test for sdma_cpu_port_misconfiguration_drop |
| 2026-10-12 | 55afceab,8fb01c5c,033fbfa4 | dev | feat: add SDMA egress halt recovery test |
| 2026-10-13 | 30da311d,741fdac6,e8709833 | dev | fix: Code Cleanup |
| 2026-10-13 | 099ab57f,2a6d17ec,b7b08010 | dev | feat: add UART ctrl hooks to SDMA egress tests — - Add stub avv_uart_ctrl API (send_test_id / get_rx_count / send_done) - Call it from the egress tests whose frames reach the wire - disabled_queue: also reset SW_WRITE_PTR before re-enabling the queue - avv_main: drop removed avv_main.h include |
| 2026-10-13 | 0b051f93,1678cac9,39a36967 | dev | fix: Change test name from test_sdma_only_loopback to test_sdma_self_port_loopback - Remove main.h file |
| 2026-10-14 | 9117b8e1,f52a50f7,832c7340 | dev | test: add SDMA ingress interrupt, wraparound, frame-size, and queue exhaustion/recovery tests — - sdma_ingress_interrupt_generation: verify MSIX_IRQ_INGRESS rises on a received frame and clears once drained, across two rounds - sdma_ingress_queue_wraparound: verify HW_WRITE_PTR wraps correctly once enough frames fill the circular ingress queue  |
| 2026-10-14 | 6cbdca1e,e65f8400,f9b014d8 | dev | fix: stop SDMA egress tests on first failure - Add TEST_ABORT() after TEST_FAIL() - Set the CPU port default PCP field to 0xE (PCP 7; the field is PCP << 1 / DEI) - Add progress prints and use %d in TEST_PRINTF |
| 2026-10-14 | fc5c3795,f4e14fc6,b2c41672 | dev | feat: rework SDMA ingress tests — - Add interrupt generation, frame RX, queue exhaustion, frame size variation and queue wraparound tests - Use the shared avv_sdma_recv_frame() helper - Set the PCP->TC mapping to identity on every port in avv_port_init() |
| 2026-10-14 | aeaf33dc,99ac2288,ee0c0614 | dev | feat: add shared SDMA RX helper - Move avv_sdma_recv_frame() and avv_sdma_rx_ctx_t to avv_eth_common - SW_READ_PTR is written as the end of the processed frame - frame_size_variation: also send a 512-byte frame |
| 2026-10-14 | cfd45cf8,f9bb3140,8a340d2f | dev | test: scope SDMA egress tests to a single port and enable VLAN filtering |
| 2026-10-15 | a168e379,992e9a2e,4674fa34 | dev | test: parse SDMA ingress frame header instead of dumping raw bytes Print MAC addresses via UnityPrintNumberHex |
| 2026-10-15 | 32fd51ba,99b3103a,bbadd705 | dev | test: drop stubbed avv_uart_ctrl and extend SDMA RX context - avv_uart_send_test_id/get_rx_count/send_done were no-op stubs; remove - them and their call sites from the egress tests. Add dmac/smac/VLAN/ - EtherType/payload fields to avv_sdma_rx_ctx_t for the ingress tests. |
| 2026-10-16 | 57e5320a,4b6fb293,91c05d5f | dev | fix: Modify test cases to cover all traffic classes |
| 2026-10-16 | e8168c76,7af38c05,c35f8563… | dev | Merge branch 'feat/avv_sdma_egress_automation' of github.com:MIPS/swp-sdk-ravendrive-nw into feat/avv_sdma |
| 2026-10-16 | 02aba5f6,c98e7fed,96db351b | dev | fix: add interrupt bitmask helper and update ingress tests for all traffic classes |
| 2026-10-16 | aea9e8f2,ce6c7359,8b9a7dbc | dev | fix: Correct the egress tests by removing the unused variable |
| 2026-10-17 | 086476f5,b7c27a26,65e54afe | dev | fix: update SW_READ_PTR periodically while draining the ingress queue |
| 2026-10-17 | 0720274d,b29c9885,8cf49b0b | dev | fix: define P_N_USED_* and honour UNITY_PRINTF_NO_LOCATION — - Add P_N_USED_ETH_PORTS and P_N_USED_MDIOS definitions. - Use wired PHY counts for the current proFPGA setup. - Fix clean-build failure caused by missing P_N_USED_* macros. - Suppress file:line prefix in TEST_PRINTF when UNITY_PRINTF_NO_LOCATION is  |
| 2026-10-17 | 05242d0e,2f07a0e1,1b332bb8 | dev | fix: predict ingress HW_WRITE_PTR from next descriptor, stop resetting queues |
| 2026-10-18 | 77d96a5d,59d7980f,09ce8cb2… | dev | feat: Add test cases for switch_fdb_entry_remove_table and switch_fdb_entry_remove_cam |
| 2026-10-18 | 642dc489,2868c403,2cfa1d37… | dev | feat: Add test for switch_fdb_capacity_limit |
| 2026-10-18 | 97bf2a7c,a7892f48,f47962ef… | dev | feat: Add tests switch_fdb_insert_table_bank_b and switch_fdb_insert_cam |
| 2026-10-18 | 09548131,8af7b0bd,c775e32f… | dev | feat: ADD test case for switch_fdb_insert_table_bank_a |
| 2026-10-19 | 1430e2d8,6fb96a76,476d0be0… | dev | fix: Follow proper naming conventions for test_names, with proper ID's |
| 2026-10-19 | 132ebe79,bdab0f15,9cacc8a0… | dev | fix: Add helper functions to remove the redundancy in code - Add function `avv_fdb_select_bank` to switch bank - Add function `avv_fdb_flush` to flush both fdb tables - Add function `avv_fdb_rx_frames` to request for frames and also to consume frames or fail after Timeout - Add function `avv_fdb_rx_dropped` to request for frames and return true if no frame received on sdma |
| 2026-10-19 | ac5079bc,d4aba459,118d5fe6… | dev | feat: Add test cases for switch_fdb_cam_persist_bank_switch and switch_fdb_cam_survives_flush - Modify switch_fdb_capacity_limit test to test cam cache independently of banks - Modify TEST_TEARDOWN to flush both banks fdb tables |
| 2026-10-19 | 9fc3a95d,8425df03,550007df | dev | fix: Changes folder name from avv_tests to tests_avv, so as to match the naming pattern of other tests |
| 2026-10-19 | f6df8032,f5ba3b80,b1f8ce03 | dev | fix: Use Proper test_ids and test_names for the test |
| 2026-10-19 | 5d1fdd92,a2a1fa26,8aa9bcea… | dev | feat: add SDMA AVV automation scripts and PHY driver fixes — - Add Python automation scripts for SDMA AVV test execution - Fix PHY driver lookup in cco_phy.c - Use correct PHY-related macros - This commit includes the working SDMA AVV implementation along with its corresponding automation scripts. |
| 2026-10-20 | 6d3caa71,5d812c01,7687d85f… | dev | test: Add test case for SWITCH_AVV_017_switch_learning_duplicate_source_mac |
| 2026-10-20 | 6114641f,38be636b,69c6633d… | dev | test: Add test case for SWITCH_AVV_015_switch_learning_fifo_full |
| 2026-10-20 | ebb9bd13,fa3a3c2f,cbf8eb7b… | dev | test: Add test case for SWITCH_AVV_014_switch_learning_fifo_field_extraction |
| 2026-10-20 | bc8d905e,7cdfa0dc,3dad21b7… | dev | feat: Add test case for SWITCH_AVV_013_switch_learning_fifo_new_source_mac and corresponding automation code |
| 2026-10-20 | 0fd40b7e,3be710f5,964e2597… | dev | test: Add test for SWITCH_AVV_012_switch_fdb_exact_match_same_hash |
| 2026-10-20 | 236b30fa | feat/avv_statistics | Initial Commit |
| 2026-10-22 | 98fdd148,8e5bec70,4a9b3eb3… | dev | fix: Use custom defined api for setting and clearing rules |
| 2026-10-22 | d02d709d,8647455a,5a7e6bd3… | dev | fix: Correct Id's of test, sent over uart |
| 2026-10-22 | 2e391b3b,be32c15c,edcebc0c… | dev | feat: Add test cases for trapping functionality - add switch_trap_ethertype_rule_capacity - add switch_trap_mac_rule_capacity - add switch_trap_vlan_rule_capacity - add switch_trap_ethertype_miss_forwarding - add switch_trap_mac_miss_forwarding - add switch_trap_vlan_miss_forwarding - add switch_trap_all_per_port - add switch_trap_ethertype_rule_remove - add switch_trap_mac_rule_remove - add switch_trap_llc_rule_remo |
| 2026-10-23 | 9e9639fe,84c73338,f7dfd37d… | dev | fix: Remove fdb_prepare and fdb_execute api's already declared in the avv_eth_common.c Use Vid = 1 for testing purposes and update vid2fid mapping |
| 2026-10-23 | 35819f62,7da2d21e,11ab12d8 | dev | fix: Map every vid2fid mapping to zero fid |
| 2026-10-23 | 4576079d,8c299b45,1254823c | dev | feat: Add api's for inserting entry into fdb Add test case for SDMA_AVV_022_sdma_cpu_port_unmarked_fdb_forwarding Change VID from 0 to 1 for accepting tagged frames as tagged |
| 2026-10-24 | de64aba7,c0e98772,ca14dc60… | dev | fix: Move trap constants to avv_trap.h and name both test ports - add AVV_TEST_PORT_1 (PC-facing) and AVV_TEST_PORT_2 (forwarding sink), replace AVV_TEST_PORT and hardcoded port 0 |
| 2026-10-24 | 9253b17c,786e6409,7c17ff58… | dev | test: Add test case for SWITCH_AVV_036_switch_trap_multiple_rule_match |
| 2026-10-24 | a7f29814,f5df49d4,c5c35f6b… | dev | test: Add test for - SWITCH_AVV_032_switch_trap_untagged_aft_untagged_only - SWITCH_AVV_033_switch_trap_untagged_aft_admit_all - SWITCH_AVV_034_switch_trap_untagged_vlan_disabled_aft_untagged_only - SWITCH_AVV_035_switch_trap_untagged_vlan_disabled_aft_admit_all |
| 2026-10-24 | fbff9b6e,7a9a9a8d,a48d1c2f… | dev | feat: Modify avv_trap_recv_cb() to verify the expected frame by a predefined context which is passed into the callback function. - Verifies each frame in the exact sequence as sent by the partner pc |
| 2026-10-24 | 63174a65,0b5cffac,dead3ce3… | dev | fix: Ensure all argements are provided to api's for inserting entry into fdb |
| 2026-10-24 | 205f4087,88e88487,d3fc95ac | dev | fix: Add new script for btc804 - btc804 runs on python version 3.6 and while python on btc805 runs on version 3.10 |
| 2026-10-24 | a35a571e,25c00b5b | feat/avv_rgmii,test/integrate-rel-874_3_007 | feat: Update btc804 test_automation.py for SDMA Ingress/Egress, FDB, and Learning AVV Tests |
| 2026-10-25 | 15aba88b,0c4af01b,25488f7c… | dev | test: Add vlan test group (SWITCH_AVV_037..049, 055..063) — New avv_vlan.c group covering AFT, PVID assignment, priority-tagged frames, the VLAN membership table and egress tagging modes, all observed at the CPU port. Frame requests gain an optional 4th field (vid) via avv_auto_ingress_send_vlan_frames(); btc |
| 2026-10-26 | 423a9295,8253a9f9,70cea32e | dev | fix register read-write tests by modifying the expected values |
| 2026-10-26 | 100b013f | test/integrate-rel-874_3_007 | fix: Apply stashed changes |
| 2026-10-26 | ba093b5f | test/integrate-rel-874_3_007 | Merge branch 'feat/avv_switch' into test/integrate-rel-874_3_007 |
| 2026-10-27 | e710ee30,3be9f0b6,f78ab34a… | dev | fix: Cleanup by adding macros for common things |
| 2026-10-27 | cdf88a97,e89774ff | dev | test: Add test_case for SDMA_AVV_021_sdma_long_duration_rx |
| 2026-10-27 | 8d016470,7dbe1551 | dev | feat: Update test_automation.py file with latest protocol changes |
| 2026-10-28 | 8c13e287,e3eb0c87,653fb68e… | dev | Merge branch 'feat/integrate-rel-874_3_007' into feat-avv/integrate-rel-874_0_007 |
| 2026-10-28 | d76d15a0 | feat/avv_rgmii | tests_avv: release the GMII RX reset of the used ports in avv_port_init — 874_3_007 cco_hw_reset() asserts GMII_RX.CLR on every Ethernet port and only cco_link_status releases it on link-up; the avv init never ran that, so the RX MAC stayed in reset (port dump showed GMII_RX = 1, PHY loopback frames never reached the ingre |
| 2026-10-28 | 992fa861 | feat/avv_rgmii | tests_avv rgmii: add port/PHY register dump and PHY loopback bisect tests — GMII 1G also puts nothing on the wire although the egress TX MAC counts the frames. RGMII_AVV_000 dumps TX_CTRL, RX MAC conf/status/indication, GMII clears, GBL, FMR and the 32 Clause 22 PHY registers; RGMII_AVV_008 puts the PHY in internal loopback  |
| 2026-10-28 | 6deb6f3b | feat/avv_rgmii | tests_avv: make link speed and xMII mode configure-time options, default RGMII 1G — -DAVV_LINK_MBPS=1000/100 and -DAVV_IFACE_GMII=0/1 select the GBL iface/rate, FMR speed and PHY advertisement in avv_init(); RGMII_AVV_001 checks the registers against the selection. Default is RGMII at 1G (full advertisement) to bisect the 100M bring |
| 2026-10-28 | b961d3b4 | feat/avv_rgmii | tests_avv: add rgmii test group (RGMII_AVV_001..007) — Manual (no UART1 automation) egress/ingress tests for AVV_TEST_PORT_1 running RGMII at 100M full duplex: link/GBL/FMR check, egress frame tx / size variation / long duration verified via egress statistics, ingress frame rx / size variation / burst ve |
| 2026-10-28 | 4ec2f132 | feat/avv_rgmii | Port tests_avv to the 874_3_007 driver and import 723_0_005 register maps — - regmaps: import the GRM headers shipped with 1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005 (6 MACsec instances, P_CF_EN=1); the 874_3_007 drop had 2 instances but addresses sized for 6, which tripped the region static asserts in cco.c - cco_phy: register t |
| 2026-10-28 | 7318d38a | feat/avv_rgmii | Merge feat/avv_switch into feat/avv_rgmii (on top of 874_3_007 integration) |
| 2026-10-28 | b5e86ac5 | test/reg-audit-723_0_005 | fix: Align baremetal register tests with 723_0_005 register map Table RAMs are readable in 723 RTL, so test them as RW instead of WO. |
| 2026-10-29 | 03a34b85,d42501c5,73f0002a… | dev | fix: Check RX MAC FIFO_CLEAR_DONE only on ports with a PHY |
| 2026-11-02 | b2f0a1eb,90a43f49,ce9b0c39… | dev | test: Add test to reproduce SDMA ingress frame corruption after queue reset |
| 2026-11-02 | 85ab2a75,ae84a644,a53f2a7d… | dev | fix: Re-enable SWITCH_AVV_005 and SDMA_AVV_009 - Both tests are fixed and verified on TSN release 723_0_005. |
| 2026-11-02 | 8f88013d,54429cac,cfecf6dd… | dev | fix: port AVV tests to the 874_0_007 driver and 723_0_005 register map |
| 2026-11-02 | cedadfdf | dev | fix: Rename AVV_TEST_PORT to AVV_TEST_PORT_1 |
| 2026-11-02 | 0121f106,05b3178f | dev | test: unify automation scripts - replace per-host test_automation.py copies with a shared script - remove redundant SDMA_AVV_008/009/019 egress halt checks |
| 2026-11-03 | d47834d7,45aae9e1,5d594331… | dev | fix: port tests_avv to Bumblebee: bb_soc bring-up, RGMII 100M, 512K uncached SRAM, 9600 UART1 automation |
| 2026-11-03 | 47f8c553,b91bf4c2,a8a5a39c… | dev | Merge branch 'feat/rsoc-v0.4.1' into feat-avv/rsoc |
| 2026-11-03 | c11e3b29,de34f1b7,549d4f2b… | dev | fix: make SDMA_AVV_997 reset corruption deterministic, add trap 998/999, fix PC script |
| 2026-11-04 | 0f4e0950 | dev | fix: initialise the STB timer via TIME_init() instead of a raw register read-write |
| 2026-11-05 | 001693ee,562df308,ffd57320… | dev | feat: Enable dual port operation - Protocol: frame requests and return count commands now send the FPGA port - sdma 008/009: wait for the halted queue to drain before reset, following the reset procedure told by comcores |
| 2026-11-12 | 9623b97f,45ff2fa9 | avv_switch,feat/avv_switch_zebu | temp commit |
| 2026-11-16 | 9315621e | avv_switch,feat/avv_switch_zebu | tests_avv: switch to the renamed soc API, drop stale bb_soc files — The 874_3_007 integrate branch renamed the Bumblebee SoC layer from bb_soc.* / target bb_soc / bb_soc_*() to soc.* / target soc / soc_*(). The merge kept both copies but only builds the new one, so the tests_avv configure failed on the bb_soc target. |
| 2026-11-16 | 41a18a63 | avv_switch,feat/avv_switch_zebu | tests_baremetal: restore test_phy.h dropped by mistake in 653fb68e |
| 2026-11-16 | a54fb400 | avv_switch,feat/avv_switch_zebu | Merge remote-tracking branch 'origin/feat/zfsoc-testing' into feat/avv_switch_zebu |
| 2026-11-16 | 2aabfaf8 | avv_switch,feat/avv_switch_zebu | Merge remote-tracking branch 'origin/feat/integrate-rel-874_3_007' into feat/avv_switch_zebu |
| 2026-11-17 | b8a4bdde | feat/regression-testing-rsoc,origin/feat/regression-testing-rsoc,regression-testing-rsoc | fix: Increase test timeout t0 1000secs. |
| 2026-11-17 | 978d75ba | feat/regression-testing-rsoc,origin/feat/regression-testing-rsoc,regression-testing-rsoc | feat: Enable regression testing for RSOC - Add new tests_avv-nw.test.yaml file for networking AVV tests - Update uart baudrate from 115200 to 9600 for RSOC testing in the pre-existing yaml files |
| 2026-11-18 | 41a87c8c,2d13e117,0198d98f… | dev | feat: Add test for SDMA_AVV_997_sdma_ingress_queue_reset_frame_corruption_eg_2, inorder to produce test_corruption in deterministic way. — SDMA_AVV_997 sdma_ingress_queue_reset_frame_corruption_eg_2 |
| 2026-11-18 | 688cd33e,c9995a86,9e4d93ca… | dev | test: add SWITCH_AVV_996 reproducer for the CAN gateway multicast echo — SWITCH_AVV_996 switch_gateway_multicast_echo |
| 2026-11-18 | af944c58,b98ed070,e5f6f22b | dev | feat: set up SDMA queues for every used ETH port in avv_sdma_init() |
| 2026-11-18 | 7cec1cf3,26c57dd3,741e182c | dev | test: add FMR mirroring tests SWITCH_AVV_098..102 — SWITCH_AVV_098 fmr_rx_mirroring_single_port SWITCH_AVV_099 fmr_rx_mirroring_multiple_ports SWITCH_AVV_100 fmr_tx_mirroring_single_port SWITCH_AVV_101 fmr_tx_mirroring_multiple_ports SWITCH_AVV_102 fmr_combined_rx_tx_mirroring |
| 2026-11-18 | 4d7e022c,91318a92,00bf7d03 | dev | test: add FMR group with forwarding disable and CPU bypass tests — SWITCH_AVV_093 fmr_non_cpu_forwarding_disable_enable SWITCH_AVV_094 fmr_cpu_traffic_forwarding_bypass fmr_ctf_forwarding_all_tcs |
| 2026-11-18 | 6d38daf2,d91df2e5,92ab7a58 | dev | test: renumber VLAN tests and add VLAN flood and FID tests — SWITCH_AVV_037 -> 038 switch_vlan_accept_tagged_tagged_only SWITCH_AVV_038 -> 039 switch_vlan_drop_untagged_tagged_only SWITCH_AVV_039 -> 040 switch_vlan_drop_tagged_untagged_only SWITCH_AVV_040 -> 041 switch_vlan_accept_untagged_untagged_only SWITCH |
| 2026-11-18 | c7302e8c,b2052dfa,c996d95a | dev | fix: drop the redundant 32-bit mask before the hash bucket mask |
| 2026-11-18 | efefcf12,7041ef85,69a0e3ff | dev | test: add FDB aging and bank switch tests SWITCH_AVV_035..037 — SWITCH_AVV_035 switch_aging_seen_bit_update SWITCH_AVV_036 switch_aging_dual_bank_operation SWITCH_AVV_037 switch_bank_switch_operation |
| 2026-11-18 | d4058ec2,f7c44d17,31d53cef | dev | fix: run tests_avv on SDMA instance 1 (switch port 5) |
| 2026-11-18 | fb7db0f6,d1dd5d87,517e1f93 | dev | test: add forwarding and flooding tests SWITCH_AVV_026..034 — SWITCH_AVV_026 switch_unicast_known_forwarding SWITCH_AVV_027 switch_unicast_unknown_flood_port_mask SWITCH_AVV_028 switch_unicast_unknown_flood_disabled_drop SWITCH_AVV_029 switch_multicast_known_forwarding SWITCH_AVV_030 switch_multicast_unknown_fl |
| 2026-11-18 | 82ca5117,5e232ae8,52340e7c | dev | test: add FDB hash tests SWITCH_AVV_019..021 — SWITCH_AVV_019 switch_hash_generation SWITCH_AVV_020 switch_hash_configuration_mismatch SWITCH_AVV_021 switch_hash_simple_ignores_vid2fid |
| 2026-11-18 | 9192cb9b,9c9247f4,26a5c2b0 | dev | test: renumber trap tests to SWITCH_AVV_069..086 — SWITCH_AVV_019 -> 069 switch_trap_ethertype_rule_capacity SWITCH_AVV_020 -> 070 switch_trap_mac_rule_capacity SWITCH_AVV_021 -> 071 switch_trap_llc_rule_capacity SWITCH_AVV_022 -> 072 switch_trap_vlan_rule_capacity SWITCH_AVV_023 -> 073 switch_trap_e |
| 2026-11-18 | 0b95c7ab,48cb928b,a12a76f3 | dev | test: add SWITCH_AVV_016 learning mac move update |
| 2026-11-19 | caa8a436,32f4f19a,5f40d66f | dev | refactor: Change core clock frequency from 8MHz to 10 MHz for new RSoC release - bb_release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx |
| 2026-11-19 | 66e40e5d,a5a61c1b | dev | test: re-enable the ethertype trap tests so the known failures show up in the run |
| 2026-11-19 | b404ab97,89698c67 | dev | fix: Update test SWITCH_AVV_086_switch_trap_multiple_rule_match, to match trapping priority with updated documented priority in release 723_0_006 of TSN Switch |
| 2026-11-19 | 75598c5b,b5e2ea08 | dev | refactor: Update test to simulate the mac move for multiple times and make sure switch detects every time |
| 2026-11-19 | 903a16f1,6a0a46f8 | dev | fix: drain port B's SDMA queue in SWITCH_AVV_016 so its frames do not leak into later tests |
| 2026-11-19 | da6ebc9e,3a836800,0aea765a… | dev | fix: Comment out tests with the bugs - SDMA_AVV_016_sdma_ingress_disabled_queue - SDMA_AVV_997_sdma_ingress_queue_reset_frame_corruption - SDMA_AVV_997_sdma_ingress_queue_reset_frame_corruption_eg_2 - All the above tests reset the SDMA ingress, which will lead to packet corruption in further tests |
| 2026-11-19 | 4dae9517,da0ce5c5,f9079d27… | dev | fix: count gateway echo frames with the inbound capture filter instead of dropping own-SA frames |
| 2026-11-23 | 35758bb3,53654c11 | dev | test: Renumber test ID's to match the BB_SDK_AVV test plan sheet |
| 2026-11-23 | 2a6dd20d,526330a1 | dev | test: configure both LLC trap slots in SWITCH_AVV_071 |
| 2026-11-24 | b53a2492,64d83cc1 | dev | test: Add test for SDMA_AVV_011_sdma_ingress_interrupt_generation |
| 2026-11-24 | 5fb2e54f,dfc17385 | dev | test: Add test for baremetal RX throughput — temp commit |
| 2026-11-25 | e7aba11c,36442b6d | dev | refactor: Increase ctf frames count to 10000 per traffic class |
| 2026-11-25 | 23bb3a1a,5f21fe4f | dev | test: Add robustness tests for SDMA - SDMA_AVV_024_sdma_long_duration_tx_rx - SDMA_AVV_025_sdma_all_ports_simultaneous_rx - SDMA_AVV_026_sdma_all_ports_simultaneous_tx |
| 2026-12-02 | c11b747f,0d253271 | dev | fix: Remove obsolete statistics tests and fix two test bugs - Remove SWITCH_AVV_110_switch_stats_rx_core_reset_zero and SWITCH_AVV_125_switch_stats_tx_core_reset_zero, renumber the remaining test IDs to match the test plan - SWITCH_AVV_121: force the PHY loopback to the negotiated speed, full duplex, so it no longer drops to any other speed - SWITCH_AVV_123: drain the SDMA queue after each MTU check so the forwarded  |
| 2026-12-02 | f4c06fc5,659bb5da | dev | refactor: Replace TEST_PRINTF with TEST_LOG_ERROR/INFO/DEBUG in AVV tests |
| 2026-12-02 | bff758ba,7aa291ba | dev | fix: Restore changes lost during rebase onto dev |
| 2026-12-02 | ffc304f9,88d818cb | dev | refactor: Update AVV initialization to use PHY link status and resolved speeds - Check PHY link up for each ethernet ports - Apply PHY resolved speed for GBL and FMR speeds for connected ethernet ports - Keep FMR speed of CPU ports at 1G (reset value) |
| 2026-12-02 | 11c766b3,bd63e755 | dev | refactor: Clean up AVV test code style and comments - Split long nested statements into multiple statements - Shorten the comments to one plain line |
| 2026-12-02 | f7ad91c8,691d9b74 | dev | test: Add test for ingress, egress and queue statistics counters for TSN Switch - SWITCH_AVV_110_switch_stats_rx_core_reset_zero - SWITCH_AVV_111_switch_stats_rx_clear_all - SWITCH_AVV_112_switch_stats_rx_byte_eth - SWITCH_AVV_113_switch_stats_rx_byte_sdma - SWITCH_AVV_114_switch_stats_rx_ucast_eth - SWITCH_AVV_115_switch_stats_rx_ucast_sdma - SWITCH_AVV_116_switch_stats_rx_mcast_eth - SWITCH_AVV_117_switch_stats_rx_ |
| 2026-12-03 | 821d1eb2,fee2c307 | dev | fix: Use cco_stats_clear_port_stats api for clearing counters, insteading directly reading and writing registers |
| 2026-12-03 | e34a1c5d,14e3c72d | dev | fix: Remove unrelated file changes |
| 2026-12-03 | a1bcbf8b,ec732ec4 | dev | fix: Comment out failing(flaky) test from the SDMA test group |
| 2026-12-03 | 13416695,635aeec8 | dev | fix: Make benchmark tests available accross platforms PSoc and RSoc |
| 2026-12-03 | 1956c1c6 | feat/avv_switch_backup,feat/zebu-networking-bringup-backup | Merge branch 'dev' into feat/avv_switch |
| 2026-12-04 | ecbaca12,b84e81c6 | dev | fix: Renumber each tests with correct id's |
| 2026-12-04 | dfdbb4d8,969a3e9b | dev | refactor: Change SDMA instance from 1 to 0 |
| 2026-12-04 | 55d7de3b,e279eb82 | dev | test: Add test for FMR test cases - SWITCH_AVV_096_fmr_mirror_destination_port_rotation - SWITCH_AVV_098_fmr_ctf_rx_mirroring_interaction - SWITCH_AVV_099_fmr_ctf_tx_mirroring_interaction - SWITCH_AVV_100_fmr_rx_mirroring_with_forwarding_disabled - SWITCH_AVV_101_fmr_tx_mirroring_with_forwarding_disabled - SWITCH_AVV_995_fmr_mirroring_with_mirror_port_forwarding_disabled |
| 2026-12-09 | e3b8651c,af1c6fb7 | dev | fix: Clean up AVV benchmark timing and capture window - Time avv_bench_rx/tx with TIME_* APIs, wait for the first rx frame and bound the tx drain - Start tshark 1 s into the bench_002 stream on the PC instead of delaying the board - Fix bench_002 Mbit/s fraction and drop the bench_001 loss figure |
| 2026-12-09 | f49e737e,d62ac547 | dev | fix: Count ETH_SS init failure as a test failure in AVV run |
| 2026-12-09 | 7804af84,bdf00f15 | dev | fix: Derive AVV CPU port from CCO_CFG_SDMA_MGMT_INSTANCE_IDX |
| 2026-12-09 | 26c8b6d8,b1dfc288 | dev | fix: Restore default PHY driver flags and drop duplicate DP83865 entries |
| 2026-12-09 | 2bf58a15 | feat/avv_switch_backup,feat/zebu-networking-bringup-backup | fix: Drop hardcoded bumblebee clock macros so Zebu uses CONFIG_SOC_CLK_HZ |
| 2026-12-14 | 8b6cbd60,93977caf | dev | fix: Use TEST_LOG_* and %u for all AVV test prints |
| 2026-12-15 | 2a0cac1f,35a3a06a | feat/zebu-networking-bringup-backup,origin/test/zebu-avv-runs,test/zebu-avv-runs | Revert "test: Run only the 10 ZeBu basic tests with 8 KB SDMA queues" — This reverts commit 870612a07c0d580a55620cc546326e1f754cb60e. |
| 2026-12-15 | e2f772ec,870612a0 | feat/zebu-networking-bringup-backup,origin/test/zebu-avv-runs,test/zebu-avv-runs | test: Run only the 10 ZeBu basic tests with 8 KB SDMA queues |
| 2026-12-15 | 16317905,3b964f8d | feat/zebu-networking-bringup-backup,origin/test/zebu-avv-runs,test/zebu-avv-runs | feat: ZeBu networking bring-up for AVV tests - ZeBu PHYs on MDIO bus 0 at 0..2 - FW DONE ends the ZeBu run |
| 2026-12-15 | 03ddabd4 | dev | refactor: Group TI PHY drivers to avoid reordering changes |
| 2026-12-28 | 3ed2b407 | feat/avv_switch,feat/diag-bringup-recv,feat/psfp-avv,origin/feat/avv_switch,origin/feat/di | fix: Fix bench_002 tx throughput measurement -Read PC capture bytes/frames via the nic result handshake and account for FCS so Mbit/s matches what tshark actually saw. |
| 2026-12-29 | 95cda0df | feat/diag-bringup-recv,origin/feat/diag-bringup-recv | feat: Add support for the recv functionality for diag_test bringup command |
| 2026-12-29 | aa1c589a | feat/avv_switch,feat/psfp-avv,origin/feat/avv_switch | feat: Add support generating 3 different Elf's under the AVV test preset - tests_avv_all: SOC_SRAM0_CACHEABLE=0, SDMA queues in the SRAM and runs the full suite (including benchmark). - tests_avv_bench_sram: SOC_SRAM0_CACHEABLE=0, SDMA queues in the SRAM but runs only the benchmark group. - tests_avv_bench_tcm: AVV_SDMA_BUF_IN_TCM=1 moves the SDMA queues to DTCM and SOC_SRAM0_CACHEABLE=1 and runs only the benchmark g |
| 2026-12-29 | 70300058 | feat/avv_switch,feat/diag-bringup-recv,feat/psfp-avv,origin/feat/avv_switch,origin/feat/di | feat: Add support for running benchmark tests by placing SDMA queue's in TCM's |
| 2026-12-30 | 7275199e | feat/avv_switch,origin/feat/avv_switch | feat: Add test for PSFP functionality - SWITCH_AVV_138_switch_cb_insert_hash_table - SWITCH_AVV_139_switch_cb_insert_cam - SWITCH_AVV_140_switch_cb_capacity_limit - SWITCH_AVV_141_switch_cb_remove_hash_table - SWITCH_AVV_142_switch_cb_remove_cam - SWITCH_AVV_143_switch_qci_sti_insert_pcp - SWITCH_AVV_144_switch_qci_sti_capacity_limit - SWITCH_AVV_145_switch_qci_sti_remove - SWITCH_AVV_146_switch_qci_sti_sfi_id_vld -  |
| 2026-12-30 | 8a50a453 | stash/unreachable | WIP on feat/psfp-avv: aa1c589a feat: Add support generating 3 different Elf's under the AVV test preset - tests_avv_all: SOC_SRAM0_CACHEABLE=0, SDMA queues in the SRAM and runs the full suite (including benchmark). - tests_avv_bench_sram: SOC_SRAM0_CACHEABLE=0, SDMA queues in the SRAM but runs only the benchmark group. - tests_avv_bench_tcm: AVV_SDMA_BUF_IN_TCM=1 moves the SDMA queues to DTCM and SOC_SRAM0_CACHEABLE= |
| 2026-12-30 | 9be252f2 | stash/unreachable | index on feat/psfp-avv: aa1c589a feat: Add support generating 3 different Elf's under the AVV test preset - tests_avv_all: SOC_SRAM0_CACHEABLE=0, SDMA queues in the SRAM and runs the full suite (including benchmark). - tests_avv_bench_sram: SOC_SRAM0_CACHEABLE=0, SDMA queues in the SRAM but runs only the benchmark group. - tests_avv_bench_tcm: AVV_SDMA_BUF_IN_TCM=1 moves the SDMA queues to DTCM and SOC_SRAM0_CACHEABL |

### 1.6 Tests in the repo (code) — test ID → name → file
Counts in current `feat/avv_switch` HEAD (`TEST(...)` blocks): `avv_fdb.c` 25, `avv_learning.c` 5, `avv_trap.c` 20, `avv_vlan.c` 29, `avv_fmr.c` 14, `avv_statistics.c` 28 (27 run; one SWITCH_AVV_115 variant under `#if 0` "port AVV_TEST_PORT_1 cabled to port AVV_TEST_PORT_2"), `avv_psfp.c` 14, `avv_sdma_egress.c` 11, `avv_sdma_ingress.c` 14, `switch_benchmark.c` 2 → 162 TEST blocks. `avv_main.c` runs groups sdma_egress, sdma_ingress, fdb, learning, trap, vlan, fmr, statistics, psfp, benchmark. Commented-out runner lines: SDMA_AVV_017 sdma_ingress_disabled_queue, SDMA_AVV_997 (both variants), SDMA_AVV_026 sdma_all_ports_simultaneous_tx. Reproducer (99x) IDs: SWITCH_AVV_995 fmr_mirroring_with_mirror_port_forwarding_disabled (commit 55d7de3b; in HEAD it is SWITCH_AVV_102), SWITCH_AVV_996 switch_gateway_multicast_echo, SWITCH_AVV_998 switch_trap_ethertype_vlan_priority_bug, SDMA_AVV_997 ×2. Note: code statistics IDs from tx onward are offset by +2 vs the test-plan sheet (e.g. code 119 tx_clear_all = sheet 117; code 134 q_flood_per_port = sheet 132); PSFP 149/150 in code are named `_policed` (sheet still `_exempt`).

| Test ID | Name | File (group) | Description (header comment, truncated) |
|---|---|---|---|
| SWITCH_AVV_004 | switch_fdb_insert_table_bank_a | avv_fdb.c (fdb) | Verify successful insertion of an FDB entry into the selected FDB table in Bank A. |
| SWITCH_AVV_005 | switch_fdb_insert_table_bank_b | avv_fdb.c (fdb) | Verify successful insertion of an FDB entry into the selected FDB table in Bank B. |
| SWITCH_AVV_006 | switch_fdb_insert_cam | avv_fdb.c (fdb) | Verify successful insertion of an FDB entry into the CAM cache. |
| SWITCH_AVV_007 | switch_fdb_capacity_limit | avv_fdb.c (fdb) | Verify FDB tables and CAM cache accept entries up to their maximum supported capacity (2 FDB Tables + CAM Cache = 516 entries in total) with |
| SWITCH_AVV_008 | switch_fdb_entry_remove_table | avv_fdb.c (fdb) | Verify successful removal of an entry from an FDB hash table. |
| SWITCH_AVV_009 | switch_fdb_entry_remove_cam | avv_fdb.c (fdb) | Verify successful removal of an entry from the CAM cache. |
| SWITCH_AVV_010 | switch_fdb_cam_persist_bank_switch | avv_fdb.c (fdb) | Insert an entry into the CAM cache, toggle the active bank (A→B and B→A), and verify the CAM entry is still present and resolvable after eac |
| SWITCH_AVV_011 | switch_fdb_cam_survives_flush | avv_fdb.c (fdb) | Insert entries into both a bank table and CAM, flush only the bank table, and verify the CAM entries remain intact. |
| SWITCH_AVV_012 | switch_fdb_exact_match_same_hash | avv_fdb.c (fdb) | Insert an FDB entry with a known hash index and verify that FDB lookup performs an exact MAC address match rather than relying solely on the |
| SWITCH_AVV_018 | switch_hash_generation | avv_fdb.c (fdb) | Verify hash values generated by hardware match the configured hash algorithm for MAC+FID lookup keys. |
| SWITCH_AVV_019 | switch_hash_configuration_mismatch | avv_fdb.c (fdb) | Verify forwarding lookups fail when software and hardware are configured with different hash types. |
| SWITCH_AVV_020 | switch_hash_simple_ignores_vid2fid | avv_fdb.c (fdb) | Verify Simple hash ignores vid-2-fid mapping. |
| SWITCH_AVV_021 | switch_unicast_known_forwarding | avv_fdb.c (fdb) | Verify a known unicast frame (FDB hit) is forwarded exclusively to the learned destination port, never flooded. |
| SWITCH_AVV_022 | switch_unicast_unknown_flood_port_mask | avv_fdb.c (fdb) | Verify unknown unicast frames are flooded to exactly the ports set in the configured flood destination port mask, across multiple different  |
| SWITCH_AVV_023 | switch_unicast_unknown_flood_disabled_drop | avv_fdb.c (fdb) | Verify unknown unicast frames are dropped (not forwarded anywhere) when flooding is disabled. |
| SWITCH_AVV_024 | switch_multicast_known_forwarding | avv_fdb.c (fdb) | Verify a frame to a known multicast address is forwarded only to the ports in its configured multicast-group port mask, and no others. |
| SWITCH_AVV_025 | switch_multicast_unknown_flood_port_mask | avv_fdb.c (fdb) | Verify unknown multicast frames are flooded to exactly the ports set in the configured multicast flood destination port mask, across multipl |
| SWITCH_AVV_026 | switch_broadcast_flood_port_mask | avv_fdb.c (fdb) | Verify broadcast frames are flooded to exactly the ports set in the configured flood destination port mask, across multiple different mask c |
| SWITCH_AVV_027 | switch_broadcast_cpu_override | avv_fdb.c (fdb) | Verify that when the broadcast-to-CPU bit is set, broadcast frames are forwarded only to the CPU port, regardless of the configured flood de |
| SWITCH_AVV_028 | switch_multicast_cpu_override | avv_fdb.c (fdb) | Verify that when the multicast-to-CPU bit is set, multicast frames are forwarded only to the CPU port, regardless of the configured multicas |
| SWITCH_AVV_029 | switch_multicast_unknown_flood_disabled_independent | avv_fdb.c (fdb) | Verify unknown multicast frames are dropped when multicast flooding is disabled, while unknown unicast frames continue to flood normally. |
| SWITCH_AVV_030 | switch_aging_seen_bit_update | avv_fdb.c (fdb) | Verify FDB lookup activity updates the aging indication for recently seen dynamic entries. |
| SWITCH_AVV_031 | switch_aging_dual_bank_operation | avv_fdb.c (fdb) | Verify aging operates correctly across both aging banks and entries are aged consistently after bank switching. |
| SWITCH_AVV_032 | switch_bank_switch_operation | avv_fdb.c (fdb) | Verify software can populate the inactive bank while switch hardware continues operation to the active bank without loss of forwarding funct |
| SWITCH_AVV_996 | switch_gateway_multicast_echo | avv_fdb.c (fdb) | RTL bug reproducer: the CAN gateway on port P_N_ETH_PORTS echoes every multicast and broadcast it receives back into the switch, which flood |
| SWITCH_AVV_086 | fmr_non_cpu_forwarding_disable_enable | avv_fmr.c (fmr) | Verify that non-CPU traffic is not forwarded when disable_forwarding is set for a port and that normal forwarding resumes after clearing the |
| SWITCH_AVV_087 | fmr_cpu_traffic_forwarding_bypass | avv_fmr.c (fmr) | Verify that CPU-originated traffic continues to be forwarded even when non-CPU forwarding is disabled on the destination port. |
| - | fmr_ctf_forwarding_all_tcs | avv_fmr.c (fmr) | Dummy check that cut-through forwarding transfers frames at all: CTF on for every traffic class and for ingress port AVV_TEST_PORT_1, one fr |
| SWITCH_AVV_091 | fmr_rx_mirroring_single_port | avv_fmr.c (fmr) | Verify that frames received on a selected source port are mirrored to the configured mirror destination port. |
| SWITCH_AVV_092 | fmr_rx_mirroring_multiple_ports | avv_fmr.c (fmr) | Verify that frames received on multiple selected source ports are mirrored to the configured mirror destination port. |
| SWITCH_AVV_093 | fmr_tx_mirroring_single_port | avv_fmr.c (fmr) | Verify that frames transmitted from a selected source port are mirrored to the configured mirror destination port. |
| SWITCH_AVV_094 | fmr_tx_mirroring_multiple_ports | avv_fmr.c (fmr) | Verify that frames transmitted from multiple selected source ports are mirrored to the configured mirror destination port. |
| SWITCH_AVV_095 | fmr_combined_rx_tx_mirroring | avv_fmr.c (fmr) | Verify that both received and transmitted frames are mirrored simultaneously when RX and TX mirroring are enabled together. |
| SWITCH_AVV_096 | fmr_mirror_destination_port_rotation | avv_fmr.c (fmr) | Verify that mirrored traffic is redirected to the configured mirror destination port and that each available port can successfully operate a |
| SWITCH_AVV_098 | fmr_ctf_rx_mirroring_interaction | avv_fmr.c (fmr) | Verify that frames forwarded using Cut-Through mode are correctly mirrored when RX mirroring is enabled. |
| SWITCH_AVV_099 | fmr_ctf_tx_mirroring_interaction | avv_fmr.c (fmr) | Verify that frames forwarded using Cut-Through mode are correctly mirrored when TX mirroring is enabled. |
| SWITCH_AVV_100 | fmr_rx_mirroring_with_forwarding_disabled | avv_fmr.c (fmr) | Verify that frames received on a port configured for RX mirroring reach the mirror destination port when disable_forwarding is set, first on |
| SWITCH_AVV_101 | fmr_tx_mirroring_with_forwarding_disabled | avv_fmr.c (fmr) | Verify that frames forwarded to a port configured for TX mirroring reach the mirror destination port when disable_forwarding is set, first o |
| SWITCH_AVV_102 | fmr_mirroring_with_mirror_port_forwarding_disabled | avv_fmr.c (fmr) | Verify that no mirrored copy reaches the mirror destination port when disable_forwarding is set on that port, first with RX mirroring and th |
| SWITCH_AVV_013 | switch_learning_fifo_new_source_mac | avv_learning.c (learning) | Verify newly observed Source MAC+VID entries generate a learning event and are reported through the Learning FIFO. |
| SWITCH_AVV_014 | switch_learning_fifo_field_extraction | avv_learning.c (learning) |  |
| SWITCH_AVV_015 | switch_learning_fifo_full | avv_learning.c (learning) | Verify learning fifo gets full after storing 16 entries and Full bit is set. Any further new entries are not learned. |
| SWITCH_AVV_016 | switch_learning_mac_move_update | avv_learning.c (learning) | Verify that when a previously learned MAC+VID is received on a different ingress port, the existing FDB entry is updated to the new port and |
| SWITCH_AVV_017 | switch_learning_duplicate_source_mac | avv_learning.c (learning) | Verify repeated frames from an already learned Source MAC+VID do not generate redundant learning events. |
| SWITCH_AVV_138 | switch_cb_insert_hash_table | avv_psfp.c (psfp) | Verify a CB entry inserted at its software-computed bucket in Table 0 and, separately, in Table 1 is hit: a frame matching the rule incremen |
| SWITCH_AVV_139 | switch_cb_insert_cam | avv_psfp.c (psfp) | Verify a CB entry inserted into each CAM slot (0–3) is hit with both hash tables empty: a frame matching the rule increments the mapped SFI  |
| SWITCH_AVV_140 | switch_cb_capacity_limit | avv_psfp.c (psfp) | Verify the CB lookup engine holds 516 entries (Table 0: 256 buckets, Table 1: 256 buckets, CAM: 4 slots) and one frame per entry increments  |
| SWITCH_AVV_141 | switch_cb_remove_hash_table | avv_psfp.c (psfp) | Verify a CB entry removed from Table 0 and, separately, from Table 1 is no longer hit: the frame before removal increments SFI filter_match  |
| SWITCH_AVV_142 | switch_cb_remove_cam | avv_psfp.c (psfp) | Verify a CB entry removed from each CAM slot (0–3) is no longer hit: the frame before removal increments SFI filter_match by 1, and the same |
| SWITCH_AVV_143 | switch_qci_sti_insert_pcp | avv_psfp.c (psfp) | Verify 8 STI entries for one stream handle (PCP 0–7, each mapped to a distinct SFI) route a frame tagged with each PCP only to its own SFI:  |
| SWITCH_AVV_144 | switch_qci_sti_capacity_limit | avv_psfp.c (psfp) | Verify the STI table holds 2048 entries (256 stream handles × PCP 0–7) and one frame per stream handle/PCP pair increments the mapped SFI fi |
| SWITCH_AVV_145 | switch_qci_sti_remove | avv_psfp.c (psfp) | Verify an STI entry rewritten with SFI_ID_VLD = 0 is removed: the frame before removal increments the mapped SFI filter_match by 1, and the  |
| SWITCH_AVV_146 | switch_qci_sti_sfi_id_vld | avv_psfp.c (psfp) | Verify SFI filter_match increments only when the STI entry has SFI_ID_VLD = 1: with SFI_ID_VLD = 0 and SFI_ID pointing to a configured SFI,  |
| SWITCH_AVV_147 | switch_tpu_stream_parameter_table_read | avv_psfp.c (psfp) | Verify the read-only Stream Parameter Table registers read their expected values: MaxStreamFilterInstances = 256, MaxStreamGateInstances = 4 |
| SWITCH_AVV_148 | switch_tpu_enable | avv_psfp.c (psfp) | Verify PSFP policing is applied only when CFG_TPU.EN = 1, using streams set up to be dropped at max SDU, at the stream gate and at the flow  |
| SWITCH_AVV_149 | switch_tpu_trapped_frame_policed | avv_psfp.c (psfp) | Verify PSFP applies to frames the switch traps to the CPU: with a stream whose SFI MaxSDUSize is below the frame size, a matching frame trap |
| SWITCH_AVV_150 | switch_tpu_cpu_port_ingress_policed | avv_psfp.c (psfp) | Verify PSFP applies to frames received on a CPU port: with a stream whose SFI MaxSDUSize is below the frame size, a matching frame sent from |
| SWITCH_AVV_151 | switch_sfi_insert | avv_psfp.c (psfp) | Verify an SFI entry written to the SFI table takes effect on the frames of its stream. Its MaxSDUSize is set to 100 bytes to show this: a 64 |
| SDMA_AVV_004 | sdma_egress_frame_tx | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_005 | sdma_egress_frame_size_variation | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_006 | sdma_egress_queue_wraparound | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_007 | sdma_egress_disabled_queue | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_008 | sdma_halt_q_egress_fault | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_009 | sdma_halt_q_egress_fault_recovery | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_019 | sdma_self_port_loopback | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_020 | sdma_cpu_port_misconfiguration_drop | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_023 | sdma_cpu_port_unmarked_fdb_forwarding | avv_sdma_egress.c (sdma_egress) | Verify that when the SDMA port is not marked as CPU port in the frame parser (d74_frame_parser.CFG_CPU_PORT), a frame transmitted from SDMA  |
| SDMA_AVV_021 | sdma_long_duration_tx | avv_sdma_egress.c (sdma_egress) |  |
| SDMA_AVV_026 | sdma_all_ports_simultaneous_tx | avv_sdma_egress.c (sdma_egress) | Verify that every egress queue of every port can be filled by hand while SW_WRITE_PTR is held back and then released all at once, several ro |
| SDMA_AVV_010 | sdma_ingress_polling | avv_sdma_ingress.c (sdma_ingress) | Verify successful reception of frames across supported frame sizes including minimum, typical, and maximum frame lengths. |
| SDMA_AVV_011 | sdma_ingress_interrupt_generation | avv_sdma_ingress.c (sdma_ingress) | Verify that a frame landing in any ingress queue of either test port raises the SDMA ingress interrupt exactly once, the pending bit names t |
| SDMA_AVV_012 | sdma_ingress_frame_rx | avv_sdma_ingress.c (sdma_ingress) | Verify SDMA hardware correctly writes received frame data into memory buffers and updates queue status and hardware write pointer registers  |
| SDMA_AVV_013 | sdma_ingress_queue_exhaustion | avv_sdma_ingress.c (sdma_ingress) | Verify that SDMA ingress queue drops new incoming frames when |
| SDMA_AVV_014 | sdma_ingress_queue_recovery | avv_sdma_ingress.c (sdma_ingress) | Verify that SDMA ingress queue starts accepting new incoming |
| SDMA_AVV_015 | sdma_ingress_frame_size_variation | avv_sdma_ingress.c (sdma_ingress) | Verify successful reception of frames across supported frame sizes including minimum, typical, and maximum frame lengths. |
| SDMA_AVV_016 | sdma_ingress_queue_wraparound | avv_sdma_ingress.c (sdma_ingress) | Verify correct reception of frames that span the end of the ingress queue buffer and continue at the beginning of the circular queue. |
| SDMA_AVV_017 | sdma_ingress_disabled_queue | avv_sdma_ingress.c (sdma_ingress) | Verify incoming frames are not accepted by SDMA when the ingress queue is disabled. |
| SDMA_AVV_018 | sdma_ingress_correct_descriptor | avv_sdma_ingress.c (sdma_ingress) | Verify that SDMA hardware correctly writes frame descriptors to the ingress queue and that both descriptor fields indicating frame length co |
| SDMA_AVV_022 | sdma_long_duration_rx | avv_sdma_ingress.c (sdma_ingress) |  |
| SDMA_AVV_024 | sdma_long_duration_tx_rx | avv_sdma_ingress.c (sdma_ingress) | Verify that the SDMA sends and receives at the same time on every traffic class of every port without losing a frame in either direction. |
| SDMA_AVV_025 | sdma_all_ports_simultaneous_rx | avv_sdma_ingress.c (sdma_ingress) | Verify that every ingress queue of every port can hold a burst arriving on all ports and classes at once and is then drained one after anoth |
| SDMA_AVV_997 | sdma_ingress_queue_reset_frame_corruption | avv_sdma_ingress.c (sdma_ingress) | Reproduce the SDMA ingress frame corruption that follows a queue reset: 32 rounds of sdma_hal_reset_queue() followed by one max-size frame.  |
| SDMA_AVV_997 | sdma_ingress_queue_reset_frame_corruption_eg_2 | avv_sdma_ingress.c (sdma_ingress) | Deterministic one-shot reproducer of the queue reset frame corruption. Must run first after a bitfile load with no other ingress traffic. 60 |
| SWITCH_AVV_105 | switch_stats_rx_clear_all | avv_statistics.c (statistics) | Verify that writing CLEAR_ALL 1 then 0 zeroes the ingress statistics counters of all ports, and that counting resumes after the clear. |
| SWITCH_AVV_106 | switch_stats_rx_byte_eth | avv_statistics.c (statistics) | Verify that the RX byte count of an Ethernet port increases by the frame length including FCS for N frames received from the link partner. |
| SWITCH_AVV_107 | switch_stats_rx_byte_sdma | avv_statistics.c (statistics) | Verify that the RX byte count of an SDMA port increases by the frame length for N frames transmitted from SDMA into the switch. |
| SWITCH_AVV_108 | switch_stats_rx_ucast_eth | avv_statistics.c (statistics) | Verify that N unicast frames received on an Ethernet port increase the unicast count by N, with the multicast and broadcast counts unchanged |
| SWITCH_AVV_109 | switch_stats_rx_ucast_sdma | avv_statistics.c (statistics) | Verify that N unicast frames sent from SDMA increase the unicast count of the SDMA port by N, with the multicast and broadcast counts unchan |
| SWITCH_AVV_110 | switch_stats_rx_mcast_eth | avv_statistics.c (statistics) | Verify that N multicast frames received on an Ethernet port increase the multicast count by N, with the unicast and broadcast counts unchang |
| SWITCH_AVV_111 | switch_stats_rx_mcast_sdma | avv_statistics.c (statistics) | Verify that N multicast frames sent from SDMA increase the multicast count of the SDMA port by N, with the unicast and broadcast counts unch |
| SWITCH_AVV_112 | switch_stats_rx_bcast_eth | avv_statistics.c (statistics) | Verify that N broadcast frames received on an Ethernet port increase the broadcast count by N, with the unicast and multicast counts unchang |
| SWITCH_AVV_113 | switch_stats_rx_bcast_sdma | avv_statistics.c (statistics) | Verify that N broadcast frames sent from SDMA increase the broadcast count of the SDMA port by N, with the unicast and multicast counts unch |
| SWITCH_AVV_115 | switch_stats_rx_undersize_eth | avv_statistics.c (statistics) | Verify that a frame shorter than 64 bytes received on an Ethernet port increases the undersize count and is not forwarded. |
| SWITCH_AVV_115 | switch_stats_rx_undersize_eth | avv_statistics.c (statistics) | Verify that a frame shorter than 64 bytes received on an Ethernet port increases the undersize count and is not forwarded. |
| SWITCH_AVV_117 | switch_stats_rx_oversize_eth | avv_statistics.c (statistics) | Verify that a frame longer than the port's maximum frame size received on an Ethernet port increases the oversize count and is not forwarded |
| SWITCH_AVV_119 | switch_stats_tx_clear_all | avv_statistics.c (statistics) | Verify that writing CLEAR_ALL 1 then 0 zeroes the egress statistics counters of all ports, and that counting resumes after the clear. |
| SWITCH_AVV_120 | switch_stats_tx_byte_eth | avv_statistics.c (statistics) | Verify that the TX byte count of an Ethernet port increases by the frame length including FCS for N frames transmitted to the link partner. |
| SWITCH_AVV_121 | switch_stats_tx_byte_sdma | avv_statistics.c (statistics) | Verify that the TX byte count of an SDMA port increases by the frame length for N frames delivered by the switch to SDMA. |
| SWITCH_AVV_122 | switch_stats_tx_ucast_eth | avv_statistics.c (statistics) | Verify that N unicast frames transmitted on an Ethernet port increase the unicast count by N, with the multicast and broadcast counts unchan |
| SWITCH_AVV_123 | switch_stats_tx_ucast_sdma | avv_statistics.c (statistics) | Verify that N unicast frames delivered to SDMA increase the unicast count of the SDMA port by N, with the multicast and broadcast counts unc |
| SWITCH_AVV_124 | switch_stats_tx_mcast_eth | avv_statistics.c (statistics) | Verify that N multicast frames transmitted on an Ethernet port increase the multicast count by N, with the unicast and broadcast counts unch |
| SWITCH_AVV_125 | switch_stats_tx_mcast_sdma | avv_statistics.c (statistics) | Verify that N multicast frames delivered to SDMA increase the multicast count of the SDMA port by N, with the unicast and broadcast counts u |
| SWITCH_AVV_126 | switch_stats_tx_bcast_eth | avv_statistics.c (statistics) | Verify that N broadcast frames transmitted on an Ethernet port increase the broadcast count by N, with the unicast and multicast counts unch |
| SWITCH_AVV_127 | switch_stats_tx_bcast_sdma | avv_statistics.c (statistics) | Verify that N broadcast frames delivered to SDMA increase the broadcast count of the SDMA port by N, with the unicast and multicast counts u |
| SWITCH_AVV_128 | switch_stats_tx_flood_per_port | avv_statistics.c (statistics) | Verify that one broadcast frame flooded to several ports increases the egress count by one on each member port and on no other port. |
| SWITCH_AVV_129 | switch_stats_tx_filtered_no_count | avv_statistics.c (statistics) | Verify that a frame that is not forwarded to a port does not raise that port's egress counters. Cover two cases: an unknown unicast frame wi |
| SWITCH_AVV_130 | switch_stats_q_clear_all | avv_statistics.c (statistics) | Verify that writing CLEAR_ALL 1 then 0 zeroes the queue statistics counters of all ports and TCs, and that counting resumes after the clear. |
| SWITCH_AVV_131 | switch_stats_q_enqueue_tc | avv_statistics.c (statistics) | Verify that N frames received on a port with one PCP increase the enqueued count of that ingress port's queue for the mapped TC by N, with a |
| SWITCH_AVV_132 | switch_stats_q_dequeue_tc | avv_statistics.c (statistics) | Verify that after N frames are transmitted, the dequeued count of the egress port's queue for the mapped TC equals N and matches the enqueue |
| SWITCH_AVV_133 | switch_stats_q_sdma_queue | avv_statistics.c (statistics) | Verify that frames sent from an SDMA port raise the enqueued count of that SDMA port's queue for the mapped TC, and that frames forwarded to |
| SWITCH_AVV_134 | switch_stats_q_flood_per_port | avv_statistics.c (statistics) | Verify that one flooded broadcast frame increases the enqueued count by one on the ingress port's queue and the dequeued count by one on eac |
| SWITCH_AVV_062 | switch_trap_ethertype_rule_capacity | avv_trap.c (trap) | Verify all available Ethertype trap entries can be configured successfully and trap frames whose ethertype matches the rule correctly. |
| SWITCH_AVV_066 | switch_trap_ethertype_miss_forwarding | avv_trap.c (trap) | Verify a frame with an unconfigured Ethertype is not trapped and follows normal forwarding behavior. |
| SWITCH_AVV_063 | switch_trap_mac_rule_capacity | avv_trap.c (trap) | Verify all available MAC trap entries can be configured successfully and trap frames whose MAC address matches the rule correctly. |
| SWITCH_AVV_067 | switch_trap_mac_miss_forwarding | avv_trap.c (trap) | Verify a frame whose destination MAC has no trap rule is not trapped and follows normal forwarding behavior. |
| SWITCH_AVV_064 | switch_trap_llc_rule_capacity | avv_trap.c (trap) | Verify all available LLC trap entries can be configured successfully and trap frames whose DSAP/SSAP matches the rule correctly. |
| SWITCH_AVV_068 | switch_trap_llc_miss_forwarding | avv_trap.c (trap) | Verify a frame with an unconfigured LLC DSAP/SSAP is not trapped and follows normal forwarding behavior. |
| SWITCH_AVV_065 | switch_trap_vlan_rule_capacity | avv_trap.c (trap) | Verify the VLAN trap entry available for a port can be configured successfully and traps frames whose VLAN ID matches the rule correctly. |
| SWITCH_AVV_069 | switch_trap_vlan_miss_forwarding | avv_trap.c (trap) | Verify a frame with an unconfigured VLAN ID is not trapped and follows normal forwarding behavior. |
| SWITCH_AVV_070 | switch_trap_all_per_port | avv_trap.c (trap) | Verify TRAP_ALL functionality traps all received frames on the selected port. |
| SWITCH_AVV_071 | switch_trap_ethertype_rule_remove | avv_trap.c (trap) | Verify removing an Ethertype trap rule stops it from trapping matching frames, which then follow normal FDB forwarding instead. |
| SWITCH_AVV_072 | switch_trap_mac_rule_remove | avv_trap.c (trap) | Verify removing a MAC trap rule stops it from trapping matching frames, which then follow normal FDB forwarding instead. |
| SWITCH_AVV_073 | switch_trap_llc_rule_remove | avv_trap.c (trap) | Verify removing an LLC trap rule stops it from trapping matching frames, which then follow normal FDB forwarding instead. |
| SWITCH_AVV_074 | switch_trap_vlan_rule_remove | avv_trap.c (trap) | Verify removing a VLAN trap rule stops it from trapping matching frames, which then follow normal FDB forwarding instead. |
| SWITCH_AVV_075 | switch_trap_untagged_aft_untagged_only | avv_trap.c (trap) | Verify that untagged frames are trapped by the MAC, EtherType, and LLC rules when VLAN processing is enabled and the port accepts untagged f |
| SWITCH_AVV_076 | switch_trap_untagged_aft_admit_all | avv_trap.c (trap) | Verify that untagged frames are trapped by the MAC, EtherType, and LLC rules when VLAN processing is enabled and the port admits all frame t |
| SWITCH_AVV_077 | switch_trap_untagged_vlan_disabled_aft_untagged_only | avv_trap.c (trap) | Verify that untagged frames are trapped by the MAC, EtherType, and LLC rules, and not by the VLAN rule, when VLAN processing is disabled and |
| SWITCH_AVV_078 | switch_trap_untagged_vlan_disabled_aft_admit_all | avv_trap.c (trap) | Verify that untagged frames are trapped by the MAC, EtherType, and LLC rules, and not by the VLAN rule, when VLAN processing is disabled and |
| SWITCH_AVV_079 | switch_trap_multiple_rule_match | avv_trap.c (trap) | Verify that a frame matching several trap rules at once is trapped exactly once, by the highest-priority rule in the parser's fixed order (C |
| SWITCH_AVV_080 | switch_trap_llc_tagged | avv_trap.c (trap) | Verify that VLAN-tagged 802.3 frames whose DSAP/SSAP matches an LLC trap rule are trapped to the CPU port like untagged ones and are not for |
| SWITCH_AVV_998 | switch_trap_ethertype_vlan_priority_bug | avv_trap.c (trap) | Reproduces a priority inversion: per the documented trap priority (Ethertype ranks above VLAN), a frame matching both an Ethertype rule rout |
| SWITCH_AVV_033 | switch_vlan_accept_tagged_tagged_only | avv_vlan.c (vlan) | Verify that a tagged frame is accepted when received on a port configured with AFT = Tagged Only and the frame TPID matches the TPID configu |
| SWITCH_AVV_034 | switch_vlan_drop_untagged_tagged_only | avv_vlan.c (vlan) | Verify that an untagged frame is dropped when received on a port configured with AFT = Tagged Only and the frame has no TPID, or its TPID do |
| SWITCH_AVV_035 | switch_vlan_drop_tagged_untagged_only | avv_vlan.c (vlan) | Verify that a tagged frame is dropped when received on a port configured with AFT = Untagged Only. |
| SWITCH_AVV_036 | switch_vlan_accept_untagged_untagged_only | avv_vlan.c (vlan) | Verify that an untagged frame is accepted when received on a port configured with AFT = Untagged Only and that the configured PVID is assign |
| SWITCH_AVV_037 | switch_vlan_accept_tagged_admit_all | avv_vlan.c (vlan) | Verify that a tagged frame is accepted when received on a port configured with AFT = Admit All (tagging checked on the basis of what is conf |
| SWITCH_AVV_038 | switch_vlan_accept_untagged_admit_all | avv_vlan.c (vlan) | Verify that an untagged frame is accepted when received on a port configured with AFT = Admit All and the configured PVID is assigned to the |
| SWITCH_AVV_039 | switch_vlan_tagged_unaffected_by_vlan_processing | avv_vlan.c (vlan) | Verify that a tagged frame received on a port with VLAN processing enabled keeps its own VID, PCP and DEI: the port PVID and default PCP/DEI |
| SWITCH_AVV_040 | switch_vlan_untagged_assigned_port_defaults | avv_vlan.c (vlan) | Verify that an untagged frame received on a port with VLAN processing enabled is assigned the port's PVID, default PCP and default DEI, and  |
| SWITCH_AVV_041 | switch_vlan_priority_tagged_accept_afts | avv_vlan.c (vlan) | Verify that a priority-tagged frame (TPID matching cfg_qinq.tpid, VID = 0) is accepted when received on a port configured with AFT = Admit A |
| SWITCH_AVV_042 | switch_vlan_priority_tagged_unaffected_by_vlan_processing | avv_vlan.c (vlan) | Verify that a priority-tagged frame (VID = 0) received on a port with VLAN processing enabled is not assigned the port's PVID, default PCP o |
| SWITCH_AVV_043 | switch_vlan_add_entry | avv_vlan.c (vlan) | Verify successful insertion of a VLAN entry with a valid VLAN ID (VID 10) and port membership mask into the VLAN table. |
| SWITCH_AVV_044 | switch_vlan_remove_entry | avv_vlan.c (vlan) | Verify successful removal of an existing VLAN entry and its associated port membership information from the VLAN table. |
| SWITCH_AVV_045 | switch_vlan_flush_table | avv_vlan.c (vlan) | Verify that all VLAN entries can be removed successfully after filling the VLAN table to its maximum supported capacity. |
| SWITCH_AVV_051 | switch_vlan_egress_tagged_keeps_tag | avv_vlan.c (vlan) | Verify that a tagged frame received with VID != egress PVID leaves a tagged egress port with its own TPID, VID, PCP and DEI unchanged. |
| SWITCH_AVV_052 | switch_vlan_egress_tagged_native_vid_stripped | avv_vlan.c (vlan) | Verify that a tagged frame whose VID equals the egress port PVID (native VLAN) leaves a tagged egress port untagged, with the VLAN header re |
| SWITCH_AVV_053 | switch_vlan_egress_tagged_untagged_ingress_inserts_pvid | avv_vlan.c (vlan) | Verify that an untagged frame received on a port with VLAN processing enabled leaves a tagged egress port with a VLAN header inserted, carry |
| SWITCH_AVV_054 | switch_vlan_egress_tagged_untagged_ingress_vlan_disabled_bypass | avv_vlan.c (vlan) | Verify that an untagged frame received on a port with VLAN processing disabled leaves a tagged egress port unchanged, with no VLAN header in |
| SWITCH_AVV_055 | switch_vlan_egress_prio_tagged_forces_vid_zero | avv_vlan.c (vlan) | Verify that a tagged frame leaves a priority-tagged egress port with its VLAN header modified to VID 0 while keeping its PCP and DEI. |
| SWITCH_AVV_056 | switch_vlan_egress_prio_tagged_untagged_ingress_inserts_prio_tag | avv_vlan.c (vlan) | Verify that an untagged frame received on a port with VLAN processing enabled leaves a priority-tagged egress port with a new VLAN header in |
| SWITCH_AVV_057 | switch_vlan_egress_prio_tagged_untagged_ingress_vlan_disabled_bypass | avv_vlan.c (vlan) | Verify that an untagged frame received on a port with VLAN processing disabled leaves a priority-tagged egress port unchanged, with no VLAN  |
| SWITCH_AVV_058 | switch_vlan_egress_untagged_strips_tag | avv_vlan.c (vlan) | Verify that a tagged frame leaves an untagged egress port with its VLAN header removed and the frame 4 bytes shorter. |
| SWITCH_AVV_059 | switch_vlan_egress_untagged_untagged_ingress_stays_untagged | avv_vlan.c (vlan) | Verify that an untagged frame received on a port with VLAN processing enabled (PVID assigned internally) leaves an untagged egress port stil |
| SWITCH_AVV_046 | switch_broadcast_flood | avv_vlan.c (vlan) | Verify that broadcast traffic is flooded only to ports that are members of the frame VLAN. |
| SWITCH_AVV_047 | switch_unknown_ucast_flood | avv_vlan.c (vlan) | Verify that unknown unicast traffic is flooded only to ports that are members of the frame VLAN. |
| SWITCH_AVV_048 | switch_unknown_mcast_flood | avv_vlan.c (vlan) | Verify that unknown multicast traffic is flooded only to ports that are members of the frame VLAN. |
| SWITCH_AVV_049 | switch_fdb_hit_valid_fid | avv_vlan.c (vlan) | Verify successful FDB lookup and forwarding for a known unicast frame when the configured VID-to-FID mapping matches the mapping that existe |
| SWITCH_AVV_050 | switch_fdb_miss_invalid_fid | avv_vlan.c (vlan) | Verify that FDB lookup results in a miss for a known unicast destination when an incorrect VID-to-FID mapping is configured. |
| SWITCH_AVV_060 | switch_vlan_forward_member_port | avv_vlan.c (vlan) | Verify that a frame is transmitted successfully when the destination egress port is a member of the frame VLAN. |
| SWITCH_AVV_061 | switch_vlan_drop_nonmember_port | avv_vlan.c (vlan) | Verify that a frame is discarded when the destination egress port is not a member of the frame VLAN and it is the only egress port available |
| - | bench_001_rx_throughput_sweep | switch_benchmark.c (benchmark) | SDMA ingress throughput of one queue over frame size x offered rate: the PC's pktgen floods port AVV_TEST_PORT_1 at each point, the board dr |
| - | bench_002_tx_throughput_sweep | switch_benchmark.c (benchmark) | SDMA egress throughput of one queue per port over frame size: the board streams header-only frames for AVV_BENCH_TX_SECONDS, the PC's tshark |
Other user-authored test files (Unity groups, `tests/tests_baremetal/src`, `tests/tests_manual/src`):
| File | Group | Tests |
|---|---|---|
| test_phy.c | phy_dp83865 | test_phy_reset, test_phy_reg_read, test_phy_reg_write_readback, test_phy_autoNegotiation, test_phy_autoNegotiation_custom_speed, test_phy_report_configuration (13 user commits / 9 sagrawal) |
| tests_manual/test_phy_linkdown.c | phy_linkdown | test_phy_reset, test_phy_report_configuration, test_phy_detects_link_down |
| tests_manual/test_phy_loopback.c | phy_loopback | test_phy_reset, test_phy_report_configuration, test_phy_loopback_autoNegotiation, test_phy_custom_speed_no_autoNegotiation |
| test_sram.c | sram | test_sram_read, test_sram_write, test_sram_write_read, test_sram_write_read_whole_region |
| test_misc.c | test_misc | test_os_mul_u64_u64_div_u64_returns_expected_results |
| test_sdma.c | sdma | test_sdma_reg_readonly / _writeonly / _readwrite |
| test_mdio_gbl.c | mdio_gbl | test_mdio_gbl_reg_readonly / _readwrite |
| test_switch_core.c | switch_core | tests_switch_core_reg_readonly / _writeonly / _readwrite |
| test_switch_{congestion_management, egress_statistics, egress_traffic_scheduler, fp_le_wrapper, frame_buffer_system, ingress_statistics, queue_statistics, reu_fmr_wrapper, rx_ports_layer, tpu_fc_wrapper, tss, tx_mac}.c | same name | test_readonly, test_writeonly, test_readwrite (3 each → 36) |
Not user-authored (team): test_aplic_irq, test_cache, test_exception (16), test_iohal, test_irq_sweep, test_mtimecmp, test_os_ktime_get_ns, test_phy_bringup (sagrawal), test_tcm (15, Ganesh), test_uart; all `tests/loopback_tests/lb_test_*.c` (sagrawal/madhank). Historical (feat/avv_rgmii only): RGMII_AVV_000 port/PHY dump, RGMII_AVV_001..007 (link/GBL/FMR check, egress tx / size / long duration, ingress rx / size / burst), RGMII_AVV_008 PHY internal loopback.

---

## 2. TEST PLAN WORKBOOKS

### 2.1 `~/test_plans/BB_SDK_AVV.xlsx` (live, 2026-12-28; SharePoint master linked in kt.md; `~/claude_adarsh/tools/test_plans/` copy; `~/BB_SDK_AVV/BB_SDK_AVV.xlsx` older 2026-11-24 copy)
- 28 sheets for the whole BB SoC AVV (Overview & Summary, IP Overview, Test Infrastructure, AVV UART, CAN, DMA, VPX, SPI, MRAM, I2C, GPIO, STB, CLCKMP BB, CORVI_SOC, WWDT, 10M-EP, GPT, RCSDMA BB, HPWM BB, SDADC (discarded), SRAM, CLOCK_MMR, CPRSS, CLKCMP, EDLM, **AVV SDMA**, **AVV TSN Switch**, bak). The user authored the TSN Switch and SDMA sheets (final deck slide 12).
- Sheet layout (SDMA and TSN Switch): dashboard rows 3-11 (Platform / Total Applicable / Executed / Passed / Failed / Blocked / Not Run / Execution Coverage / Pass Rate); Feature Coverage table from row 13 (Feature Group, Feature Items, Coverage Status, Test IDs, Notes); test table header (SDMA row 45, Switch row 86): A Test ID, B Test Name, C Pseudo-SoC FPGA Result, D R-SoC FPGA Result, E ZeBu Result, F Silicon Result, G Setup, H Test Flow, I Validation Criteria, J Notes, K Feature Groups Covered.
- AVV SDMA dashboard: P-SoC 27 applicable/21 exec/20 pass/1 fail/6 not run; R-SoC 28/26/25/1/0 blocked/2 not run (exec 92.9 %, pass 96.2 %); ZeBu 28/21/21/0/7; Silicon 0. Rows: SDMA_AVV_000..027 (28). Column D counts: Pass 25, Fail 1 (SDMA_AVV_017 sdma_ingress_disabled_queue), Not Run 2 (026 all_ports_basic_tx_rx, 027 bidirectional_loopback). Column E: Pass 21, Not Run 7 (017, 021, 022, 024-027).
- AVV TSN Switch dashboard: 195 applicable; P-SoC 57 exec / 51 pass / 6 fail / 138 not run; R-SoC 121 exec / 105 pass / 16 fail / 11 blocked / 63 not run (exec 62 %, pass 86.8 %); ZeBu 106 exec / 94 pass / 12 fail / 89 not run; Silicon 0. Rows SWITCH_AVV_000..188 + SWITCH_BENCH_001..006 (= 189 + 6).
- R-SoC failures (col D Fail): 027, 028 (to-CPU override), 062, 064, 066, 071 (ethertype/LLC trap), 079 (multiple rule match), 080 (LLC tagged), 087 (fmr cpu bypass), 098, 099 (CTF+mirroring), 111, 113, 123, 125 (SDMA mcast/bcast stats), 126 (tx_flood_per_port). Blocked: 081-085, 088-090 (CTF modes/speed/bad FCS), 103, 104 (CTF+FRER), 114 (rx_drop_eth bad FCS). Not Run: 097, 133 (q_drop_cnt — "Waiting on the reply of comcores"), 134-188 (PSFP, 55 rows), BENCH 001-006.
- PSFP rows SWITCH_AVV_134..188 added 2026-12-22 (rows 221-273, from `psfp_test_case.md`; groups CB hash/mask/insert/remove/capacity 9, STI 4, TPU 2(+2 exempt), SFI 7, FMI 13, SGI static 3, scheduled gate 9, SFI stats 6); benchmarks moved to rows 274-279.
- Backups show the editing history: `.bak-2026-11-02`, `-pre-llc-tagged` (11-02), `-pre-rsoc` (11-06), `-pre-run1054` (11-13), `-pre-run1061` (11-17), `-pre-coverage` (11-23), `-pre-ingress-stats` / `-pre-dashboard-range` / `-pre-egress-stats` / `-pre-queue-stats` (11-25), `-pre-run2101` (12-02), `-pre-run2102` and `-pre-renumber` (12-04), `-pre-summary` / `-pre-ghi` / `-pre-sdma` / `-pre-status` (12-10), `-pre-runzebu` (12-11), `-pre-zebu` (12-14, 12-16), `-pre-psfp` (12-22), `-pre-psfp-exempt` (12-23). FRQ runs referenced: 1054, 1061, 2101, 2102.
- Full per-row results are in Appendix A of this file.

### 2.2 Other plan files
- `~/test_plans/BB_AVV_NW.xlsx` (2026-10-27): sheets `AVV SDMA`, `AVV Switch`; 52 IDs SDMA_AVV_000.. / SWITCH_AVV_..018 (early plan).
- `~/test_plans/RD_NW_SDK_AVV_Plan.xlsx` (2026-11-02): sheets Overview & Summary, RD Networking SDK IP Overview, Test Infrastructure, AVV Template, AVV TSN Switch, AVV SDMA, Conclusion, NW AVV points (RavenDrive networking plan, no IDs in shared strings).
- `~/docs/SWITCH_AVV_COVERAGE_README.md` (2026-11-23): Feature Coverage update of sheet `AVV TSN Switch` as of 2026-11-17 (old numbering: e.g. 018 learning FIFO ordering not run, 022-025 FDB lookup hit/miss not run, 032/033 to-CPU override "Covered, CPU copy lands on SDMA 1 only").
- `~/some_imp_files/tsn_switch_summary_draft.md` (2026-12-10): draft of rows 13-80 A-E feature coverage (Coverage from column D): e.g. trap ethertype "Not Covered (062, 066, 071 all fail)", LLC partially (064 fails), FMR CTF blocked, statistics partially (111/113/123/125/126 fail; 114 blocked; 133 not run), benchmarks not run.

---

## 3. CLAUDE MEMORY

### 3.1 Locations and diff
- Live: `~/.claude/projects/-home-amalviya-work/memory/` (54 topic files + MEMORY.md), `~/.claude/projects/-home-amalviya-Notes/memory/` (3), `~/.claude/projects/-home-amalviya-Adarsh-Shared/memory/` (2), `~/presentations/aditi_presentation/.claude/memory/` (5). `~/.claude/projects/-home-amalviya-presentations-aditi-presentation/memory/` is empty.
- Backup `~/claude_adarsh/memory/` (2026-12-29 snapshot of the work memory): identical except (a) live-only files `final-ppt-hand-edited.md` and `psfp-trapped-cpu-frames-policed.md`; (b) `cb-subhash-table0-only.md` backup says "RTL-read 2026-12-24, not yet board-confirmed", live adds board confirmation (FRQ 2648/2650, 2026-12-30); (c) MEMORY.md index differs accordingly. No file exists only in the backup.

### 3.2 Work-repo memory: verified technical findings (faithful summaries)
- **sdma-recv-swreadptr-bug** (722_0_003, HW-confirmed 2026-10-13): `sdma_hal_recv_frames()` (cco_sdma_hal.c:505, 595-603) writes SW_READ_PTR = start of last consumed descriptor (per SDMA manual §4.4); RTL clears MSIX_IRQ_INGRESS only when SW_READ_PTR == HW_WRITE_PTR (d89_q_state_mem.sv:369-370), HW_WRITE_PTR = 8-byte unit holding the last byte of the last frame → ingress IRQ never clears with the HAL; drop threshold (P_IGR_DROP_THRESHOLD 1024 words = 8 KiB) over-counts by one frame. Confirmed with `sdma_ingress_drop_on_full_queue` using user's `avv_sdma_recv_frame()` (writes end of frame): IRQ cleared; with 8 KiB queues the 2nd unread frame dropped ("2222" never seen, "3333" received after drain). Earlier unexplained: HW_WRITE_PTR 0xE → 0 with back-to-back unconsumed frames.
- **sdma-722-notready-queue-holds-frame** (static RTL 2026-10-15): board bitfile then was 722_0_003 (`~/Releases/old_release`); with Q_READY_INGRESS=0 the frame is still accepted (tready lacks q_ready), no not-ready drop in 722 (d89_ingress_datapath.sv:98/111/115 only drop threshold; 723 adds `~q_ready` at :101); request parks in 16-deep FIFO, q-state RAM reads gated by q_ready (d89_q_state_ro_mem_arb.sv:32, d89_q_state_ingress_hw_wr_arb.sv:36); on re-enable frame published (HW_WRITE_PTR 0→0x8 within 1 ms). Inferred: all ingress queues stall, reset doesn't flush, up to ~16 frames held; `q_in_use_ingress` register in manual exists in neither release. Treated as 722 limitation for Comcores.
- **sdma-722-queue-reset-static-block-alias** (board-confirmed 2026-10-17; 723 same logic): first ingress frame after `sdma_hal_reset_queue`/`init_queue` has valid length but header (desc+8..+127) = a later 128 B chunk of same frame. Mechanism: HAL writes HW_WRITE_PTR while Q_READY=0 → single_queue_reset (d89_q_state_ingress_hw_wr_arb.sv:40) clears only `queue_accessed[q]` (d89_128byte_aligner.sv:295-297); next SOF reuses static block q<<4 already freed into free-pointer FIFO (aligner:363-368; d89_mm_reader.sv:188-193); d89_free_pointer_buffer.sv has no duplicate check. Proof: PC pads `i & 0xFF`, frame-1 header of 017 tc5 = `DA 67:68:69:6A:6B:6C … EtherType 0x7374 payload 0x75767778` (frame byte 896). Hits deterministic per runner order (017 tc0/tc2/tc5). Workaround: don't reset queues mid-run; drain via SW_READ_PTR=HW_WRITE_PTR. Explains `if(tc == 6) continue;` in 91c05d5.
- **fdb-722-lookup-ignores-bank-b** (RTL+HW 2026-10-19): 722 `d74_fdb_lookup_engine.sv:182` ternary arms swapped → lookup always bank 0; insert (line 181) correct; 723 fixed (`{bank_rd, tableb_addr[k]}`, fields BANK_WR/BANK_RD). Simple hash: hash65/66 = `{fid,mac}[7:0]` (last MAC octet) for both tables; CAM insert/delete ignores INSERT_ADDR.TABLE, CAM index = INSERT_ADDR.HASH[1:0], CAM lookup bank-independent. HW: capacity test bank 1 first received 4/516 frames. fdb_002 failure = RTL bug.
- **fdb-flush-does-not-clear-cam** (722+723): flush writes zeros at `{bank_a, flush_addr[7:0]}` (only SW-write bank, twice); `cam_array` cleared only by reset/explicit delete. Teardown must delete CAM entries and flush per bank.
- **trap-llc-2-dead-in-rtl** (HW+RTL 2026-10-23): `d74_frame_parser.sv` (722 L626-631; 723 L786-788) uses only `cfg_trap_llc_1_*`; LLC_2 drives nothing. HW: (0xAA,0xAA) in LLC_1 + (0x42,0x42) in LLC_2 → only 0xAA trapped. Also: LLC DSAP/SSAP sampled only on untagged frames; AFT untagged-only doesn't gate trap; ethertype trap matching length field or VLAN trap on default VID can pre-empt LLC; possible DSAP/SSAP swap (unverified). Jira raised 2026-10-23 as a question.
- **priority-tag-no-pvid** (RTL 2026-10-25; 722 L383-389 / 723 L537-543): priority-tagged (VID 0) frames keep VID 0; AFT treats as untagged but no PVID substitution. Issue 5 in `tests/tests_avv/docs/avv_known_issues_722.md`. 2026-12-02: user confirmed sheet text of SWITCH_AVV_042 ("keeps VID 0") wrong per 802.1Q; 042 should expect PVID → fails on this RTL; 041 same assert. Avoid VID 0 in VLAN tests.
- **flood-to-cpu-override-port5** (723_0_005 RTL `d74_switch_lookup_engine.sv:331-340`, HW FRQ 982 2026-11-12): MULTICAST/BROADCAST_TO_CPU set `flood_vector_c[P_N_PORTS-1]` only → port 5 (SDMA 1), PORT_MASK ignored; board CPU = SDMA 0 port 4 (CFG_CPU_PORT_MASK 1<<4) → nothing. Driver comment in `cco_fdb.h` (cco_fdb_hw_set_flooding) says otherwise. Tests SWITCH_AVV_032/033 and 094 (fmr CPU bypass; same hard-coding `d74_forward_mode_resolution.sv:277`) assert spec on purpose; fail with SDMA 0 (runs 982/1054/1059), pass with SDMA 1. CPU-port egress stats: `d74_tx_ports_layer.sv:593-629` emits {frame, bytes} only → TX_UCAST and TX_PKT_BYTE count every CPU frame, TX_MCAST/BCAST stay 0.
- **can-gateway-echoes-multicast** (FRQ run 968, 2026-11-12): SWITCH_AVV_030/031/032 "expected 1 was 2" on port 0. Port 3 = p8 CAN/1722 gateway (`c23_1g_tsn_switch_subsystem.sv:779-813`); `p8_gw_axis_slv_32bit.sv:429-449` accepts every I/G-bit DA (multi_broad_cast starts 1); routing_dest reset 0 = TX vbuf 0 → frame re-enters switch on port 3 → flooded again to 0,1,4,5; port 1 strips tag (VID 1 == PVID) → 508-byte untagged echo. Fix in tests: exclude port 3 from PORT_MASK or unicast DAs. Reproducer SWITCH_AVV_996.
- **sdma-ingress-irq-is-pulse** (HW 2026-11-24, RTL 723_0_005 `d89_q_state_mem.sv:481`): `ingress_interrupt_o` is a 1-cycle pulse per HW_WRITE_PTR write (any queue, independent of msix_irq_enable_ingress), routed out at `c23_1g_tsn_switch_subsystem.sv:642`; ravendrive `irq_map.h` sets APLIC sources 600/601 (logical 609/610) LEVEL_RISING → ISR never runs. Runs 1449/1450 of SDMA_AVV_011 timed out; polling test 010 passes. Fix: APLIC_SRC_MODE_EDGE_RISING (test-local `PlatformIRQ_SetAplicSourceMode()` after `board_hal_sdma_rx_irq_init()`); drain queues before re-arm. Also `%lu` on uint64_t under ilp32 bug. tests_avv now links RavenDrive::platform_irq.
- **sdma-ingress-queue-must-exceed-8k** (ZeBu 2026-12-14): AVV_HW_SDMA_RX_Q_LEN must be >8 KB + 1 frame (use 16 KB `1<<14`); P_IGR_DROP_THRESHOLD = 1024 words (hard-coded 723_0_005 `d89_stream_dma_param_pkg.sv:42`, register 0x940 in 723_0_006). With 8 KB queue bursts silently lose frames (no IRQ, no drop counter). ZeBu build uses 1 MB with 4-byte `.zebu_sram1` marker at 0x100F0000 so bench powers SRAM_1. SW_READ_PTR is write-only; reading it hangs the bus.
- **psfp-sfi-pass-counters-bug** (723_0_005 `d74_filter_statistics.sv`, RTL 2026-12-19, not board-verified): stat_max_sdu_pass and stat_gate_pass both on `~frm_drop_vld` → always equal; expected max_sdu_pass = filter_match − max_sdu_drop, gate_pass = filter_match − max_sdu_drop − gate_drop. Drop priority SBDTOF > GCDTIR > GCDTOE > MAFR is correct.
- **cb-subhash-table0-only** (RTL 722_0_003/723_0_005/723_0_006 read 2026-12-24; board-confirmed 2026-12-30 btc805 FRQ 2648 fail with simple_70 in Table 1, 2650 pass with simple_69 for both): `d74_frame_parser.sv` sid_key = xor_folding69 of state[0] only; `d74_cb_lookup_engine.sv` compares same key vs Table 0, Table 1 (~387) and CAM (265). Driver `cco_fmdb_insert_match_rule()` stores 70-fold for Table 1 → likely driver bug.
- **psfp-trapped-cpu-frames-policed** (HW 2026-12-30 btc805 FRQ 2653): trapped-to-CPU and SDMA-sent frames hit CB stream, count filter_match and are dropped by MaxSDU. AVV 149/150 expectation wrong: regmap cfg_null_stream 0x17bc "exempt" text is only for null-stream demotion (`d74_frame_parser.sv` clears frs_req[C_FRS_QCI] used only in `null_stream_demote` in `d74_traffic_policing.sv`). Not a Comcores bug; rewrite or flip 149/150.
- **reg-audit-723-branch** (2026-10-27): audited every TEST_*_REG in tests_baremetal vs `c23_subsystem_register_map.html` (723_0_005); branch `test/reg-audit-723_0_005` (from feat/integrate-rel-874_3_007); table RAMs (FP cfg_vlan/qinq/pcp/trap_*, FC pcp2tc/tc2ft, WRED green/yellow, FBS cfg_vlan_txp, ETS pcp2tc/tc2ft/subports) WO in 722 but RW in 723 (`*_ack = rdce|wrce`); SDMA hw_write_ptr/hw_read_ptr RW. Scripts /tmp/regaudit (parse2.py, extract.py, xref.py). Board log: `~/automation_scripts/uart2_run_723_regaudit.log` (2026-10-27).
- **check-cmake-platform-before-frq** (2026-11-17): runs 1093-1105 on mipsbtc805 silent because CMakeCache had CONFIG_PLATFORM=ravendrive (no bb_soc_init). Reconfigure `cmake --preset tests_avv -DTOOLCHAIN_DIR=~/tools/riscv-elf/v3.12/ -DCONFIG_PLATFORM=bumblebee`; check `grep CONFIG_PLATFORM:` and `nm tests_avv.elf | grep bb_soc_init`. Since FRQ reprogram 2026-11-16 08:31 every btc805 run failed `cco_phy_probe failed: -5` (MDIO TAERR) — board-side. FRQ submit helper pattern /tmp/frq_submit.py.
- **todo-jira-fmi-cir-eir-unit** (corrected 2026-12-23): `d74_stream_instance_tables.sv:217` stores CIR[31:15] (C_CIR_RES=17, `d74_constants_pkg.sv:67`); rate = CIR × f_clk / 2^27 B/s ≈ 0.93× bytes/s at 125 MHz, 32768 B/s steps; earlier "244 kbit/s per unit" wrong — don't file.
- **todo-jira-coupling-flag-color-aware-only** (TODO, RTL 2026-12-23): `d74_token_processing.sv` grn_tkn_ovflw = cf & ~(frm_color | ~cm) & green full → CF only works with CM=1 (MEF 10.3 deviation). P_CF_EN=1.
- **todo-jira-gcl-cycle-time-mismatch** (TODO): stream gate flags only invalid base time (GCL_OP_CTRL.CFG_CH_ERR bit 30); cycle time never checked; RTL reading: longer cycle holds last entry, shorter cuts list, 0 never starts.
- **todo-match-rule-remove-sti-cleanup** (TODO 2026-12-21): `cco_api_match_rule_add()` (cco_api_rtos_common.c) writes FMDB rule + STI entry, `cco_api_match_rule_remove()` removes only FMDB → STI stays valid; no STI delete API (only `cco_qci_sti_insert()` with sfi_id_valid=0).
- Jiras FILED 2026-12-22 (awaiting answer): CB BANK_SWITCH 0x13f8 purpose (CONFIGURATION 0x13f4 bank_switch_en tied 0; bank bits unused); flow-meter color (how incoming color set in color-aware; can DEI be rewritten); PCP2TC source PCP (IPV[3]=0: wire vs cfg_pcp 0x12d0 regenerated; our reading regenerated; driver identity REGEN 0x76543210); fmi_drop counts red only or yellow with DOY=1.
- **jira-filed-port-state-cpu-exemption** (filed 2026-11-16, CS project, cites CS-3590): PORT_STATE (FMR 0x1764) disable_forwarding; with CFG_CPU_PORT (0x1310)=0x10 (SDMA 0, port 4) CPU frames are also dropped; works only with 0x20 (SDMA 1, port 5). Full ticket text (Description / Steps / Observed / Questions). Companion FLOOD_CONTROL to-CPU ticket same day; both into Confluence AVV findings page 3571122483 as issues 10 and 11. Test SWITCH_AVV_094.
- **avv-per-port-sent-count-deferred** (2026-11-05): `avv_auto_ingress_recv_count()` stays port-less; deferred design `return sent, <port>` / `return count, <port>`.
- **atlassian-account-email**: since 2026-12-05 API login `adarshkumar.malviya@globalfoundries.com` (old amalviya@mips.com 401/403); Confluence "Networking test logs" page 3639215521 table columns S.No., Commit ID, Branch, Platform (ZeBu/RSoC/PSoC), TSN release, Bitfile, Link to logs, Notes; confluence skills scripts `read_confluence.py`, `validate_storage.py`, `publish_page.py` in `~/claude/work-repo/.claude/skills/`.
- **fpga-board-run-rules** (2026-10-26): btc804 (`ssh amalviya@mipsbtc804.mipstec.com`): ask before programming bitfile; always `fpga_ctl status/acquire`, never force-release; close only own UART capture; release lock at end; write only under `~/claude/`.
- **fpga-run-flow** (2026-10-26): fast SRAM load 7.8 s vs ~5 min: `~/automation_scripts/elf_to_axi_tcl.py` → `create_hw_axi_txn` ≤1 KB chunks not crossing 4 KB (a crossing burst corrupted .text in first MRAM run), VIO sequence; vectable = ORIGIN>>2 (SRAM 04000000, MRAM 18000000, ROM 06000000); UART2 /dev/ttyUSB2 TEST_PRINTF, UART3 printf, 115200; bitfile `rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release` = RTL 723_0_005.
- **zebu-debug-rules** (2026-12-14, mipseph802, kit bb_emu_kit_v0758): short counts → raise wait and retry (106 passed after raising wait); burst loss → print SoC counters. SRAM_0 limit rule dropped 2026-12-15.
- **update-test-plan-skill** (2026-11-17): `~/.claude/skills/update-test-plan/` fetches `GET /api/runs/<id>/uart/0.log` from mipsbtc805, sets column D of `AVV SDMA` and `AVV TSN Switch` by test NAME; sheet IDs don't match code IDs; user excluded 032/033 on 2026-11-17.
- **kt-plan-must-cover** (mentor 2026-12-15): 10 points — unmerged branches; undocumented tests in mind; pending AVV; know-how ZeBu/R-SoC/P-SoC/automation; methodology; test plan → tests; unique code flow; backup of AI conversations (~/.claude/projects ~93 MB), OneNote, Outlook; where to start; roadmap.
- **claude-knowledge-base**: `~/claude/` KB written 2026-10-30 (see §4).
- **final-ppt-hand-edited** (live only): since 2026-12-20 user hand-edits `~/presentations/final_presentation/Final_Presentation_GF_Template.pptx`; outline `~/work/final_intern_ppt.md` (now at `~/some_imp_files/final_intern_ppt.md`); presentation 23 Dec 2026; never rerun `make_gf_template.py`.
- **pptx-generator-no-deps / pdf-read-nodeps-skill**: no PyPI/npm/LibreOffice; decks via `~/presentations/temp/pptx_gen.py`, render via Windows PowerPoint COM; PDFs via `pdf-read-nodeps` skill script `pdf_text.py` (created 2026-11-17).
- **comcores-jira-short-no-internals** (2026-11-26): short description + numbered questions, Priority, Release ID; no board port map, no RTL, like Confluence page 3542942574.
- User working-style memories: no-code-edits (2026-09-29; user is a self-described beginner, makes edits himself), no-extra-helper-functions, docs-only-what-was-asked (2026-10-23 trap_debugging.md incident), judge-before-applying-pattern (2026-10-13 UART-ctrl in self-loopback test), single-line-statements (2026-10-14), single-line-paragraphs-in-docs, single-line-comments (2026-10-20), no-calibration-prints (2026-10-20), named-locals-over-compound-literals, debug-run-only-needed-tests (2026-10-30), printf-hex-no-0x-prefix (2026-11-12), register-write-two-statements (2026-11-12), short-step-comments (2026-11-13), drafts-inline-not-files (2026-11-26, SWITCH_AVV_122/124 drafts), avv-prints-test-log-info (2026-12-02: 248 TEST_PRINTF → TEST_LOG_INFO("...\r\n"), compiled out in Release, 128-byte cut), test-description-guidelines (2026-12-21), slides-fill-box-text-size (2026-11-28, 13 pt floor).

### 3.3 Notes-repo memory (`-home-amalviya-Notes`)
- d74-switch-doc-sources: old RTL `~/Releases/old_release/1G_TSN_SWITCH_SUBSYSTEM_SRC_722_0_003/...`, new `~/Releases/new_release/swp-comcores-rtos/1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_004/...`, regmap HTML (P_N_PORTS=5 build), FreeRTOS driver regmaps (P_N_PORTS=6: Eth 0-2, CPU 3-5; SDMA0=port 4, SDMA1=port 5). Docs written: FDB.md, SDMA.md, FrameParser.md, FMR.md (manual §3.1.2.8 speed sentence contradicts RTL); VLAN doc planned.
- doc-style-preferences: diagram-led, plain register wording, facts before use, short answers.
- avv-tests-cleanup-workflow (2026-10-13): draft first, apply on yes, one test at a time, `os_fpga_ioread32/iowrite32` directly, user's verbatim `name — Verify ...` descriptions, helpers in avv_eth_common.c/.h, SDMA macros in avv_sdma.h; build `cmake --build build/avv_tests --target avv_tests`.

### 3.4 Adarsh_Shared memory (non-work)
- adarsh-endterm-presentation (2026-12-30): `Adarsh_Shared/Adarsh_SemWaiver/` = user's own MNIT end-term deck/report; anonymise vendor (Comcores), BumbleBee, R-SoC/P-SoC/ZeBu, release IDs, Jira/Confluence; Presentation_Outline.md (34 slides + backup; Part C internal work list), Report_Outline.md (9 chapters, builds on 18-page mid-term `Resources/Adarsh_Internship_Report_2.pdf`); deck `Adarsh_EndTerm_Presentation.pptx` (21 slides, deck_build/build_deck.py); report `Adarsh_EndTerm_Internship_Report.docx` (~38 pages, 27 figs, 18 tables, report_build/build_report.py + figs.py); user is "an intern in the networking team", not owner.
- internship-report-ppt-task (2026-12-29/30): deliverables for friend Aditi Suman (2023UME1936, Mechanical) about Swyclr Ventures/Sloop recommendation model (content-based + collaborative filtering); final deck `Aditi_Training_Seminar/Presentation Deck/Aditi_Sloop_Presentation.pptx` (18 slides), report `Aditi_Training_Seminar/Report/Aditi_Suman_Internship_Report.docx/.pdf` (40 pages). Not the user's internship.
- `~/presentations/aditi_presentation/.claude/memory/` (2026-12-24/25): separate deck redesign of Aditi's JPMorgan Corporate Risk internship deck (`AditiSuman_Internship_Presentation.pptx` 24 slides + `_BW` variant, generator `.claude/build/build_gf.py`, GF-template style, JPMorgan logo only; Speaker_Notes.md). Not the user's internship.

---

## 4. KNOWLEDGE BASES

### 4.1 `~/claude/` (written by Claude for the user 2026-10-30, updates to 2026-12-19); identical copy in `~/claude_adarsh/knowledge_base/` (+ CLAUDE.md, settings.json, page_3571122483.txt)
- **README.md**: index + one-screen summary (2026-10-30): btc804; proFPGA MB-4M-R3 + FM-XCVU19P-R1 (`xcvu19p-fsva3824-2-e`), MMI64 TCP 10.191.76.151; clocks switch core + MAC TX 125 MHz (`gtx_clk`), regs/MDIO 25 MHz (`per_clk`), CPU 25 MHz (`HW_CLOCK_PERIOD_NS 40` stale); bitfile `rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release` (md5 513d6e9b…, built 2026-10-14 04:27) carrying `1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005` (2026-09-25, rev d6c06efa) + Raven CL5121007 1-core 4-VC; Vivado project of vkadam1; PHY DP83865DVH ×2, MDIO addr 1, straps RGMII_SEL=1,1 (behaves GMII/MII), only 1G/GMII loss-free; switch base `0x00ac0000` 1 MB; firmware branch `feat-avv/integrate-rel-874_0_007`, preset tests_avv, MRAM linker; toolchain `~/tools/riscv-elf/v3.12/` (riscv32-mti-elf-gcc 15.2.0); driver 874_3_007.
- **01_rtl_releases.md**: drops 723_0_004 (2026-09-11, 966c6210) and 723_0_005 (2026-09-25, d6c06efa) on btc804 `/home/vkadam1/revan_projects/TSN_SWITCH_RELEASES/`; 723_0_003 (2026-07-16, rev 0x7860b118) = "722" bitfiles; release notes (005: BIST memories CS-3562; PFC/Qbu "resolved but not fully verified"; 004: CS-3577, 3550, 3569, 3566, 3553, 3578 configurable mgmt port, 3559; 003: MACsec, CAN gateway, xMII); parameters P_N_ETH_PORTS 3, P_N_CPU_PORTS 3, P_N_PORTS 6, P_N_SDMAS 2, P_N_TCS 8, P_N_QS 64, P_IGR_PTR_WIDTH 11, P_TIMEOUT_SW_READ_PTR 50, P_IGR_DROP_THRESHOLD 1024; board uses 2 Eth ports (P_N_USED_ETH_PORTS 2); address map (SDMA at 0x0 stride 0x938, d74 at 0x1270, map end ~0x22e14; TX MAC/MDIO/GBL moved 0x2b90-0x2bbc → 0x3420-0x344c); `swap_ip_release.tcl` helper; no 723_0_006 on btc804 as of 2026-10-30.
- **02_phy_dp83865.md**: board EB-PDS-GBITETHERNET-R1, 2 PHYs = ports 0/1 (port 2 no PHY); HW_PHY_ADDRS {1,1,1}, HW_PHY_MDIO_BUS {0,1,2}; strap table (RGMII_SEL 1,1 changed from 0,0 on 2026-10-22; LNK1G_AUTO_NEG 1; MAC_CLK_EN 1; MDIX off …); driver `phys/ti_dp83865.c` (PHYID 0x20005c7a mask 0xfffffff0; PHYSTS 0x11 speed [4:3], duplex [1]; PTP delays TX 152 ns RX 384 ns); reset timing ≥150 µs + 500 µs; AN-1263 design guide notes; register table touched by firmware (BMCR..GBESR, PHYSTS, BIST_CFG1 0x19 / BIST_CFG2 0x1A in `middleware/diag_test/bringup.c`).
- **03_fpga_board_and_scripts.md**: btc804 host, profpgascripts (nalex), Vivado Lab 2022.2, lock tool `fpga_lock/fpga_ctl`, proFPGA `.cfg` contents, `program_fpga_profpga.sh`, build commands, fast JTAG-AXI load (`hw_axi_1`, VIOs `PI_GRST_N`, `PI_PORST_N`, `PI_VECTABLE_BADDR[0]`, `PI_HART_ENABLE[0]`), FRQ on btc804:8000, UART capture procedure, PC partner protocol (`start automation`/`started`, `<ID>`, `return count`, `end test`, request `<n>, <size>[, <tc>[, <vid>]]`, SA 00:11:11:11:44:55, ethertype 0x88B5, DA 00:11:22:33:44:55, NIC `enp0s20f0u13`), session checklist.
- **04_codebase.md**: repo layout (apps, middleware, cco874 driver, hal_nw, bsp, tests…), presets list, board constants (`HW_SDMA_RX/TX_Q_LEN 1<<14`, net_config IP 192.168.1.100), driver knobs (`CCO_CFG_LIMIT_USED_ETH_PORTS`, `CCO_CFG_SDMA_MGMT_INSTANCE_IDX 0`, `CCO_CFG_MDIO_CLK_DIV 25`), regmap provenance (GRM 4.0.20 25-9-2026; local P_N_MACSEC_PORTS 1, P_CF_EN 0), tests_avv structure + constants (AVV_TEST_PORT_1 = 1 PC-facing, AVV_TEST_PORT_2 = 0, queue index port + tc*P_N_TCS), upstream-integration local-intent list, `.claude` skills/workflows.
- **05_known_hw_issues.md**: list of confirmed behaviours (SW_READ_PTR, not-ready park, reset alias, BANK_B, flush/CAM, LLC_2, priority tag, 723 ETS/FBS TC2FT must be EXPRESS 0x22222222, cco_hw_reset leaves GMII_RX CLR=1, reg-audit findings incl. IP_VERSION/IP_GIT_* read 0, TAS_OPER reset 0, SIT_CFG_SP_TABLE_2 supported_list_max 0x20; 100M root cause; driver findings: absolute offsets, `cco_fmr_set_non_cpu_forwarding_enabled()` inverted, learning FIFO holds 15, trap evaluated once per frame; bring-up state 2026-10-30; PSFP pass counters).
- **eth_100m_knowledge_base.md** (2026-10-30): owners table (Comcores IP / MIPS FPGA team vkadam1 / proFPGA cfg gpandit / us); clock table; xMII converter (GBL cfg_eth_ports `0x344C+4p` mode_sel[5:4] 00 GMII/01 RGMII/10 MII/11 RMII, rate_sel[10:8]); FPGA top `rd_per1_subsys_top_c23.sv` = plain 8-bit SDR GMII, constant 125 MHz gtx_clk, PHY TX_CLK unused; observed matrix (GMII 1G OK both; RGMII 100M RX dead (rx_er = dv); MII 100M long frames CRC-bad: 005 21/24, 006 67/80, 020 4421/4800); fixes A (retime TX into PHY TX_CLK) / B (real RGMII ODDR/IDDR) / C (`release_20261023_RSoC_NWK` bitfile, ETH_SS 0x00BC0000) / D none in SW.
- **100m_test_matrix.md** (2026-11-01): V1-V4 ELF matrix; round 1 (straps 1,1) FRQ runs 5663 (V1: 004 16/16 pass, 005 23/24 fail, 020 lossy) and 5664 (V2 fmr=0x2: 005 21/24, 020 4412/4800 = 8.1 % lost); conclusion: ~57 ppm slip between PHY TX_CLK and FPGA gtx_clk/5; FMR port_speeds only gates CTF; fix owner FPGA team.
- **fpga_run.md** (2026-10-30): generic FRQ usage guide (endpoints `/healthz`, `/api/fpgas`, `/api/fpga`, `/api/queue`, `/api/bitstreams`, `/api/pipelines`, `/api/uart/ports`, `/api/fpga/program`, runs submit; approval rules; UART discovery).
- **zebu_avv_run.md** (2026-12-15): manual ZeBu run on mipseph802, kit `/home/cgogulamudi/work/emu_ws/ep1/bb_emu_kit_v0758_20261126`; build `-DCONFIG_PLATFORM=zebu`; venv via `$KIT/tools/zebu_host/mk_venv.sh` (scapy 2.5.0); Way A listener / Way B direct; `emu_run.sh -e ~/tests_avv.elf --eth 0:rgmii100,1:rgmii100,2:rgmii100 --uart1-pty --eth-host -u 156 -c 15000 -t U0.M2 -o ~/emu_runs/avv`; run ends at `FW DONE`.
- `PHY_DP83865.pdf` (TI AN-1263 SNLA056D), `EB-PDS-GbitEthernet (1).pdf` (proFPGA UD001; strap table p.341, nReset toggle p.343).

### 4.2 `~/claude_adarsh/` (handover bundle, README 2026-12-29)
- README: contents = memory/, transcripts/ (Claude Code JSONL 2026-11-16..2026-12-29, 90 entries incl. subagent folders; presentation chats excluded), skills/ (update-test-plan personal; comcores-upstream-integration; shared skills; `_shared/`, agents/, workflows/), knowledge_base/, zebu/, tools/ (`automation_scripts/elf_to_axi_tcl.py`, `test_plans/BB_SDK_AVV.xlsx`), templates/jira.json.example (credentials not copied). How-to: copy memory to `~/.claude/projects/-home-<user>-work/memory/`, skills to `~/.claude/skills/`; no packaged ZeBu skill.
- `zebu/README.md`: zebu_auto scripts from `~/some_imp_files/zebu_auto`: `zrun.sh` (stop|clean|start|status|wait|pack), `test_automation.py/.sh`, `zparse.py`, `zsel.py`, `zsummary.py`, `zxlsx.py` (writes results to xlsx column E), requirements.txt; needs mipseph802 ssh, kit path, built ELF.
- `zebu/zebu_basic_tests.md`: 20-test basic lists (two variants) + 10-test pass table (SDMA_AVV_004, 012, 018; SWITCH_AVV_021, 022, 026, 004, 013, 106, 120 all Pass) + checklist of SWITCH_AVV_000..059 with results (e.g. 007 Fail, 027/028 Fail, 030/031 Fail, 045 Fail).
- `zebu/zebu_confluence_draft.md` → Confluence "ZeBu/BB Networking bring up, configs and issues" (page 3660121252, v4 in `~/conf_tmp`, created 2026-12-15): kit Bumblebee v0.75.8.0 ZeBu EP1 (`bb_emu_kit_v0758_20261126`, made 2026-11-23), ZeBu SW ZEBU2024.12.1.B4.260915, hosts mipseph801 (U0.M0, U0.M1) / mipseph802 (U0.M2, U0.M3); ports 0-2 xMII partners (`mii100`, `mii10`, `rgmii1g`, `rgmii100`, `rgmii10`), port 3 10BASE-T1S partner; 3 DP83865 models on MDIO_0 at addr 0-2 (PHY ID 0x2000_5C70); 100 Mb/s: 1 byte = 40 SoC clocks, 1518 B ≈ 60 ms wall-clock; `CONFIG_SOC_CLK_HZ` 1.5 MHz; `FW DONE <checks> <failures>` ends run; SRAM_0 512 KB limit (later lifted); emulator ~1000× slower than board; `-u 156` = 1.5 MHz/9600.
- `zebu/zebu_pr.md`, `zebu_avv_run.md` (copies).
- `knowledge_base/page_3571122483.txt`: Confluence "AVV Findings: Facts and Issues Identified During Testing (722_0_003 Release)" v4 (2026-11-02): DV `ethss_sdma_fabric_loopback` vs SDMA_AVV_022 comparison; issues 1-3 (disabled ingress queue parks frame; 8 KB free space; FDB BANK_B). `~/confluence-work/page_live11.xml` (later version, title prefix "BB1.0 TSN Switch Subsystem IPs AVV Findings" per kt.md) has 8-row summary table (also Jira status per issue: #4 LLC_2 "Bug confirmed by Comcores, fix planned"; #5 ethertype trap on tagged frame also delivers to FDB destination; #6 LLC no match on tagged — IP limitation; #7 reset corruption 723_0_005 "not yet reported"; #8 VLAN trap beats Ethertype) and sections "005 release issues (BB SOC1.0)", "SW issues" (VLAN trapping missing in RTOS driver, added by Comcores), "Functionality gaps" (no ingress-overflow drop indication; switch ID/version registers zero in 005), "IP limitations", "Old release issues".

### 4.3 Skills, agents, workflows (authorship)
- User-specific (created in user's sessions): `~/.claude/skills/update-test-plan/` (SKILL.md + update_test_plan.py, 2026-11-17, updated 12-04); `~/claude/work-repo/.claude/skills/avv-test-style/` (2026-10-28; one statement per line, TEST_FAIL+TEST_ABORT because Unity built with UNITY_EXCLUDE_SETJMP_H, minimal edits); `fpga-run/` (rewritten 2026-10-30 for btc804/FRQ, 23.7 KB, backup SKILL.md.bak-2026-10-30); `pdf-read-nodeps/` (2026-11-17) and `pdf-read-nodeps1` (11-23); workflow `.claude/workflows/two-phy-port-audit.js` (multi-agent read-only audit of 2-PHY-on-3-port IP: Audit 7 parallel auditors, 3-lens Verify, Critic, Design judge panel; describes user's uncommitted P_N_FPGA_ETH_PORTS/P_N_FPGA_MDIOS change in cco_phy.c/cco_mdio.c). `~/claude/work-repo/.claude.orig-bak` (2026-10-28) holds the original avv-test-style, fpga-run, workflow, settings.
- Shared/team (copied 2026-11-02 from team repo, not user-authored): `_shared`, clock-gater-skill, confluence-reader, confluence-writer, copilot-relay, daily-briefing, disk-check, draft-jira-ticket-proto, file-jira-ticket-proto, handoff, hawk-cfgbuild, hawk-katana, jira-reader, jira-writer, measure-usage, mips-workspace-setup, monthly-report, nova-kb, pdf-extract, raven-design-backslide-watch, rtl-style-format, send-email, sva-knowledge, vcd-to-json, verdi-rc, wrap-up; agents jira-ticket-diff, mdu-*, mips-env-onboarding, raven-fixability-gate, raven-rtl-fix-proposer, sting-specialist, timing-closure-analyst (+tools), trace_debugger, wave-analyzer (+tools).
- Repo skill `~/work/.claude/skills/comcores-upstream-integration` — authored by sagrawal-mips (commits 63c72a8e/173ae915 2026-10-22, 84d99154 11-30, e089da32 12-04); user only merged it.
- `~/.claude/skills/` also has generic docx/pdf/pptx/xlsx (2026-12-30) and `asd-ste100` symlink.
- `~/MIPS_ClaudeSseum` (2026-11-04 clone): team Claude tooling repo (authors Gerald "Jerry" David Zuraski Jr. 271, Arun Iyengar 12, Ankush Burhmi 1) — not user's.

### 4.4 `~/.claude/plans/shimmering-roaming-biscuit.md` (2026-12-14)
"ZeBu test campaign driven by a low-cost agent": run every ticked test of `zebu_basic_tests.md` checklist in batches with a Haiku subagent running fixed remote commands via `~/zebu_auto/zrun.sh`; logs layout `~/zebu_logs/<date>/{runs,failed_logs,passed_logs,summary.md}`; prerequisite ssh-copy-id to mipseph802.mipstec.com (csh login shell); split batches when link fails "Static sections collide with stack".

### 4.5 `~/zebu_logs/` (campaign results)
- 2026-12-14: 94 selected (fdb 19, learning 5, vlan 26, trap 18, fmr 4, statistics 22) → 82 Pass, 12 Fail. Fails: SWITCH_AVV_027, 028 (to-CPU override port 5), 062, 064, 066, 071, 079 (trap; same as FPGA; 064 = LLC_2), 087 (PORT_STATE CPU exemption), 111, 113, 125, 127 (SDMA mcast/bcast counted as ucast; same on FPGA). Root cause of burst loss found 13:38: working-tree `AVV_HW_SDMA_RX_Q_LEN (1 << 13)` = 8 KB = drop threshold; fixed with 16 KB / 1 MB build + `.zebu_sram1` marker. dbg hang caused by reading write-only SW_READ_PTR. Fixes: `avv_statistics.c` 17× `os_udelay(100)` → `os_udelay(1000000)`; new `avv_sdma_drain_rx()`; fdb runner lines restored. All-pass logs passed_04 (51/51) and passed_05 (31/31). Other ZeBu user seen: nvohra.
- 2026-12-15: 9 selected → 4 Pass (043, 044, 092, 094), 5 Fail (007 fdb_capacity_limit, 030, 031 aging, 045 vlan_flush_table, 080 trap_llc_tagged).
- 2026-12-16: 9 selected → 8 Pass, 1 Fail (SWITCH_AVV_128 stats_tx_flood_per_port).
- Excel column E updated via `zxlsx.py`; email draft `~/some_imp_files/jira_final_comment.md`: ZeBu AVV coverage 68 %, Confluence page 3660121252 published, code on `feat/zebu-networking-bringup`.

---

## 5. `~/Notes` (git repo, all commits by the user, 2026-09-26..2026-10-19)
Commits: a74367c SDMA doc (09-26), dc2b335 pointer simulation examples, 007e86c FDB doc, 9956c79 FMR doc (09-27), 15b84f9 Frame Parser doc, 7282822 remove trap evaluation order, 86179c6 FAQs + issues from Knowledge sharing session (10-05), 5753a5f L2 Switch Fundamentals, f616466 yaml files for AI references, a1c20a2 (10-19) IRQ set/clear conditions + Issue1 (722_003 data written even if Q_Ready_ingress not set) + Issue2 (single-queue SDMA reset causes frame corruption).
- `FDB.md` (36 KB): architecture, entry format/key, dynamic/static entries, insert/remove sequences, hash selection, learning FIFO, timestamps, aging banks.
- `SDMA.md` (31 KB): queue architecture, pointer semantics, descriptor format, ingress/egress registers, empty/full conditions, init sequences, step-by-step egress simulation.
- `FrameParser.md` (21 KB): CFG_PCP, CFG_HASH simple/full, CFG_HASH_SID + MASK_BITS/BYTES, CFG_CPU_PORT (effect on CPU frames), CFG_VID2FID, trapping (TRAP_ALL, MAC, …).
- `FMR.md` (20 KB): S&F vs CTF, FCS handling, latency, CTF decision conditions, registers ID 0x00, CONTROL 0x04, CTF_RECEPTION 0x08, PORT_STATE 0x0C, PORT_SPEEDS 0x10+4p, MIRROR_PORT 0x28, MIRROR_RX 0x2C, CTF_FRER 0x34.
- `RX_PORT_LAYER.md`: Comcores Q&A — RX_PORTS_LAYER reset values (mac_conf mfs 0x5f2, quanta_cycles 0x40 …); FIFO clear works with RX disabled (Comcores reply); GBL CFG_ETH_PORTS rate_sel question with observed table (PHY 1G works with GBL 1G/100M/10M; 100M/100M and 10M/10M fail) and Javier's reply: rate_sel[2:1] line speed (00 1G, 01 100M, 10 10M), rate_sel[0] TX core clock (0 = 125 MHz, 1 = 312.5 MHz), GMII ignores rate_sel; mismatch matrix for RGMII/MII/RMII; HW_CLOCK_PERIOD_NS answer pending.
- `TPU.md` (policing vs shaping), `L2 Switch Fundamentals.md`, `document2.md` (VLANs in cco874/D74, VID vs PVID, VLAN table, LLC), `FrameFlow.html` (SVG diagram: RX MAC → Frame Parser → FDB Lookup → TPU/FC → REU/FMR → Congestion Mgmt → Frame Buffer → Egress Scheduler → Frame Modification → TX MAC).
- `To_do_things.txt`: draft Comcores Jira on cut-through prerequisites (CONFIG_MODE=1, CTF_ENABLE[tc], CTF_RECEPTION, PORT_STATE, CFG_FC_PCP2TC; does CFG_FC_TC2FT participate) + Frame Parser todos.
- `Claude_ref_files/*.yaml` (2026-09-26/10-05): `codebase_map.yaml` (328 lines; root ~/work, branch_head cf70268, build/presets/apps/modules map), `docs_map.yaml` (1514 lines; 723_0_004 doc folder: manuals, register maps, memory report 2,833,664 bits, gotchas), `rtl_map.yaml` (733 lines; 723_0_004 hdl: synth top `c23_1g_tsn_switch_subsystem_wrapper`, fpga part xczu21dr, key params, clocks, register module naming X_reg_pkg/X_reg_s/X_reg_s_if, d74_axi2ip bridge, Makefile targets).
- Confluence pages listed in kt.md corresponding to these docs: L2 Switch Fundamentals 3515221421, FDB 3515221445, VLAN 3515646312, SDMA 3523215739, FMR 3539173914, Statistics 3636266813, AVV Findings 3571122483, Comcores Jira Responses 3542942574, ZeBu 3660121252, Networking test logs 3639215521, AVV PC-side automation scripts 3678864469.

## 6. `~/docs` and `~/some_imp_files` (user working docs)
- `~/some_imp_files/kt.md` (2026-12-29) — KT document: PHY work complete (merged); AVV in progress (files listed; platforms R-SoC, P-SoC, ZeBu); Confluence links; test plan (col D R-SoC, col E ZeBu); Comcores Jira export repo by Swapnil `swp-comcores-jira-export`; open branches `feat/avv_switch`, `feat/zebu-networking-bringup`, `feat/regression-testing-rsoc`; open issues: R-SoC bitfile RGMII: RX+TX only at 100M; 1G only RX, 10M only TX; CTF fails 100M→100M, works 1G→10M and 1G→100M; test 0_007 RTL when bitfile out. "How I work" methodology (register map first; separate generic 802.1Q vs Comcores; follow frame flow, one test per processing step e.g. tagged/untagged × keep/strip = 4 tests; don't think about feasibility; ID + motive; 7-step row→code process incl. 99x reproducer + Jira + AVV Findings page). Next features table with offsets: Statistics DONE (IS 0x1b44, ES 0x2444, QS 0x1e44); PSFP WIP (0x13f4 CB, 0x140c QCI, 0x1410 TPU, 0x1424 SIT, 0x1468 gate, 0x144c filter stats); MQPRIO (0x14c8, 0x1790); CBS 0x17d8; TAS 0x1868; FRER (0x16f8, 0x1700, 0x1720); WRED 0x14f8/0x1ad8; Qbu 0x1b08/0x3420; PTP/ToD 0x253c/0x2504. KT-session TODOs: automation README → Confluence page 3678864469 (done); CTF bug → Jira CS-3715 "CTF mode: packet corruption seen on 100M to 100M port combination"; workflow section written; PSFP status in excel; finish PSFP; check RGMII 1G on RSoC; test RTL 007 on PSoC.
- `jira.md`: internal Jira task text "Develop AVV tests for the 1G TSN switch on the Bumblebee RSoC FPGA, with PC-side automation" (groups fdb/learning/trap/vlan/fmr/statistics/benchmark; env `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx` Bumblebee v0.75.7.0, TSN 723_0_005). PSFP sub-task MCUSDK-542 under MCUSDK-464 (from .psfp_chat_notes).
- `pr.md`: PR #66 description: groups fdb 25, learning 5, trap 20, vlan 29, fmr 13, statistics 27, benchmark 2; SDMA 021-026; pktgen + tshark benchmarks; SoC clock 8→10 MHz; tests_avv linked to SRAM (SRAM_0 uncached); tested on 2 Eth ports 100 Mb/s FD.
- `vlan_jira.md`: Comcores ticket "Priority-tagged frame leaves the switch with VID 0 instead of the port PVID" (PVID 200 repro; Medium; 723_0_005) → CS-3705 per final deck.
- `jira_final_comment.md`: ZeBu update email (68 % coverage).
- `prestart_draft.md` (2026-12-17): `bsp/product/soc/bumblebee/src/prestart.S` draft powering SRAM_1 before `_start` (LLP_BIU 0x0238D928, CPRSS_PWR12 0x00800130, SRAM1 ctrl 0x008005B8 / stat 0x008005BC, SRAM1 intr 0x00901018), linker `--entry=_prestart`, `.prestart` in corvi_sram.ld.
- `statistics.md` (2026-12-03): source of Confluence "Statistics Counters" page: IS 16 counters/port (row 0x40, counter RAM 0x1CC4), ES 4/port (0x24A4), QS 4 per (port,TC) 48 rows (0x2144); CONTROL/STATUS at 0x1B44/48, 0x1E44/48, 0x2444/48; CLEAR_ALL clears all ports (wait 10 µs); byte counting Eth = +FCS, SDMA none; port numbering 0-2 Eth, 3 CAN gateway, 4/5 SDMA.
- `tsn_switch_summary_draft.md` (§2.2), `final_intern_ppt.md` (§7), `psfp_design.md` (40 KB, PSFP design doc: frame path, table chain, sizes, CFG_TPU 0x1410, SP tables 0x1424-0x142c, CFG_HASH_SID 0x12ec, MASK_BITS 0x12f0, MASK_BYTES 0x1300, CB CONFIGURATION 0x13f4 / BANK_SWITCH 0x13f8 / INSERT_HASH 0x13fc / STREAM_HANDLE 0x1400 / STREAM_HASH 0x1404 / EXECUTE 0x1408, CFG_STI_TABLE 0x140c, SFI_TABLE_1/2 0x1430/0x1434 …), `psfp_test_case.md` (55 `name - description` PSFP tests; became sheet rows 134-188), `.psfp_chat_notes.md` (40 KB digest of PSFP chats 2026-12-23: findings — SFI pass counters; stream gate LEN ≥31 clamped / 5-bit wptr so 31/32-entry lists ignored (real max ~30), base/cycle time & buffer-select global across gates; CF only colour-aware; egress DEI never rewritten; no cycle-time error; driver weaknesses; CB no banking, real capacity 516; conflicts resolved: CIR bits 31:15; Jira table #1-#7 status; user prefs).
- Throughput: `~/docs/SDMA_RX_THROUGHPUT.md` / `~/some_imp_files/sdma_rx_throughput_sweep.md` (run 1408, 2026-11-23): max RX Mbps by frame size 64 B 5.35, 128 B 10.70, 256 B 21.40, 512 B 42.81, 1024 B 85.62, 1518 B 97.53 (offered 1-100 Mbps) + pktgen packets-in-5 s table. `latest_throughput.md` (2026-12-28): 64 B 3.49, 128 B 6.98, 256 B 13.96, 512 B 27.87, 1024 B 55.58, 1518 B 82.21 Mbps (configuration not stated in file; unclear why lower). `run1955_uart0.log` (12-03), `run2584_uart0.log` (12-28) raw logs.
- `~/docs/cmd.md`: PC-side commands (nmcli unmanage enx7cc2c63f088d / enp44s0, launch `test_automation.sh /dev/ttyUSB1` with AVV_ETH_IFACE_0/1 and AVV_UART_BAUD=9600; pktgen setup via /proc/net/pktgen).
- `~/docs/queue_drop_count_reasons.md` (12-01): drop_count per Comcores (Christopher): ETS almost full / enqueue FIFO almost full; per 723_0_005 RTL: list of drop sources by block.
- `~/docs/TSN_AVV_FEATURES.md` (11-25): remaining feature groups with offsets (MQPRIO, CBS, TAS, Qbu, PSFP, …; MACsec 0x2740 and CAN gateway out of scope).
- `~/docs/Internship_Work_Summary.md` (11-24): generic resume-style work summary (Linux, Git, FPGA bring-up, PHY, register, L2, SDMA, TPU, Scapy/pktgen/tshark, UART automation, PHY_TX/BRINGUP commands, C/Python).
- `~/docs/PPT_Outline.md` (11-24): college mid-term deck outline "Automated Validation Framework for an Ethernet Switch DMA Engine on FPGA" (13 slides; 4 phases: UART protocol, DMA tests, L2 tests, RX throughput).
- `~/docs/bb_ep1_design.html`: ZeBu kit design doc copy.
- `~/automation_scripts` (git): `elf_to_axi_tcl.py`, logs `uart2_avv_rgmii100.log` (10-29), `uart2_run_723_regaudit.log` (10-27).
- `~/hackathon/freertos-problem` (2026-08-04, sawinashe-mips "FreeRTOS ECU debug challenge") — participation repo, no user commits.
- Bitfiles kept locally `~/bitfiles`: 722_0_003 mram_fix zip (09-04), tsn_005_release (+_1 10-13, _2 10-14), `bb_release_20261020_RSoC_MTR`, `bb_emu_kit_v0758_20261126`, `pmod_j52_map` (12-16).

## 7. DELIVERABLES: decks / reports
- **Final company presentation** `~/presentations/final_presentation/Final_Presentation_GF_Template.pptx` (31 slides, 2026-12-23; hand-edited; generator `make_gf_template.py`, patches `patch_results_links.py`, `patch_why.py`); outline `~/some_imp_files/final_intern_ppt.md`: title, mentor Swapnil Agarwal, manager Prasad Jondhale; test plan 162 cases (134 switch, 28 SDMA); results table SDMA 28 planned / 27 coded / 25 R-SoC pass / 17 ZeBu pass; TSN Switch 134/120/105/94; total 162/147/130/111; issues table 1-12 with Comcores tickets: (1) disabled ingress queue — fixed 723_0_005; (2) 8 KB free space — IP limitation; (3) FDB BANK_B — fixed 723_0_005; (4) LLC rule 2 — fix 723_0_006 CS-3611; (5) ethertype trap on tagged also to FDB dest — 723_0_006 CS-3612; (6) LLC no match tagged — 723_0_006 CS-3673; (7) ingress header corrupted after queue reset — fixed 723_0_006 CS-3647; (8) VLAN trap beats Ethertype — doc fix 723_0_006; (9) CAN gateway echo — SW configuration CS-3678; (10) to-CPU override port 5 only — fix 723_0_007 CS-3671; (11) PORT_STATE CPU exemption SDMA 1 only — 723_0_007 CS-3672; (12) priority-tag keeps VID 0 — 723_0_007 CS-3705. Also CTF 100M→100M corruption CS-3715 (kt.md). RTL drops followed 722_0_003, 723_0_005, 723_0_006; driver drops 874_3_006, 874_3_007, 874_0_007.
- **End-term college deck** `~/Adarsh_Shared/Adarsh_SemWaiver/Adarsh_EndTerm_Presentation.pptx` (21 slides, 2026-12-30, anonymised): results "220+ test cases planned, 130 passed on FPGA, 140+ executed, 10+ hardware issues, 8+ technical documents".
- **End-term report** `.../Adarsh_EndTerm_Internship_Report.docx/.pdf` (2026-12-30; 9 chapters + appendices A command protocol, B example test case): 223 test cases (28 DMA, 134 L2 switch, 55 policing, 6 benchmarks); Table 14 executed/passed/failed: FPGA prototype 1 147/130/17 (88 %), FPGA prototype 2 78/71/7 (91 %), emulator 127/115/12 (91 %); Table 15 kinds of issues; case study "missing receive interrupt" (1-clock pulse vs level-triggered APLIC).
- **Mid-term report** `~/presentations/temp/Adarsh_Internship_Report.docx` (2026-12-05; titled "Training seminar report … Summer and Semester Internship at GlobalFoundries", Oct 2026, phases 1-4) and `Resources/Adarsh_Internship_Report_2.pdf` (18 pages, mid-term); mid-term deck `~/presentations/temp/clg_presentation.pptx` / `Adarsh_SemWaiver/Sample/Sample1.pptx` (13 slides "Automated Validation Framework for an Ethernet Switch DMA Engine on FPGA"); `Sample2.pptx` = copy of final company deck.
- Outlines: `Adarsh_SemWaiver/Presentation_Outline.md` (34 slides + backup, Part C internal list), `Report_Outline.md`.
- Non-internship decks in `~/presentations` (RideFlow, GateKeeper, GreenPulse, templates, uber_system_design_clone "RideFlow" C++ project with AI_HANDOFF.md/PROJECT_INTERVIEW_QA.md, Coursera certificate PDF) and Aditi deliverables — not part of the internship.

## APPENDIX A: BB_SDK_AVV.xlsx test rows (ID | name | P-SoC C | R-SoC D | ZeBu E | notes J truncated)

| ID | Name | P-SoC | R-SoC | ZeBu | Notes/desc |
|---|---|---|---|---|---|
| SDMA_AVV_000 | sdma_reg_reset_default_values | Pass | Pass | Pass |  |
| SDMA_AVV_001 | sdma_reg_read_write_access | Pass | Pass | Pass |  |
| SDMA_AVV_002 | sdma_reg_strobe_bit_self_clear | Pass | Pass | Pass |  |
| SDMA_AVV_003 | sdma_reg_reserved_field_handling | Pass | Pass | Pass |  |
| SDMA_AVV_004 | sdma_egress_frame_tx | Pass | Pass | Pass |  |
| SDMA_AVV_005 | sdma_egress_frame_size_variation | Pass | Pass | Pass |  |
| SDMA_AVV_006 | sdma_egress_queue_wraparound | Pass | Pass | Pass |  |
| SDMA_AVV_007 | sdma_egress_disabled_queue | Pass | Pass | Pass |  |
| SDMA_AVV_008 | sdma_halt_q_egress_fault | Pass | Pass | Pass |  |
| SDMA_AVV_009 | sdma_halt_q_egress_fault_recovery | Not Run | Pass | Pass |  |
| SDMA_AVV_010 | sdma_ingress_polling | Not Run | Pass | Pass |  |
| SDMA_AVV_011 | sdma_ingress_interrupt_generation | Pass | Pass | Pass |  |
| SDMA_AVV_012 | sdma_ingress_frame_rx | Pass | Pass | Pass |  |
| SDMA_AVV_013 | sdma_ingress_queue_exhaustion | Pass | Pass | Pass |  |
| SDMA_AVV_014 | sdma_ingress_queue_recovery | Fail | Pass | Pass |  |
| SDMA_AVV_015 | sdma_ingress_frame_size_variation | Pass | Pass | Pass |  |
| SDMA_AVV_016 | sdma_ingress_queue_wraparound | Pass | Pass | Pass |  |
| SDMA_AVV_017 | sdma_ingress_disabled_queue | Not Run | Fail | Not Run |  |
| SDMA_AVV_018 | sdma_ingress_correct_descriptor | Pass | Pass | Pass |  |
| SDMA_AVV_019 | sdma_self_port_loopback | Pass | Pass | Pass |  |
| SDMA_AVV_020 | sdma_cpu_port_misconfiguration_drop | Pass | Pass | Pass |  |
| SDMA_AVV_021 | sdma_long_duration_tx | Pass | Pass | Not Run |  |
| SDMA_AVV_022 | sdma_long_duration_rx | Pass | Pass | Not Run |  |
| SDMA_AVV_023 | sdma_cpu_port_unmarked_fdb_forwarding | Pass | Pass | Pass |  |
| SDMA_AVV_024 | sdma_long_duration_tx_rx | Not Run | Pass | Not Run |  |
| SDMA_AVV_025 | sdma_all_ports_simultaneous_rx | Not Run | Pass | Not Run |  |
| SDMA_AVV_026 | sdma_all_ports_basic_tx_rx | Not Run | Not Run | Not Run |  |
| SDMA_AVV_027 | sdma_bidirectional_loopback | Not Run | Not Run | Not Run |  |
| SWITCH_AVV_000 | switch_reg_reset_default_values | Pass | Pass | Not Run |   |
| SWITCH_AVV_001 | switch_reg_read_write_access | Pass | Pass | Not Run |   |
| SWITCH_AVV_002 | switch_reg_strobe_bit_self_clear | Pass | Pass | Not Run |   |
| SWITCH_AVV_003 | switch_reg_reserved_field_handling | Pass | Pass | Not Run |   |
| SWITCH_AVV_004 | switch_fdb_insert_table_bank_a | Pass | Pass | Pass | Verify successful insertion of an FDB entry into the selected FDB tabl |
| SWITCH_AVV_005 | switch_fdb_insert_table_bank_b | Fail | Pass | Pass | Verify successful insertion of an FDB entry into the selected FDB tabl |
| SWITCH_AVV_006 | switch_fdb_insert_cam | Pass | Pass | Pass | Verify successful insertion of an FDB entry into the CAM cache. |
| SWITCH_AVV_007 | switch_fdb_capacity_limit | Pass | Pass | Not Run | Verify FDB tables and CAM cache accept entries up to their maximum sup |
| SWITCH_AVV_008 | switch_fdb_entry_remove_table | Pass | Pass | Pass | Verify successful removal of an entry from an FDB hash table. |
| SWITCH_AVV_009 | switch_fdb_entry_remove_cam | Pass | Pass | Pass | Verify successful removal of an entry from the CAM cache. |
| SWITCH_AVV_010 | switch_fdb_cam_persist_bank_switch | Pass | Pass | Pass | Insert an entry into the CAM cache, toggle the active bank (A→B and B→ |
| SWITCH_AVV_011 | switch_fdb_cam_survives_flush | Pass | Pass | Pass | Insert entries into both a bank table and CAM, flush only the bank tab |
| SWITCH_AVV_012 | switch_fdb_exact_match_same_hash | Pass | Pass | Pass | Insert an FDB entry with a known hash index and verify that FDB lookup |
| SWITCH_AVV_013 | switch_learning_fifo_new_source_mac | Pass | Pass | Pass | Verify newly observed Source MAC+VID entries generate a learning event |
| SWITCH_AVV_014 | switch_learning_fifo_field_extraction | Pass | Pass | Pass | Verify Source MAC address, VLAN ID, and ingress port information are c |
| SWITCH_AVV_015 | switch_learning_fifo_full | Pass | Pass | Pass | Verify learning fifo gets full after storing 16 entries and Full bit i |
| SWITCH_AVV_016 | switch_learning_mac_move_update | Not Run | Pass | Pass | Verify that when a previously learned MAC+VID is received on a differe |
| SWITCH_AVV_017 | switch_learning_duplicate_source_mac | Pass | Pass | Pass | Verify repeated frames from an already learned Source MAC+VID do not g |
| SWITCH_AVV_018 | switch_hash_generation | Not Run | Pass | Pass | Verify hash values generated by hardware match the configured hash alg |
| SWITCH_AVV_019 | switch_hash_configuration_mismatch | Not Run | Pass | Pass | Verify forwarding lookups fail when software and hardware are configur |
| SWITCH_AVV_020 | switch_hash_simple_ignores_vid2fid | Not Run | Pass | Pass | Verify Simple hash ignores vid-2-fid mapping. |
| SWITCH_AVV_021 | switch_unicast_known_forwarding | Not Run | Pass | Pass | Verify a known unicast frame (FDB hit) is forwarded exclusively to the |
| SWITCH_AVV_022 | switch_unicast_unknown_flood_port_mask | Not Run | Pass | Pass | Verify unknown unicast frames are flooded to exactly the ports set in  |
| SWITCH_AVV_023 | switch_unicast_unknown_flood_disabled_drop | Not Run | Pass | Pass | Verify unknown unicast frames are dropped (not forwarded anywhere) whe |
| SWITCH_AVV_024 | switch_multicast_known_forwarding | Not Run | Pass | Pass | Verify a frame to a known multicast address is forwarded only to the p |
| SWITCH_AVV_025 | switch_multicast_unknown_flood_port_mask | Not Run | Pass | Pass | Verify unknown multicast frames are flooded to exactly the ports set i |
| SWITCH_AVV_026 | switch_broadcast_flood_port_mask | Not Run | Pass | Pass | Verify broadcast frames are flooded to exactly the ports set in the co |
| SWITCH_AVV_027 | switch_broadcast_cpu_override | Not Run | Fail | Fail | Verify that when the broadcast-to-CPU bit is set, broadcast frames are |
| SWITCH_AVV_028 | switch_multicast_cpu_override | Not Run | Fail | Fail | Verify that when the multicast-to-CPU bit is set, multicast frames are |
| SWITCH_AVV_029 | switch_multicast_unknown_flood_disabled_independent | Not Run | Pass | Pass | Verify unknown multicast frames are dropped when multicast flooding is |
| SWITCH_AVV_030 | switch_aging_seen_bit_update | Not Run | Pass | Not Run | Verify FDB lookup activity updates the aging indication for recently s |
| SWITCH_AVV_031 | switch_aging_dual_bank_operation | Not Run | Pass | Not Run | Verify aging operates correctly across both aging banks and entries ar |
| SWITCH_AVV_032 | switch_bank_switch_operation | Not Run | Pass | Not Run | Verify software can populate the inactive bank while switch hardware c |
| SWITCH_AVV_033 | switch_vlan_accept_tagged_tagged_only | Pass | Pass | Pass | Verify that a tagged frame is accepted when received on a port configu |
| SWITCH_AVV_034 | switch_vlan_drop_untagged_tagged_only | Pass | Pass | Pass | Verify that an untagged frame is dropped when received on a port confi |
| SWITCH_AVV_035 | switch_vlan_drop_tagged_untagged_only | Pass | Pass | Pass | Verify that a tagged frame is dropped when received on a port configur |
| SWITCH_AVV_036 | switch_vlan_accept_untagged_untagged_only | Pass | Pass | Pass | Verify that an untagged frame is accepted when received on a port conf |
| SWITCH_AVV_037 | switch_vlan_accept_tagged_admit_all | Pass | Pass | Pass | Verify that a tagged frame is accepted when received on a port configu |
| SWITCH_AVV_038 | switch_vlan_accept_untagged_admit_all | Pass | Pass | Pass | Verify that an untagged frame is accepted when received on a port conf |
| SWITCH_AVV_039 | switch_vlan_tagged_unaffected_by_vlan_processing | Pass | Pass | Pass | Verify that a tagged frame received on a port with VLAN processing ena |
| SWITCH_AVV_040 | switch_vlan_untagged_assigned_port_defaults | Pass | Pass | Pass | Verify that an untagged frame received on a port with VLAN processing  |
| SWITCH_AVV_041 | switch_vlan_priority_tagged_accept_afts | Pass | Pass | Pass | Verify that a priority-tagged frame (TPID matching cfg_qinq.tpid, VID  |
| SWITCH_AVV_042 | switch_vlan_priority_tagged_unaffected_by_vlan_processing | Pass | Pass | Pass | Verify that a priority-tagged frame (VID = 0) received on a port with  |
| SWITCH_AVV_043 | switch_vlan_add_entry | Pass | Pass | Pass | Verify successful insertion of a VLAN entry with the valid VLAN ID (sa |
| SWITCH_AVV_044 | switch_vlan_remove_entry | Pass | Pass | Pass | Verify successful removal of an existing VLAN entry and its associated |
| SWITCH_AVV_045 | switch_vlan_flush_table | Pass | Pass | Not Run | Verify that all VLAN entries can be removed successfully after filling |
| SWITCH_AVV_046 | switch_broadcast_flood | Not Run | Pass | Pass | Verify that broadcast traffic is flooded only to ports that are member |
| SWITCH_AVV_047 | switch_unknown_ucast_flood | Not Run | Pass | Pass | Verify that unknown unicast traffic is flooded only to ports that are  |
| SWITCH_AVV_048 | switch_unknown_mcast_flood | Not Run | Pass | Pass | Verify that unknown multicast traffic is flooded only to ports that ar |
| SWITCH_AVV_049 | switch_fdb_hit_valid_fid | Not Run | Pass | Pass | Verify successful FDB lookup and forwarding for a known unicast frame  |
| SWITCH_AVV_050 | switch_fdb_miss_invalid_fid | Not Run | Pass | Pass | Verify that FDB lookup results in a miss for a known unicast destinati |
| SWITCH_AVV_051 | switch_vlan_egress_tagged_keeps_tag | Pass | Pass | Pass | Verify that a tagged frame received with VID != egress PVID leaves a t |
| SWITCH_AVV_052 | switch_vlan_egress_tagged_native_vid_stripped | Pass | Pass | Pass | Verify that a tagged frame whose VID equals the egress port PVID (nati |
| SWITCH_AVV_053 | switch_vlan_egress_tagged_untagged_ingress_inserts_pvid | Pass | Pass | Pass | Verify that an untagged frame received on a port with VLAN processing  |
| SWITCH_AVV_054 | switch_vlan_egress_tagged_untagged_ingress_vlan_disabled_bypass | Pass | Pass | Pass | Verify that an untagged frame received on a port with VLAN processing  |
| SWITCH_AVV_055 | switch_vlan_egress_prio_tagged_forces_vid_zero | Pass | Pass | Pass | Verify that a tagged frame leaves a priority-tagged egress port with i |
| SWITCH_AVV_056 | switch_vlan_egress_prio_tagged_untagged_ingress_inserts_prio_tag | Pass | Pass | Pass | Verify that an untagged frame received on a port with VLAN processing  |
| SWITCH_AVV_057 | switch_vlan_egress_prio_tagged_untagged_ingress_vlan_disabled_bypass | Pass | Pass | Pass | Verify that an untagged frame received on a port with VLAN processing  |
| SWITCH_AVV_058 | switch_vlan_egress_untagged_strips_tag | Pass | Pass | Pass | Verify that a tagged frame leaves an untagged egress port with its VLA |
| SWITCH_AVV_059 | switch_vlan_egress_untagged_untagged_ingress_stays_untagged | Pass | Pass | Pass | Verify that an untagged frame received on a port with VLAN processing  |
| SWITCH_AVV_060 | switch_vlan_forward_member_port | Not Run | Pass | Pass | Verify that a frame is transmitted successfully when the destination e |
| SWITCH_AVV_061 | switch_vlan_drop_nonmember_port | Not Run | Pass | Pass | Verify that a frame is discarded when the destination egress port is n |
| SWITCH_AVV_062 | switch_trap_ethertype_rule_capacity | Fail | Fail | Fail | Verify all available Ethertype trap entries can be configured successf |
| SWITCH_AVV_063 | switch_trap_mac_rule_capacity | Pass | Pass | Pass | Verify all available MAC trap entries can be configured successfully a |
| SWITCH_AVV_064 | switch_trap_llc_rule_capacity | Fail | Fail | Fail | Verify all available LLC trap entries can be configured successfully a |
| SWITCH_AVV_065 | switch_trap_vlan_rule_capacity | Pass | Pass | Pass | Verify all available VLAN trap entries can be configured successfully  |
| SWITCH_AVV_066 | switch_trap_ethertype_miss_forwarding | Fail | Fail | Fail | Verify a frame with an unconfigured Ethertype is not trapped and follo |
| SWITCH_AVV_067 | switch_trap_mac_miss_forwarding | Pass | Pass | Pass | Verify a frame whose destination MAC has no trap rule is not trapped a |
| SWITCH_AVV_068 | switch_trap_llc_miss_forwarding | Pass | Pass | Pass | Verify a frame with an unconfigured LLC DSAP/SSAP is not trapped and f |
| SWITCH_AVV_069 | switch_trap_vlan_miss_forwarding | Pass | Pass | Pass | Verify a frame with an unconfigured VLAN ID is not trapped and follows |
| SWITCH_AVV_070 | switch_trap_all_per_port | Pass | Pass | Pass | Verify TRAP_ALL functionality traps all received frames on the selecte |
| SWITCH_AVV_071 | switch_trap_ethertype_rule_remove | Fail | Fail | Fail | Verify removing an Ethertype trap rule stops it from trapping matching |
| SWITCH_AVV_072 | switch_trap_mac_rule_remove | Pass | Pass | Pass | Verify removing a MAC trap rule stops it from trapping matching frames |
| SWITCH_AVV_073 | switch_trap_llc_rule_remove | Pass | Pass | Pass | Verify removing an LLC trap rule stops it from trapping matching frame |
| SWITCH_AVV_074 | switch_trap_vlan_rule_remove | Pass | Pass | Pass | Verify removing a VLAN trap rule stops it from trapping matching frame |
| SWITCH_AVV_075 | switch_trap_untagged_aft_untagged_only | Pass | Pass | Pass | Verify that untagged frames are trapped by the MAC, EtherType, and LLC |
| SWITCH_AVV_076 | switch_trap_untagged_aft_admit_all | Pass | Pass | Pass | Verify that untagged frames are trapped by the MAC, EtherType, and LLC |
| SWITCH_AVV_077 | switch_trap_untagged_vlan_disabled_aft_untagged_only | Pass | Pass | Pass | Verify that untagged frames are trapped by the MAC, EtherType, and LLC |
| SWITCH_AVV_078 | switch_trap_untagged_vlan_disabled_aft_admit_all | Pass | Pass | Pass | Verify that untagged frames are trapped by the MAC, EtherType, and LLC |
| SWITCH_AVV_079 | switch_trap_multiple_rule_match | Fail | Fail | Fail | Verify that a frame matching several trap rules at once is trapped exa |
| SWITCH_AVV_080 | switch_trap_llc_tagged | Not Run | Fail | Not Run |  |
| SWITCH_AVV_081 | fmr_force_store_and_forward_mode | Not Run | Blocked | Not Run | Verify that config_mode=0 forces Store-and-Forward forwarding for all  |
| SWITCH_AVV_082 | fmr_single_traffic_class_ctf_enable | Not Run | Blocked | Not Run | Verify that only the selected traffic class uses Cut-Through Forwardin |
| SWITCH_AVV_083 | fmr_all_traffic_classes_ctf_enable | Not Run | Blocked | Not Run | Verify that all traffic classes use Cut-Through Forwarding when all ct |
| SWITCH_AVV_084 | fmr_ctf_reception_disabled_port | Not Run | Blocked | Not Run | Verify that frames received on ports not enabled in the ctf_reception  |
| SWITCH_AVV_085 | fmr_ctf_tc_port_combination | Not Run | Blocked | Not Run | Verify that Cut-Through Forwarding is applied only when both the traff |
| SWITCH_AVV_086 | fmr_non_cpu_forwarding_disable_enable | Not Run | Pass | Pass | Verify that non-CPU traffic is not forwarded when disable_forwarding i |
| SWITCH_AVV_087 | fmr_cpu_traffic_forwarding_bypass | Not Run | Fail | Fail | Verify that CPU-originated traffic continues to be forwarded even when |
| SWITCH_AVV_088 | fmr_invalid_speed_configuration_fallback | Not Run | Blocked | Not Run | Verify that FMR falls back to Store-and-Forward forwarding and does no |
| SWITCH_AVV_089 | fmr_ctf_bad_fcs_frame_propagation | Not Run | Blocked | Not Run | Verify that frames with invalid FCS are forwarded through the switch i |
| SWITCH_AVV_090 | fmr_store_and_forward_bad_fcs_filtering | Not Run | Blocked | Not Run | Verify that frames with invalid FCS are dropped before transmission in |
| SWITCH_AVV_091 | fmr_rx_mirroring_single_port | Not Run | Pass | Pass | Verify that frames received on a selected source port are mirrored to  |
| SWITCH_AVV_092 | fmr_rx_mirroring_multiple_ports | Not Run | Pass | Pass | Verify that frames received on multiple selected source ports are mirr |
| SWITCH_AVV_093 | fmr_tx_mirroring_single_port | Not Run | Pass | Pass | Verify that frames transmitted from a selected source port are mirrore |
| SWITCH_AVV_094 | fmr_tx_mirroring_multiple_ports | Not Run | Pass | Pass | Verify that frames transmitted from multiple selected source ports are |
| SWITCH_AVV_095 | fmr_combined_rx_tx_mirroring | Not Run | Pass | Pass | Verify that both received and transmitted frames are mirrored simultan |
| SWITCH_AVV_096 | fmr_mirror_destination_port_rotation | Not Run | Pass | Pass | Verify that mirrored traffic is redirected to the configured mirror de |
| SWITCH_AVV_097 | fmr_mirror_frame_integrity | Not Run | Not Run | Not Run | Verify that mirrored frames preserve the original frame contents, VLAN |
| SWITCH_AVV_098 | fmr_ctf_rx_mirroring_interaction | Not Run | Fail | Not Run | Verify that frames forwarded using Cut-Through mode are correctly mirr |
| SWITCH_AVV_099 | fmr_ctf_tx_mirroring_interaction | Not Run | Fail | Not Run | Verify that frames forwarded using Cut-Through mode are correctly mirr |
| SWITCH_AVV_100 | fmr_rx_mirroring_with_forwarding_disabled | Not Run | Pass | Pass | Verify that frames received on a port configured for RX mirroring are  |
| SWITCH_AVV_101 | fmr_tx_mirroring_with_forwarding_disabled | Not Run | Pass | Pass | Verify that frames transmitted from a port configured for TX mirroring |
| SWITCH_AVV_102 | fmr_mirroring_with_mirror_port_forwarding_disabled | Not Run | Pass | Pass | Verify that no mirrored copy reaches the mirror destination port when  |
| SWITCH_AVV_103 | fmr_ctf_frer_enable | Not Run | Blocked | Not Run | Verify that FRER traffic received on a port enabled in the ctf_frer ma |
| SWITCH_AVV_104 | fmr_ctf_frer_disable | Not Run | Blocked | Not Run | Verify that FRER traffic received on a port not enabled in the ctf_fre |
| SWITCH_AVV_105 | switch_stats_rx_clear_all | Not Run | Pass | Pass | Verify that writing CLEAR_ALL 1 then 0 zeroes the ingress statistics c |
| SWITCH_AVV_106 | switch_stats_rx_byte_eth | Not Run | Pass | Pass | Verify that the RX byte count of an Ethernet port increases by the fra |
| SWITCH_AVV_107 | switch_stats_rx_byte_sdma | Not Run | Pass | Pass | Verify that the RX byte count of an SDMA port increases by the frame l |
| SWITCH_AVV_108 | switch_stats_rx_ucast_eth | Not Run | Pass | Pass | Verify that N unicast frames received on an Ethernet port increase the |
| SWITCH_AVV_109 | switch_stats_rx_ucast_sdma | Not Run | Pass | Pass | Verify that N unicast frames sent from SDMA increase the unicast count |
| SWITCH_AVV_110 | switch_stats_rx_mcast_eth | Not Run | Pass | Pass | Verify that N multicast frames received on an Ethernet port increase t |
| SWITCH_AVV_111 | switch_stats_rx_mcast_sdma | Not Run | Fail | Fail | Verify that N multicast frames sent from SDMA increase the multicast c |
| SWITCH_AVV_112 | switch_stats_rx_bcast_eth | Not Run | Pass | Pass | Verify that N broadcast frames received on an Ethernet port increase t |
| SWITCH_AVV_113 | switch_stats_rx_bcast_sdma | Not Run | Fail | Fail | Verify that N broadcast frames sent from SDMA increase the broadcast c |
| SWITCH_AVV_114 | switch_stats_rx_drop_eth | Not Run | Blocked | Not Run | Verify that a frame with a bad FCS received on an Ethernet port increa |
| SWITCH_AVV_115 | switch_stats_rx_undersize_eth | Not Run | Pass | Not Run | Verify that a frame shorter than 64 bytes received on an Ethernet port |
| SWITCH_AVV_116 | switch_stats_rx_oversize_eth | Not Run | Pass | Not Run | Verify that a frame longer than the port's maximum frame size received |
| SWITCH_AVV_117 | switch_stats_tx_clear_all | Not Run | Pass | Pass | Verify that writing CLEAR_ALL 1 then 0 zeroes the egress statistics co |
| SWITCH_AVV_118 | switch_stats_tx_byte_eth | Not Run | Pass | Pass | Verify that the TX byte count of an Ethernet port increases by the fra |
| SWITCH_AVV_119 | switch_stats_tx_byte_sdma | Not Run | Pass | Pass | Verify that the TX byte count of an SDMA port increases by the frame l |
| SWITCH_AVV_120 | switch_stats_tx_ucast_eth | Not Run | Pass | Pass | Verify that N unicast frames transmitted on an Ethernet port increase  |
| SWITCH_AVV_121 | switch_stats_tx_ucast_sdma | Not Run | Pass | Pass | Verify that N unicast frames delivered to SDMA increase the unicast co |
| SWITCH_AVV_122 | switch_stats_tx_mcast_eth | Not Run | Pass | Pass | Verify that N multicast frames transmitted on an Ethernet port increas |
| SWITCH_AVV_123 | switch_stats_tx_mcast_sdma | Not Run | Fail | Fail | Verify that N multicast frames delivered to SDMA increase the multicas |
| SWITCH_AVV_124 | switch_stats_tx_bcast_eth | Not Run | Pass | Pass | Verify that N broadcast frames transmitted on an Ethernet port increas |
| SWITCH_AVV_125 | switch_stats_tx_bcast_sdma | Not Run | Fail | Fail | Verify that N broadcast frames delivered to SDMA increase the broadcas |
| SWITCH_AVV_126 | switch_stats_tx_flood_per_port | Not Run | Fail | Not Run | Verify that one broadcast frame flooded to several ports increases the |
| SWITCH_AVV_127 | switch_stats_tx_filtered_no_count | Not Run | Pass | Pass | Verify that a frame that is not forwarded to a port does not raise tha |
| SWITCH_AVV_128 | switch_stats_q_clear_all | Not Run | Pass | Pass | Verify that writing CLEAR_ALL 1 then 0 zeroes the queue statistics cou |
| SWITCH_AVV_129 | switch_stats_q_enqueue_tc | Not Run | Pass | Pass | Verify that N frames received on a port with one PCP increase the enqu |
| SWITCH_AVV_130 | switch_stats_q_dequeue_tc | Not Run | Pass | Pass | Verify that after N frames are transmitted, the dequeued count of the  |
| SWITCH_AVV_131 | switch_stats_q_sdma_queue | Not Run | Pass | Pass | Verify that frames sent from an SDMA port raise the enqueued count of  |
| SWITCH_AVV_132 | switch_stats_q_flood_per_port | Not Run | Pass | Pass | Verify that one flooded broadcast frame increases the enqueued count b |
| SWITCH_AVV_133 | switch_stats_q_drop_cnt_tests | Not Run | Not Run | Not Run | Waiting on the reply of comcores after It will create the test cases |
| SWITCH_AVV_134 | switch_cb_hash_generation_simple | Not Run | Not Run | Not Run | Verify the CB lookup engine generates the bucket hash and sub-hash wit |
| SWITCH_AVV_135 | switch_cb_hash_generation_rj | Not Run | Not Run | Not Run | Verify the CB lookup engine generates the bucket hash and sub-hash wit |
| SWITCH_AVV_136 | switch_cb_hash_htype_match | Not Run | Not Run | Not Run | Verify that for every CFG_HASH_SID.HTYPE value (0x0–0xF), the CB looku |
| SWITCH_AVV_137 | switch_cb_match_mask_regions | Not Run | Not Run | Not Run | Verify the CB lookup hashes only the bits selected by the match mask,  |
| SWITCH_AVV_138 | switch_cb_insert_hash_table | Not Run | Not Run | Not Run | Verify a CB entry inserted at its software-computed bucket in Table 0  |
| SWITCH_AVV_139 | switch_cb_insert_cam | Not Run | Not Run | Not Run | Verify a CB entry inserted into each CAM slot (0–3) is hit with both h |
| SWITCH_AVV_140 | switch_cb_capacity_limit | Not Run | Not Run | Not Run | Verify the CB lookup engine holds 516 entries (Table 0: 256 buckets, T |
| SWITCH_AVV_141 | switch_cb_remove_hash_table | Not Run | Not Run | Not Run | Verify a CB entry removed from Table 0 and, separately, from Table 1 i |
| SWITCH_AVV_142 | switch_cb_remove_cam | Not Run | Not Run | Not Run | Verify a CB entry removed from each CAM slot (0–3) is no longer hit: t |
| SWITCH_AVV_143 | switch_qci_sti_insert | Not Run | Not Run | Not Run | Verify 8 STI entries for one stream handle (PCP 0–7, each mapped to a  |
| SWITCH_AVV_144 | switch_qci_sti_capacity_limit | Not Run | Not Run | Not Run | Verify the STI table holds 2048 entries (256 stream handles × PCP 0–7) |
| SWITCH_AVV_145 | switch_qci_sti_remove | Not Run | Not Run | Not Run | Verify an STI entry rewritten with SFI_ID_VLD = 0 is removed: the fram |
| SWITCH_AVV_146 | switch_qci_sti_sfi_id_vld | Not Run | Not Run | Not Run | Verify SFI filter_match increments only when the STI entry has SFI_ID_ |
| SWITCH_AVV_147 | switch_tpu_stream_parameter_table_read | Not Run | Not Run | Not Run | Verify the read-only Stream Parameter Table registers read their expec |
| SWITCH_AVV_148 | switch_tpu_enable | Not Run | Not Run | Not Run | Verify PSFP policing is applied only when CFG_TPU.EN = 1, using stream |
| SWITCH_AVV_149 | switch_tpu_trapped_frame_exempt | Not Run | Not Run | Not Run | Verify PSFP is not applied to frames the switch traps to the CPU, usin |
| SWITCH_AVV_150 | switch_tpu_cpu_port_ingress_exempt | Not Run | Not Run | Not Run | Verify PSFP is not applied to frames received on a CPU port, using a s |
| SWITCH_AVV_151 | switch_sfi_insert | Not Run | Not Run | Not Run | Verify an SFI entry written to the SFI table takes effect on the frame |
| SWITCH_AVV_152 | switch_sfi_capacity_limit | Not Run | Not Run | Not Run | Verify the SFI table holds 256 entries (SFI 0–255, each mapped from it |
| SWITCH_AVV_153 | switch_sfi_remove | Not Run | Not Run | Not Run | Verify an SFI entry is removed by clearing the SFI_ID_VLD bit of the S |
| SWITCH_AVV_154 | switch_sfi_sgi_id_selects_gate | Not Run | Not Run | Not Run | Verify the SGI_ID in an SFI entry selects the stream gate applied to t |
| SWITCH_AVV_155 | switch_sfi_fmi_id_selects_meter | Not Run | Not Run | Not Run | Verify the FMI_ID in an SFI entry selects the flow meter applied to th |
| SWITCH_AVV_156 | switch_sfi_fm_en | Not Run | Not Run | Not Run | Verify the flow meter is applied only when the SFI has FM_EN = 1, with |
| SWITCH_AVV_157 | switch_sfi_sbdtofe | Not Run | Not Run | Not Run | Verify the SFI's oversize blocking (SBDTOFE) with MaxSDUSize = 500 byt |
| SWITCH_AVV_158 | switch_fmi_insert | Not Run | Not Run | Not Run | Verify an FMI entry written to the FMI table polices the frames of the |
| SWITCH_AVV_159 | switch_fmi_capacity_limit | Not Run | Not Run | Not Run | Verify the FMI table holds 16 entries (FMI 0–15, each used by its own  |
| SWITCH_AVV_160 | switch_fmi_remove | Not Run | Not Run | Not Run | Verify a stream stops being policed once its FMI entry is removed: the |
| SWITCH_AVV_161 | switch_fmi_cbs_cap | Not Run | Not Run | Not Run | Verify the committed bucket refills only up to CBS (CBS = 1000 bytes,  |
| SWITCH_AVV_162 | switch_fmi_ebs_cap | Not Run | Not Run | Not Run | Verify the excess bucket refills only up to EBS (CBS = CIR = 0, EBS =  |
| SWITCH_AVV_163 | switch_fmi_cir_rate | Not Run | Not Run | Not Run | Verify the committed bucket refills at CIR (CBS = 1000 bytes, EBS = EI |
| SWITCH_AVV_164 | switch_fmi_eir_rate | Not Run | Not Run | Not Run | Verify the excess bucket refills at EIR (CBS = CIR = 0, EBS = 1000 byt |
| SWITCH_AVV_165 | switch_fmi_mafre | Not Run | Not Run | Not Run | Verify that with MAFRE = 1 one red frame makes the meter drop every la |
| SWITCH_AVV_166 | switch_fmi_doy | Not Run | Not Run | Not Run | Verify DOY drops yellow frames only (CBS = CIR = 0, EBS = 10000 bytes, |
| SWITCH_AVV_167 | switch_fmi_cf | Not Run | Not Run | Not Run | Verify CF = 1 adds the committed bucket's overflow to the excess bucke |
| SWITCH_AVV_168 | switch_fmi_cm_color_aware | Not Run | Not Run | Not Run | Verify CM = 1 (color-aware) meters each frame against the bucket of it |
| SWITCH_AVV_169 | switch_fmi_no_color_promotion | Not Run | Not Run | Not Run | Verify that in color-aware mode (CM = 1) a frame's color is never prom |
| SWITCH_AVV_170 | switch_fmi_dei_marking | Not Run | Not Run | Not Run | Verify the meter writes the frame's final color into its egress DEI bi |
| SWITCH_AVV_171 | switch_sgi_static_state | Not Run | Not Run | Not Run | Verify each of the 4 stream gates in static state passes or drops all  |
| SWITCH_AVV_172 | switch_sgi_closed_drop_not_recovered | Not Run | Not Run | Not Run | Verify frames dropped by a closed stream gate are discarded and not he |
| SWITCH_AVV_173 | switch_sgi_static_ipv | Not Run | Not Run | Not Run | Verify each of the 4 stream gates in static state assigns the frame's  |
| SWITCH_AVV_174 | switch_sgate_gcl_admin_to_oper | Not Run | Not Run | Not Run | Verify a GCL written as the admin schedule becomes the operational sch |
| SWITCH_AVV_175 | switch_sgate_gcl_list_max | Not Run | Not Run | Not Run | Verify a gate schedule with SupportedListMax (32) GCL entries is accep |
| SWITCH_AVV_176 | switch_sgate_oper_values_read | Not Run | Not Run | Not Run | Verify the operational values of each of the 4 gates after switching t |
| SWITCH_AVV_177 | switch_sgate_cfg_ch_err_base_time | Not Run | Not Run | Not Run | Verify CFG_CH_ERR is set when the admin base time is in the past (curr |
| SWITCH_AVV_178 | switch_sgate_cfg_ch_err_cycle_time | Not Run | Not Run | Not Run | Verify CFG_CH_ERR is set when the admin cycle time is invalid (cycle t |
| SWITCH_AVV_179 | switch_sgate_gcl_entry_ipv | Not Run | Not Run | Not Run | Verify each GCL entry of a gate schedule assigns the frame's internal  |
| SWITCH_AVV_180 | switch_sgate_gcl_entry_iom | Not Run | Not Run | Not Run | Verify the IntervalOctetMax of each GCL entry in a gate schedule is en |
| SWITCH_AVV_181 | switch_sgi_gcdtire | Not Run | Not Run | Not Run | Verify GCDTIRE = 1 closes the gate permanently after a frame arrives w |
| SWITCH_AVV_182 | switch_sgi_gcdtoee | Not Run | Not Run | Not Run | Verify GCDTOEE = 1 closes the gate permanently after a frame exceeds t |
| SWITCH_AVV_183 | switch_sfi_stat_filter_match | Not Run | Not Run | Not Run | Verify filter_match counts every frame mapped to the SFI, whether or n |
| SWITCH_AVV_184 | switch_sfi_stat_max_sdu_pass | Not Run | Not Run | Not Run | Verify max_sdu_pass counts frames within MaxSDUSize, whether or not a  |
| SWITCH_AVV_185 | switch_sfi_stat_max_sdu_drop | Not Run | Not Run | Not Run | Verify max_sdu_drop counts frames above MaxSDUSize: N frames above Max |
| SWITCH_AVV_186 | switch_sfi_stat_gate_pass | Not Run | Not Run | Not Run | Verify gate_pass counts frames that pass the stream gate, whether or n |
| SWITCH_AVV_187 | switch_sfi_stat_gate_drop | Not Run | Not Run | Not Run | Verify gate_drop counts frames dropped by a closed stream gate: N fram |
| SWITCH_AVV_188 | switch_sfi_stat_fmi_drop | Not Run | Not Run | Not Run | Verify fmi_drop counts frames marked red and dropped by the flow meter |
| SWITCH_BENCH_001 | bench_l2_throughput_eth0_to_eth1 | Not Run | Not Run | Not Run |  |
| SWITCH_BENCH_002 | bench_l2_latency_eth0_to_eth1 | Not Run | Not Run | Not Run |  |
| SWITCH_BENCH_003 | bench_l3_throughput | Not Run | Not Run | Not Run |  |
| SWITCH_BENCH_004 | bench_l3_latency | Not Run | Not Run | Not Run |  |
| SWITCH_BENCH_005 | bench_l4_throughput | Not Run | Not Run | Not Run |  |
| SWITCH_BENCH_006 | bench_l4_latency | Not Run | Not Run | Not Run |  |

## ARTIFACT INVENTORY

### Code / repo
- `~/work` (swp-sdk-ravendrive-nw) branch `feat/avv_switch` HEAD 7275199e — AVV suite + baremetal tests; see §1.
- `~/work/tests/tests_avv/src/{avv_main.c, avv_eth_common.c, avv_automation.c, avv_sdma_egress.c, avv_sdma_ingress.c, avv_fdb.c, avv_learning.c, avv_trap.c, avv_vlan.c, avv_fmr.c, avv_statistics.c, avv_psfp.c, switch_benchmark.c}` — AVV test groups (162 TEST blocks).
- `~/work/tests/tests_avv/inc/{avv_automation.h, avv_eth_common.h, avv_fdb.h, avv_psfp.h, avv_sdma.h, avv_trap.h, avv_vlan.h}` — AVV headers.
- `~/work/tests/tests_avv/scripts/{test_automation.py, test_automation.sh}` — PC-side UART1/Scapy/tshark/pktgen automation partner.
- `~/work/tests/tests_avv/tests_avv-nw.test.yaml` — RSoC regression YAML (branch feat/regression-testing-rsoc).
- `~/work/tests/tests_baremetal/src/test_{phy,sram,misc,sdma,mdio_gbl,switch_*}.c` — PHY/SRAM/register tests.
- `~/work/tests/tests_manual/src/test_phy_{linkdown,loopback}.c` — manual PHY tests.
- `~/work/middleware/diag_test/{bringup.c,bringup.h,diag.c}` — bring-up diag commands (PHY BIST TX, link check, raw SDMA TX/RX).
- `~/automation_scripts/elf_to_axi_tcl.py` (+ `~/claude_adarsh/tools/automation_scripts/`) — ELF→JTAG-AXI Tcl fast loader.
- `~/some_imp_files/zebu_auto/` and `~/claude_adarsh/zebu/zebu_auto/{zrun.sh, test_automation.py, test_automation.sh, zparse.py, zsel.py, zsummary.py, zxlsx.py, requirements.txt}` — ZeBu run/parse/xlsx tooling.
- `~/.claude/skills/update-test-plan/{SKILL.md, update_test_plan.py}` — FRQ log → test plan column D updater.
- `~/claude/work-repo/.claude/skills/{avv-test-style, fpga-run, pdf-read-nodeps}` and `.claude/workflows/two-phy-port-audit.js` — user-specific Claude skills/workflow.

### Test plans
- `~/test_plans/BB_SDK_AVV.xlsx` — live BumbleBee AVV workbook (SDMA 28 + TSN Switch 195 rows authored by user); 21 dated `.bak-*` copies document each update.
- `~/test_plans/BB_AVV_NW.xlsx` (+.bak) — early networking AVV plan (Oct 27).
- `~/test_plans/RD_NW_SDK_AVV_Plan.xlsx` (+.bak) — RavenDrive networking SDK AVV plan.
- `~/BB_SDK_AVV/BB_SDK_AVV.xlsx` — 2026-11-24 copy; `~/claude_adarsh/tools/test_plans/BB_SDK_AVV.xlsx` — handover copy.
- `~/some_imp_files/psfp_test_case.md` — 55 PSFP test names + descriptions (sheet rows 134-188).
- `~/docs/SWITCH_AVV_COVERAGE_README.md`, `~/some_imp_files/tsn_switch_summary_draft.md` — feature-coverage drafts.

### Knowledge / design documents
- `~/Notes/{FDB.md, SDMA.md, FrameParser.md, FMR.md, RX_PORT_LAYER.md, TPU.md, L2 Switch Fundamentals.md, document2.md (VLAN), FrameFlow.html, To_do_things.txt}` — switch block docs (basis of Confluence pages).
- `~/Notes/Claude_ref_files/{codebase_map.yaml, docs_map.yaml, rtl_map.yaml}` — AI reference maps of repo/docs/RTL.
- `~/claude/{README.md, 01_rtl_releases.md, 02_phy_dp83865.md, 03_fpga_board_and_scripts.md, 04_codebase.md, 05_known_hw_issues.md, eth_100m_knowledge_base.md, 100m_test_matrix.md, fpga_run.md, zebu_avv_run.md}` — project knowledge base (mirrored in `~/claude_adarsh/knowledge_base/`).
- `~/some_imp_files/psfp_design.md` — PSFP/Qci design doc (registers, procedures).
- `~/some_imp_files/.psfp_chat_notes.md` — PSFP findings/Jira status digest (2026-12-23).
- `~/some_imp_files/statistics.md` — statistics counters doc (Confluence 3636266813 source).
- `~/some_imp_files/kt.md` — KT handover document.
- `~/some_imp_files/prestart_draft.md` — SRAM_1 pre-start assembly draft.
- `~/docs/{TSN_AVV_FEATURES.md, queue_drop_count_reasons.md, cmd.md, SDMA_RX_THROUGHPUT.md, Internship_Work_Summary.md, PPT_Outline.md, bb_ep1_design.html}`.
- `~/some_imp_files/{sdma_rx_throughput_sweep.md, latest_throughput.md, run1955_uart0.log, run2584_uart0.log}` — throughput results/logs.
- `~/claude_adarsh/zebu/{README.md, zebu_avv_run.md, zebu_basic_tests.md, zebu_confluence_draft.md, zebu_pr.md}` (originals in `~/some_imp_files/`) — ZeBu docs.
- `~/.claude/plans/shimmering-roaming-biscuit.md` — ZeBu campaign plan.
- `~/zebu_logs/2026-12-1{4,5,6}/{summary.md, STATUS.md, results.tsv, runs/, failed_logs/, passed_logs/}` — ZeBu campaign records.
- `~/claude_adarsh/README.md` — handover bundle index (memory, 90 transcripts, skills, KB, zebu, tools, templates).

### Confluence / Jira (ids)
- Confluence MSP space: 3515221421 L2 Switch Fundamentals; 3515221445 FDB; 3515646312 VLAN; 3523215739 SDMA; 3539173914 FMR; 3636266813 Statistics; 3571122483 AVV Findings (snapshots `~/claude_adarsh/knowledge_base/page_3571122483.txt` v4, `~/confluence-work/page_live*.xml` up to v7/11); 3542942574 Comcores Jira Responses; 3660121252 ZeBu/BB Networking bring up (snapshots `~/conf_tmp/v*.json/xml`, v5 2026-12-16); 3639215521 Networking test logs; 3678864469 AVV PC-side automation scripts.
- Comcores tickets (CS project): CS-3611, CS-3612, CS-3647, CS-3671, CS-3672, CS-3673, CS-3678, CS-3705, CS-3715; referenced CS-3590 (earlier). Filed 2026-12-22 (no CS ids recorded): CB BANK_SWITCH, flow-meter color/DEI, PCP2TC source PCP, fmi_drop. Internal: MCUSDK-464, MCUSDK-542.
- Drafts: `~/some_imp_files/jira.md` (internal task), `vlan_jira.md` (CS-3705 text), `jira_final_comment.md` (ZeBu email), `pr.md` (PR #66 text).

### Presentations / reports
- `~/presentations/final_presentation/Final_Presentation_GF_Template.pptx` — final company deck (23 Dec 2026), plus `make_gf_template.py`, `patch_*.py`, `template.pptx`, "- Copy" variant.
- `~/some_imp_files/final_intern_ppt.md` — final deck slide content.
- `~/Adarsh_Shared/Adarsh_SemWaiver/Adarsh_EndTerm_Presentation.pptx` — MNIT end-term deck (21 slides).
- `~/Adarsh_Shared/Adarsh_SemWaiver/Adarsh_EndTerm_Internship_Report.{docx,pdf}` — end-term report; builders `report_build/{build_report.py, docxlib.py, diagrams.py, figs.py}`, `deck_build/{build_deck.py, pptx_gen.py, t1_style.py}`; `Presentation_Outline.md`, `Report_Outline.md`; `Resources/` (mid-term report PDF, report format, guidelines, Sample.pptx).
- `~/presentations/temp/{Adarsh_Internship_Report.docx, clg_presentation.pptx, build_clg.py, build_report.py, pptx_gen.py, docx_gen.py, Adarsh_resume.pdf}` — mid-term report/deck and generators; resume.
- `~/Adarsh_Shared/GlobalFoundries_Documents/Monthly_Payslips/` — payslips Jun-Nov 2026 (personal, not read).
- Not internship (other people/projects): `~/Adarsh_Shared/Aditi_Training_Seminar/*`, `~/presentations/aditi_presentation/*`, RideFlow/GateKeeper/GreenPulse decks, `~/presentations/uber_system_design_clone/`.
