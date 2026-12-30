# 11 Code inventory: git branches, commits, PRs, test catalogue
scope: Everything Adarsh committed or left in the `~/work` repo (swp-sdk-ravendrive-nw) 2026-06-29..2026-12-30: branches and their merge state, commit groups, PRs, stashes, the full test-ID catalogue verified against `feat/avv_switch` HEAD `7275199e`, every renumbering map, key source files and helpers.
see_also: 00_INDEX.md, 03_ws_early_phy_register_tests.md, 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 10_deliverables_docs_presentations.md, 14_open_items_handover.md

## 1. Repo facts (verified 2026-12-30 with git)

- Repo `~/work` = `git@github.com:MIPS/swp-sdk-ravendrive-nw.git` (remote `origin`); second remote `comcores` = `MIPS/swp-comcores-rtos`; submodule `external/swp-sdk-ravendrive`. Integration branch is `dev` (`origin/dev` tip `92aacef7` 2026-12-17 "Merge pull request #64 from MIPS/feat/rsoc-tcm"); `origin/main` is stale (`131d1a52`, 2026-06-02).
- Current branch `feat/avv_switch`, HEAD `7275199e` (2026-12-30, "feat: Add test for PSFP functionality"), pushed: `origin/feat/avv_switch` == local (0 ahead / 0 behind). Working tree clean at session start. [c:7275199e]
- `feat/avv_switch` has 4 commits not in `origin/dev` (all after PR #66 merged 2026-12-15): `3ed2b407` (12-28), `70300058` (12-29), `aa1c589a` (12-29), `7275199e` (12-30). These need a new PR. [git rev-list origin/dev..feat/avv_switch]
- Author activity: 637 commits by Adarsh across all refs, 276 distinct subjects (duplicates from rebases/cherry-picks), date range 2026-06-29..2026-12-30. `tests/tests_avv`: 84 commits by Adarsh / 4 Ganesh / 2 sagrawal / 1 madhank (user-owned); `tests/tests_baremetal`: 114 by Adarsh (largest author). [static_sources §1.1]
- `tests/tests_avv` at HEAD: 12 C sources + 7 headers + `scripts/test_automation.py` (1405 lines) + `scripts/test_automation.sh` (76 lines); ~12,346 lines total. Line counts at HEAD: avv_fdb.c 1554, avv_statistics.c 1480, avv_vlan.c 1328, avv_trap.c 1065, avv_sdma_ingress.c 955, avv_psfp.c 907, avv_sdma_egress.c 762, avv_eth_common.c 636, avv_fmr.c 606, avv_learning.c 400, switch_benchmark.c 305, avv_automation.c 293, avv_main.c 87. [git show, 2026-12-30]
- Toolchain `~/tools/riscv-elf/v3.12/` (riscv32-mti-elf-gcc 15.2.0). Configure: `cmake --preset tests_avv -DTOOLCHAIN_DIR=$TOOLCHAIN_DIR -DCONFIG_PLATFORM=bumblebee`; always verify `CONFIG_PLATFORM` in CMakeCache (stale `ravendrive` cache gave silent boards, runs 1093-1105). [s:854803da] [m:check-cmake-platform-before-frq]
- Since `aa1c589a` (2026-12-29) the `tests_avv` preset builds 3 ELFs via `AVV_VARIANTS "all,0,0," "bench_sram,0,0,benchmark" "bench_tcm,1,1,benchmark"`: `tests_avv_all` (queues in SRAM, SRAM_0 uncached, full suite), `tests_avv_bench_sram` (benchmark only), `tests_avv_bench_tcm` (`AVV_SDMA_BUF_IN_TCM=1`, SRAM_0 cacheable, benchmark only); a `soc_cacheable` clone of soc.c is linked per variant. Old target `tests_avv` no longer exists. [c:aa1c589a] [s:5e6a71a7]
- Key config at HEAD: `CCO_CFG_SDMA_MGMT_INSTANCE_IDX 0` (CPU = SDMA 0 = switch port 4, since `969a3e9b`/`dfdbb4d8` 2026-12-04), `AVV_CPU_PORT_IDX = CCO_MGMT_CPU_PORT` (since `7804af84` 2026-12-09), `AVV_TEST_PORT_1 = 1U` (PC-facing ingress), `AVV_TEST_PORT_2 = 0U` (forwarding sink), `AVV_HW_SDMA_RX_Q_LEN = AVV_HW_SDMA_TX_Q_LEN = (1 << 14)` (16 KB; 8 KB equals the RTL drop threshold, see 08), `AVV_SDMA_BUF_IN_TCM` default 0; PHY driver flags Marvell 88E15XX / TI DP83867 / TI DP83865 / JLSemi JL2121 = `CCO_FABRIC_MODULE_DEFAULT`, Microchip LAN8742/LAN8830 = 0. [git show feat/avv_switch, 2026-12-30]

## 2. Branches

### 2.1 Open (user commits not in origin/dev), state 2026-12-30

| Branch | Unique commits (git cherry vs origin/dev) | Last commit | Purpose | State / action |
|---|---|---|---|---|
| `feat/avv_switch` (+origin) | 4 | `7275199e` 2026-12-30 | Main AVV branch; PR #66 merged 2026-12-15; post-merge: bench_002 TX fix, SDMA queues in TCM, 3 ELFs, PSFP SWITCH_AVV_138..151 | Pushed; needs new PR to dev [c:7275199e] |
| `feat/psfp-avv` | 3 (`3ed2b407`, `70300058`, `aa1c589a`) | `aa1c589a` 2026-12-29 | PSFP build branch; its content (plus PSFP sources) was committed on feat/avv_switch as `7275199e` | Redundant now; stash@{0} on it [s:ed329670] |
| `feat/diag-bringup-recv` (+origin) | 3 (`3ed2b407`, `70300058`, `95cda0df`) | `95cda0df` 2026-12-29 | `diag_test bringup` receive support per Jira MCUSDK-383 (`middleware/diag_test/bringup.c` +207/-17) | Pushed, no PR; usage-printer work in stash@{1} [s:5e6a71a7] |
| `test/zebu-avv-runs` (+origin) | 3 | `2a0cac1f` 2026-12-15 | ZeBu bring-up `16317905` "feat: ZeBu networking bring-up for AVV tests - ZeBu PHYs on MDIO bus 0 at 0..2 - FW DONE ends the ZeBu run"; `e2f772ec` "test: Run only the 10 ZeBu basic tests with 8 KB SDMA queues"; `2a0cac1f` revert of e2f772ec | Pushed 2026-12-16; PR text `~/some_imp_files/zebu_pr.md` (test/zebu-avv-runs -> dev), PR not created [s:b7143a78] [s:9d7f55db] |
| `feat/regression-testing-rsoc` (+origin), local `regression-testing-rsoc` | 2 | `b8a4bdde` 2026-11-17 | `978d75ba` new `tests/tests_avv/tests_avv-nw.test.yaml` (test `tests_avv_release_fpga`, ELF entry 0x10000000, uart0 9600 8N1) + UART 115200->9600 in existing yamls; `b8a4bdde` test timeout 1000 s | Pushed, never merged [s:621eb77e] |
| `test/reg-audit-723_0_005` | 5 | `b5e86ac5` 2026-10-28 | tests_baremetal register tests aligned to 723_0_005: table RAMs RW not WO | Local only, built, never board-run [m:reg-audit-723-branch] |
| `feat/avv_rgmii` | 27 | `d76d15a0` 2026-10-28 | RGMII/100M bring-up bisect: RGMII_AVV_000..008, `-DAVV_LINK_MBPS` / `-DAVV_IFACE_GMII`, GMII RX reset release, 874_3_007 port + 723_0_005 regmaps (co-authored by Claude Fable 5.1) | Local only, superseded [static_sources §1.3] |
| `feat/avv_statistics` | 2 | `236b30fa` 2026-10-20 "Initial Commit" | Early statistics attempt | Abandoned (statistics redone 12-02) |
| `fix/rom-exec-build-break-and-sram-bug` | 1 | `ee19d734` 2026-09-07 | Separate ROM/SRAM test coverage, avoid SRAM self-overwrite | Never merged |
| `temp/phy-test-cases` | 2 | `e462e433` 2026-07-20 | Temp commit: phy_dp83865 group built for SRAM, untested | Abandoned |
| `0-a` | 6 | `a1ec89a8` 2026-11-03 | SDMA_AVV_997 deterministic + trap 998/999 (`c11e3b29`) | Superseded (content in dev) |
| `feat/zebu-networking-bringup-backup` | 7 | `35a3a06a` 2026-12-15 | Backup of ZeBu branch; also has `2bf58a15` "fix: Drop hardcoded bumblebee clock macros so Zebu uses CONFIG_SOC_CLK_HZ" | Backup; kt.md names a live `feat/zebu-networking-bringup` that no longer exists locally (rewritten; remote equivalent is test/zebu-avv-runs) [s:87ea9e92] [s:9d7f55db] |
| `feat/avv_switch_backup` | 4 | `93977caf` 2026-12-14 | Pre-rebase backup (rebase onto dev 2026-12-15) | Backup [s:5141513f] |

### 2.2 Merged or superseded user branches

| Branch | Merged via | Content |
|---|---|---|
| `feature/tests-comcores-port` | PR #10, 2026-07-30 | PHY tests (autoneg, reset, probe, link-down, status), u64 mul/div test, Unity 64-bit |
| `fix/copilot-pr-review` | PR #17, 2026-07-30 | Copilot review fixes |
| `fix/build-breakage` | PR #19, 2026-07-30 | `f0b3cc51` remove invalid cco_free() check, add unity_fixture.h |
| `test/u64-mul-div` | PR #21, 2026-08-03 | `bee0db21` hex printing |
| `test/sram-execution-and-linker-validation` | PR #18, 2026-09-01 | ROM/SRAM ELF split, 1 MB SRAM R/W test, helloworld from SRAM |
| `feature/test-Eth-SS` (aka `feature/lookback-tests`) | PR #23, 2026-09-08 (merged by amalviya-mips) | Register R/W/WO/strobe tests for every switch submodule + SDMA (61 commits) |
| `test/mram-execution-linker` | PR #27, 2026-09-08 | MRAM linker script, helloworld_mram, MRAM 8->4 MB fix |
| `feature/phy-test-cases` | PR #26, 2026-09-09 | 2-PHY autoneg, loopback autoneg, custom speed no-autoneg, manual tests |
| `fix/switch_reg_rw` | PR #31, 2026-09-16 | MAC FIFO clear per lane, MAC_CONF_0 base fix |
| `fix/fpga-2eth-bringup` | via PR #49 (`c8736c95`) 2026-11-11 | Limit PHY/MDIO to 2 PHYs wired on FPGA |
| `fix_test_baremetal/integrate-rel-874_3_007` | PR #52, 2026-10-27 | `423a9295` register expected values for 874_3_007 |
| `feat/eth_bringup` | PR #50, 2026-11-03 | `8fee56f6` bring-up commands (PHY TX engine, link check + raw SDMA packet) |
| `feat/avv_sdma` | PR #51, 2026-11-05 | SDMA AVV suite + initial FDB/learning/trap/VLAN + automation (38/40 commits by Adarsh) |
| `fix/comcores-regmap-update` | dev (`03a34b85`) | Check RX MAC FIFO_CLEAR_DONE only on ports with a PHY |
| `feat-avv/integrate-rel-874_0_007`, `feat-avv/rsoc`, `avv_switch`, `feat/avv_switch_zebu`, `test/integrate-rel-874_3_007`, `feat/rsoc_10MHz_port` | content reached dev via PR #51 / #66 | 874_0_007 driver + 723_0_005 regmap port, Bumblebee port, dual port, soc API rename (`9315621e`), 8->10 MHz (`caa8a436`) |
| `feat/avv_switch` (first half) | PR #66, 2026-12-15 (76/77 commits by Adarsh) | Switch AVV groups fdb/learning/trap/vlan/fmr/statistics/benchmark, SDMA 021-026, 10 MHz, SRAM link |
| `backup/pre-split`, `backup/pre-reword`, `backup/pre-reword2` | n/a | History-rewrite backups 2026-11-18/19 (pre-split holds `9623b97f` "temp commit") [s:42991a6a] |

### 2.3 Stashes (2026-12-30)

| Stash | Base | Content | Note |
|---|---|---|---|
| `stash@{0}` | feat/psfp-avv @ `aa1c589a` | PSFP build plumbing: avv_psfp.c in AVV_SRCS, RUN_TEST_GROUP(psfp), os_bf_shf, cco874 CMake (qci.c, fmdb.c, cco_clock.c), PSFP PC handlers | Already in `7275199e`; does NOT contain the MRAM `__nvm_origin` fix |
| `stash@{1}` | feat/diag-bringup-recv | "WIP diag-bringup-recv before switching to feat/avv_switch for benchmark run": `diag_print_cmd_usage()` usage printer, trimmed `bringup.h` arg text, `diag.c` error text | Never committed [s:5e6a71a7] |
| `stash@{2}` | feat/avv_switch | "unsaved changes of psfp" (PSFP PC handlers restored from here on 2026-12-30) | [s:ed329670] |

## 3. Pull requests

- User PRs merged into dev (merge commit / date / merged by): #10 `c4948c4a` 2026-07-30; #17 `53e95938` 2026-07-30; #19 `51ec9475` 2026-07-30; #21 `24eb88a9` 2026-08-03; #18 `e59e12a2` 2026-09-01; #23 `b1d8c9c5` 2026-09-08 (amalviya-mips); #27 `3544b12f` 2026-09-08; #26 `ef1cd725` 2026-09-09; #31 `b6242a71` 2026-09-16; #52 2026-10-27; #50 `f4001f5e` 2026-11-03; #51 `a44ca43e` 2026-11-05; #66 `cc6b9857` 2026-12-15. All except #23 merged by Swapnil Agrawal (MIPS). PRs #28, #29, #49 contain some user commits via shared history. [git log origin/dev --merges]
- dev landing 2026-11-30: 52 single-parent commits rebase-merged by Swapnil Agrawal (874_3_007 integration, soc init/logging, IRQ sweep tests, two of Adarsh's fixes `03a34b85`, `423a9295`). [s:2c0792e6]
- PR #66 text `~/some_imp_files/pr.md` (repo template `.github/pull_request_template.md`: Summary, Jira Work Item MCUSDK-xxx, Changes, Testing, Impact/Risk, Checklist; ASD-STE100 style): groups fdb 25, learning 5, trap 20, vlan 29, fmr 13, statistics 27, benchmark 2; SDMA 021-026; Bumblebee clock 8->10 MHz; tests_avv linked to SRAM (SRAM_0 uncached); cco874 trap/hash/stats/counter sources added; CCO_CFG_SDMA_MGMT_INSTANCE_IDX 0->1 (later reverted to 0); tested on RSoC `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx` (Bumblebee v0.75.7.0), TSN `1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005`, 2 Ethernet ports 100 Mb/s FD. [s:597de286]
- PR #66 review fixes (2026-12-09..14): `b1dfc288`/`26c8b6d8` restore default PHY driver flags + drop 3x duplicate DP83865 entries in `phy_driver_table[]`; `2bf58a15` drop hardcoded bumblebee clock macros (ZeBu); `7804af84` derive CPU port from CCO_CFG_SDMA_MGMT_INSTANCE_IDX; `f49e737e`/`d62ac547` count ETH_SS init failure as test failure (`Unity.TestFailures++` because Unity built with UNITY_EXCLUDE_SETJMP_H); `e3b8651c`/`af1c6fb7` benchmark timing cleanup; `8b6cbd60`/`93977caf` TEST_LOG_* and %u everywhere; `03ddabd4` group TI PHY drivers to avoid reorder diff. [s:95dc7d36] [s:8c0da149] [s:5141513f]
- PR descriptions written earlier: PR for a one-commit branch (09-11, a68c6b26) [hist:2026-09-11]; feature/test-eth-ss README (08-04) [hist:2026-08-04]; 2-PHY adaptation PR (09-28) [hist:2026-09-28]; diag bringup PR (10-03..05) [hist:2026-10-05]; SDMA AVV suite PR (10-27, noted SDMA_AVV_016 disabled_queue failing) [hist:2026-10-27].

## 4. Commit groups (author dates; first hash shown is the dev-reachable copy where one exists)

| Period | Group | Key commits |
|---|---|---|
| 06-29..08-04 | Unity / test-framework fixes, misc unit tests | `267b2dc7`, `4d61a1d5` void prototypes; `afa3e9cd`/`d906b859` cco_data init; `963890ac` test_os_mul_u64_u64_div_u64 -> test_misc.c; `4ae66a66` Unity 64-bit; `bee0db21` hex prints |
| 07-02..09-09 | PHY DP83865 tests | `6dfb71d3` autoneg; `8daaee71` probe; `ea97836c` reset; `759ba4e5` link-down; `dad8daa6` status/config; `4b8ad313` register read/write-readback + SET_TEST_ERR_ON_FAILURE(); `0eb46aed` 2-PHY autoneg (08-24); `8828790b` loopback autoneg (08-25); `290037cb` custom speed autoneg off (09-08); `e658cc32` manual tests file; `4ed8c697` 1000 Mbps in custom speed; `c8736c95` limit to 2 PHYs (09-28) |
| 07-25..09-07 | Memory / execution region | `96d1dc7b` helloworld from SRAM; `b0fb685b` 1 MB SRAM R/W; `db105ec9` separate ROM and SRAM ELFs; `9cf466df` MRAM linker; `2b73e403` helloworld_mram; `67f1e02b` MRAM 8->4 MB; `ee19d734` (open) |
| 07-25..09-16 | Register R/W suites (PR #23) | SDMA RO/WO/RW `1b30cf0b`, `1f966dfd`, `6c86e18f`, `affcf88f`; switch core `50ac7232`; frame parser `8e24f0f2`; lookup engine `3df01123`; strobe macros `7a4fb677`, `53cfdb07`; TPU_FC filter stats / stream instance `b23ca70c`, `11ec3bb3`; congestion `06a258b9`; frame classification `a22d7094`; policing core `744cd38b`; gate processing `2818115c`; egress/queue/ingress stats `f31ec3d1`, `1819b55c`, `de05779b`; tx_ports_layer `d84f177e`; FMR `1a37e8a5`; REU `4ed9a4e3`; FBS `3b4ea00d`; RX port layer `a8c8f728`; TSS `fe85a768`; TOD `a1d7b8e1`; TAS/CBS/ETS `99f55b27`, `9d423037`, `eaf15743`; MDIO+GBL `1bcadd4b`; "correct register access test based on driver implementation" series (08-12); uncomment working regs (08-20); `ff3d0b74` LE_CB_EXECUTE_STROBE = Execute bit; `9cbc4c09` TEST_RW_REG_NO_RESTORE; `2f58b855`/`cddba26b` MAC FIFO clear per lane; `423a9295` 874_3_007 values (10-26) |
| 10-03, 12-29 | Bring-up diag commands | `8fee56f6` PHY TX engine + link check + raw SDMA packet; `95cda0df` recv support |
| 10-08..11-25 | SDMA AVV | `ba29454a` AVV init; `e6b22240` osa_baremetal flush/invalidate; `9b0c67e6` sdma_egress_frame_tx; `f84d3e59` SDMA-only loopback (renamed sdma_self_port_loopback `0b051f93`); `76de4dba` egress disabled queue; `c7fc3f85` size (64/1522) + wraparound, `sdma_send_and_wait_for_completion()`, EtherType 0x88B5; `a344af37` cpu_port_misconfiguration_drop; `55afceab` halt recovery; `099ab57f` UART ctrl stubs (removed `32fd51ba`); `9117b8e1` ingress interrupt/wraparound/size/exhaustion/recovery; `fc5c3795` ingress rework + identity PCP->TC; `aeaf33dc` shared `avv_sdma_recv_frame()` (SW_READ_PTR = end of frame); `6cbdca1e` TEST_ABORT after TEST_FAIL, CPU port default PCP 0xE; `57e5320a` all TCs; `086476f5` periodic SW_READ_PTR update; `05242d0e` predict HW_WRITE_PTR; `5d1fdd92` SDMA automation scripts + PHY driver fixes; `9fc3a95d` rename avv_tests -> tests_avv (10-19); `4576079d` SDMA_AVV_022 cpu_port_unmarked_fdb_forwarding + VID 0->1; `cdf88a97` long_duration_rx; `b2f0a1eb`/`41a87c8c`/`c11e3b29` 997 reproducers; `85ab2a75` re-enable SWITCH_AVV_005 and SDMA_AVV_009 (fixed on 723_0_005); `001693ee` dual port + halt drain before reset (Comcores procedure); `da6ebc9e` comment out disabled_queue + both 997; `b53a2492` SDMA_AVV_011 interrupt (11-24); `23bb3a1a` SDMA_AVV_024..026; `a1bcbf8b` comment out flaky 026; `dfdbb4d8` SDMA instance 1->0 (12-04; earlier `d4058ec2` ran on instance 1, 11-18) |
| 10-18..11-19 | FDB / learning / hash / forwarding / aging | FDB bank A/B/CAM, capacity, remove (10-18/19); `132ebe79` helpers avv_fdb_select_bank / avv_fdb_flush / avv_fdb_rx_frames / avv_fdb_rx_dropped; `0fd40b7e` exact_match_same_hash; learning `bc8d905e`, `ebb9bd13`, `6114641f`, `6d3caa71` (10-20); `0b95c7ab` mac_move (11-18), `75598c5b` multi-move, `903a16f1` drain port B; hash `82ca5117`; forwarding `fb7db0f6`; aging/bank `efefcf12`; `c7302e8c` drop redundant 32-bit mask; `688cd33e` SWITCH_AVV_996; `4dae9517` inbound capture filter |
| 10-22..11-23 | Trap | `2e391b3b` trap group; `98fdd148` custom rule API; `de64aba7` AVV_TEST_PORT_1/_2; `a7f29814` untagged/AFT 032-035; `9253b17c` multiple_rule_match; `fbff9b6e` expected-frame context callback; `9192cb9b` renumber to 069-086; `b404ab97` 086 updated to 723_0_006 documented priority; `66e40e5d` re-enable ethertype tests; `2a6dd20d` both LLC slots in 071 |
| 10-25..11-18 | VLAN | `15aba88b` vlan group 037-049, 055-063 + 4th request field vid; `6d38daf2` renumber + flood/FID 051-055, 065-066 |
| 11-18..12-04 | FMR | `4d7e022c` 093/094 + fmr_ctf_forwarding_all_tcs; `7cec1cf3` mirroring 098-102; `e7aba11c` CTF 10000 frames/TC; `55d7de3b` 096, 098-101, 995 |
| 12-02..12-03 | Statistics | `f7ad91c8` ingress/egress/queue counters; `c11b747f`/`0d253271` remove 110/125, renumber, fix 121/123; `821d1eb2` use cco_stats_clear_port_stats |
| 11-23..12-14 | Test-plan alignment / style | `35758bb3`/`53654c11` renumber to sheet (11-23); `ecbaca12`/`b84e81c6` renumber (12-04); `f4c06fc5`/`659bb5da` TEST_PRINTF -> TEST_LOG_ERROR/INFO/DEBUG; `8b6cbd60`/`93977caf` %u; `11c766b3`/`bd63e755` split nested statements, one-line comments; `e710ee30` macros |
| 10-19..11-02 | PC automation | `5d1fdd92` scripts; `205f4087` btc804 Py3.6 copy; `8d016470` protocol update; `0121f106` unify per-host scripts |
| 11-02..12-15 | Platform ports / RTL drops | `8f88013d` 874_0_007 + 723_0_005 regmap; `d47834d7` Bumblebee port (bb_soc bring-up, RGMII 100M, 512K uncached SRAM, 9600 UART1); `9315621e` bb_soc -> soc API; `caa8a436` 8->10 MHz; `ffc304f9`/`88d818cb` PHY resolved speed to GBL/FMR, CPU FMR speed 1G; `bff758ba`/`aa53c650` restore changes lost in rebase; `26c8b6d8`, `03ddabd4` PHY table cleanup; `13416695`/`635aeec8` benchmark on PSoC and RSoC |
| 11-24..12-29 | Benchmarks | `5fb2e54f`/`dfc17385` baremetal RX throughput (temp); `e3b8651c` TIME_* timing, tshark 1 s into stream; `3ed2b407` bench_002 via NIC result handshake + FCS; `70300058` queues in TCM; `aa1c589a` 3 ELFs |
| 12-15 | ZeBu | `16317905`, `e2f772ec`/`2a0cac1f`, `2bf58a15` |
| 12-30 | PSFP | `7275199e` SWITCH_AVV_138..151 + os_bf_shf + cco874 CMake (qci.c, fmdb.c, cco_clock.c) |

- History rewrites: 2026-11-18 the squashed `9623b97f` "temp commit" (parent `ffd57320` "feat: Enable dual port operation") was split into 13 one-line commits with a custom hunk tool `/tmp/split/tool.py`; final tree byte-identical to backup; 2026-11-19 bodies reworded with test-name lists (backups backup/pre-reword, backup/pre-reword2). User rule: one-line messages, no Co-Authored-By (commits presented to mentor as own). [s:42991a6a]
- Rebases onto dev: 2026-12-02 (conflicts in 12 middleware files at merge `653fb68e`, resolved `--ours`; resurrected bb_soc files fixed by `aa53c650`) [s:2c0792e6]; 2026-12-15 (66 linear commits vs 23 new dev commits incl. `f138293d` PR #67; 8->10 MHz reapplied in 9 files; verified with `git merge-tree`) [s:5141513f]; merges of dev `c6c8dae2`, `ed58082c` 2026-12-03 (dev ZeBu clock changes reintroduced 8 MHz; fixed by re-merge) [s:597de286].

## 5. Test catalogue (verified against code)

### 5.1 Method and totals
- Source: `git grep -n "^TEST(" feat/avv_switch -- tests/tests_avv/src` at `7275199e` (2026-12-30). 162 `TEST()` blocks: avv_fdb.c 25, avv_learning.c 5, avv_trap.c 20, avv_vlan.c 29, avv_fmr.c 14, avv_statistics.c 28, avv_psfp.c 14, avv_sdma_egress.c 11, avv_sdma_ingress.c 14, switch_benchmark.c 2.
- 161 compile (SWITCH_AVV_115 variant 2 under `#if 0`, avv_statistics.c:500). 4 runner lines commented: `SDMA_AVV_026` (avv_sdma_egress.c:759), `SDMA_AVV_017` (avv_sdma_ingress.c:947), both `SDMA_AVV_997` (952/953). 157 run, matching FRQ run 2659. Groups in `avv_main.c` order: sdma_egress, sdma_ingress, fdb, learning, trap, vlan, fmr, statistics, psfp, benchmark.
- Last full FPGA result: FRQ run 2659 on mipsbtc805 (R-SoC, bitfile `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx`, 723_0_005 RTL, SDMA instance 0), 2026-12-30: `157 Tests 17 Failures 0 Ignored`; all 14 PSFP pass; exactly as predicted from column D. [run:btc805/2659] [s:5ac967d6]
- "Added" = first commit where the test name (without ID) appears in tests_avv, from `git log -S` on feat/avv_switch; several show rebased commit `55fd6690` (author date 2026-10-26, "Modify ingress protocol"); the original commit dates from the dev history are given in brackets where known.
- Columns: Sheet = ID in `~/test_plans/BB_SDK_AVV.xlsx` when different from code; D = R-SoC FPGA result column, E = ZeBu result column (workbook state 2026-12-28; column D not yet updated from run 2659); 2659 = last FPGA run result.

### 5.2 SDMA (avv_sdma_egress.c group sdma_egress; avv_sdma_ingress.c group sdma_ingress)

| Code ID | Name | File | Added | D / E | 2659 | Notes |
|---|---|---|---|---|---|---|
| SDMA_AVV_000..003 | sdma_reg_reset_default_values / sdma_reg_read_write_access / sdma_reg_strobe_bit_self_clear / sdma_reg_reserved_field_handling | (none in tests_avv) | 07-25 (tests_baremetal test_sdma.c) | Pass / Pass | n/a | Sheet rows covered by baremetal `test_sdma_reg_readonly/_writeonly/_readwrite`; no AVV TEST() [s:242d1ae1] |
| SDMA_AVV_004 | sdma_egress_frame_tx | egress | 10-08 `9b0c67e6` | Pass / Pass | Pass | ZeBu basic 10 |
| SDMA_AVV_005 | sdma_egress_frame_size_variation | egress | 10-10 `c7fc3f85` | Pass / Pass | Pass | 64 and 1522 B |
| SDMA_AVV_006 | sdma_egress_queue_wraparound | egress | 10-10 `c7fc3f85` | Pass / Pass | Pass | 6 x 1.5 KB in 8 KB queue originally |
| SDMA_AVV_007 | sdma_egress_disabled_queue | egress | 10-10 `76de4dba` | Pass / Pass | Pass | |
| SDMA_AVV_008 | sdma_halt_q_egress_fault | egress | 10-12 `55afceab` | Pass / Pass | Pass | frame_len_1 != frame_len_2 triggers HALT_Q_EGRESS |
| SDMA_AVV_009 | sdma_halt_q_egress_fault_recovery | egress | 10-12..13 | Pass / Pass | Pass | Re-enabled 11-02 `85ab2a75`; Comcores drain-before-reset procedure `001693ee` |
| SDMA_AVV_010 | sdma_ingress_polling | ingress | 11-24 `b53a2492` (sheet row inserted 12-04) | Pass / Pass | Pass | |
| SDMA_AVV_011 | sdma_ingress_interrupt_generation | ingress | 10-14 (rewritten 11-24 `b53a2492`) | Pass / Pass | Pass | Needs APLIC EDGE_RISING; links RavenDrive::platform_irq [m:sdma-ingress-irq-is-pulse] |
| SDMA_AVV_012 | sdma_ingress_frame_rx | ingress | 10-14 | Pass / Pass | Pass | ZeBu basic 10 |
| SDMA_AVV_013 | sdma_ingress_queue_exhaustion | ingress | 10-14 | Pass / Pass | Pass | 8 KB drop threshold |
| SDMA_AVV_014 | sdma_ingress_queue_recovery | ingress | 10-14 `9117b8e1` | Pass / Pass | Pass | P-SoC column Fail |
| SDMA_AVV_015 | sdma_ingress_frame_size_variation | ingress | 10-14 | Pass / Pass | Pass | |
| SDMA_AVV_016 | sdma_ingress_queue_wraparound | ingress | 10-14 | Pass / Pass | Pass | |
| SDMA_AVV_017 | sdma_ingress_disabled_queue | ingress | 10-14 `9117b8e1` | Fail / Not Run | not run (commented) | Resets ingress -> later corruption; parked [c:da6ebc9e] |
| SDMA_AVV_018 | sdma_ingress_correct_descriptor | ingress | 10-14 | Pass / Pass | Pass | ZeBu basic 10 |
| SDMA_AVV_019 | sdma_self_port_loopback | egress | 10-09 `f84d3e59` (renamed 10-13) | Pass / Pass | Pass | |
| SDMA_AVV_020 | sdma_cpu_port_misconfiguration_drop | egress | 10-12 `a344af37` | Pass / Pass | Pass | |
| SDMA_AVV_021 | sdma_long_duration_tx | egress | 10-16 | Pass / Not Run | Pass | AVV_SDMA_LONG_DURATION_FRAME_COUNT 200 |
| SDMA_AVV_022 | sdma_long_duration_rx | ingress | 10-16 / 10-27 `cdf88a97` | Pass / Not Run | Pass | |
| SDMA_AVV_023 | sdma_cpu_port_unmarked_fdb_forwarding | egress | 10-23 `4576079d` | Pass / Pass | Pass | Compared with senior's DV test SDMA0->SDMA1 |
| SDMA_AVV_024 | sdma_long_duration_tx_rx | ingress | 11-25 `23bb3a1a` | Pass / Not Run | Pass | 15 frames per TC per port |
| SDMA_AVV_025 | sdma_all_ports_simultaneous_rx | ingress | 11-25 `23bb3a1a` | Pass / Not Run | Pass | PC 16 threads (NIC x TC) |
| SDMA_AVV_026 | sdma_all_ports_simultaneous_tx | egress | 11-25 `23bb3a1a` | Not Run / Not Run (sheet name `sdma_all_ports_basic_tx_rx`) | not run (commented `ec732ec4`) | Second-queue egress halt / partial frames, open (08) |
| SDMA_AVV_027 | sdma_bidirectional_loopback | (not coded) | n/a | Not Run / Not Run | n/a | Sheet-only |
| SDMA_AVV_997 | sdma_ingress_queue_reset_frame_corruption | ingress | 11-02 `b2f0a1eb` | (no row) | not run (commented) | 32 reset rounds; CS-3647 reproducer; fixed in 723_0_006 so assertion must be inverted there |
| SDMA_AVV_997 | sdma_ingress_queue_reset_frame_corruption_eg_2 | ingress | 11-18 `41a87c8c` | (no row) | not run (commented) | Deterministic: bitfile reload, 60 x 120 B, reset, 1 x 1518 B; never validated on board [s:854803da] |

### 5.3 FDB / hash / forwarding / aging (avv_fdb.c, group fdb)

| Code ID | Name | Added | D / E | 2659 | Notes |
|---|---|---|---|---|---|
| SWITCH_AVV_004 | switch_fdb_insert_table_bank_a | 10-18 | Pass / Pass | Pass | ZeBu basic 10 |
| SWITCH_AVV_005 | switch_fdb_insert_table_bank_b | 10-18 | Pass / Pass | Pass | Failed on 722 (BANK_B lookup bug), fixed on 723_0_005; P-SoC Fail |
| SWITCH_AVV_006 | switch_fdb_insert_cam | 10-18 | Pass / Pass | Pass | |
| SWITCH_AVV_007 | switch_fdb_capacity_limit | 10-18 | Pass / Not Run | Pass | 516 = 2 x 256 + 4; ZeBu Fail 339/512 (burst) left as Fail [s:404818df] |
| SWITCH_AVV_008 | switch_fdb_entry_remove_table | 10-18 | Pass / Pass | Pass | |
| SWITCH_AVV_009 | switch_fdb_entry_remove_cam | 10-18 | Pass / Pass | Pass | |
| SWITCH_AVV_010 | switch_fdb_cam_persist_bank_switch | 10-19 | Pass / Pass | Pass | |
| SWITCH_AVV_011 | switch_fdb_cam_survives_flush | 10-19 | Pass / Pass | Pass | FLUSH never clears CAM |
| SWITCH_AVV_012 | switch_fdb_exact_match_same_hash | 10-20 `0fd40b7e` | Pass / Pass | Pass | |
| SWITCH_AVV_018 | switch_hash_generation | 11-18 `82ca5117` | Pass / Pass | Pass | rj65/rj66 + htype salt |
| SWITCH_AVV_019 | switch_hash_configuration_mismatch | 11-18 | Pass / Pass | Pass | |
| SWITCH_AVV_020 | switch_hash_simple_ignores_vid2fid | 11-18 | Pass / Pass | Pass | |
| SWITCH_AVV_021 | switch_unicast_known_forwarding | 11-18 `fb7db0f6` | Pass / Pass | Pass | ZeBu basic 10 |
| SWITCH_AVV_022 | switch_unicast_unknown_flood_port_mask | 11-18 | Pass / Pass | Pass | ZeBu basic 10 |
| SWITCH_AVV_023 | switch_unicast_unknown_flood_disabled_drop | 11-18 | Pass / Pass | Pass | |
| SWITCH_AVV_024 | switch_multicast_known_forwarding | 11-18 | Pass / Pass | Pass | |
| SWITCH_AVV_025 | switch_multicast_unknown_flood_port_mask | 11-18 | Pass / Pass | Pass | Port 3 (CAN gateway) excluded from flood |
| SWITCH_AVV_026 | switch_broadcast_flood_port_mask | 11-18 | Pass / Pass | Pass | ZeBu basic 10 |
| SWITCH_AVV_027 | switch_broadcast_cpu_override | 11-18 | Fail / Fail | Fail | Asserts spec; RTL sends to P_N_PORTS-1 (port 5) only; CS-3671, fix 723_0_007 |
| SWITCH_AVV_028 | switch_multicast_cpu_override | 11-18 | Fail / Fail | Fail | Same as 027 |
| SWITCH_AVV_029 | switch_multicast_unknown_flood_disabled_independent | 11-18 | Pass / Pass | Pass | |
| SWITCH_AVV_030 | switch_aging_seen_bit_update | 11-18 `efefcf12` | Pass / Not Run | Pass | ZeBu Fail (burst 339/512) |
| SWITCH_AVV_031 | switch_aging_dual_bank_operation | 11-18 | Pass / Not Run | Pass | ZeBu Fail 219/256 |
| SWITCH_AVV_032 | switch_bank_switch_operation | 11-18 | Pass / Not Run | Pass | |
| SWITCH_AVV_996 | switch_gateway_multicast_echo | 11-18 `688cd33e` | (no row) | Pass | Reproducer asserting the echo (green while bug exists); CS-3678 "SW configuration" |

### 5.4 Learning (avv_learning.c, group learning)

| Code ID | Name | Added | D / E | 2659 | Notes |
|---|---|---|---|---|---|
| SWITCH_AVV_013 | switch_learning_fifo_new_source_mac | 10-20 `bc8d905e` | Pass / Pass | Pass | ZeBu basic 10 |
| SWITCH_AVV_014 | switch_learning_fifo_field_extraction | 10-20 `ebb9bd13` | Pass / Pass | Pass | |
| SWITCH_AVV_015 | switch_learning_fifo_full | 10-20 `6114641f` | Pass / Pass | Pass | 16 entries |
| SWITCH_AVV_016 | switch_learning_mac_move_update | 11-18 `0b95c7ab` (multi-move `75598c5b`, drain fix `903a16f1` 11-19) | Pass / Pass | Pass | First design via CPU port invalid (no learning from CPU ports) |
| SWITCH_AVV_017 | switch_learning_duplicate_source_mac | 10-20 `6d3caa71` | Pass / Pass | Pass | |

### 5.5 Trap (avv_trap.c, group trap)

| Code ID | Name | Added | D / E | 2659 | Notes |
|---|---|---|---|---|---|
| SWITCH_AVV_062 | switch_trap_ethertype_rule_capacity | 10-22 `2e391b3b` | Fail / Fail | Fail | Ethertype trap on tagged frame also forwarded to FDB port; CS-3612, fix 723_0_006 |
| SWITCH_AVV_063 | switch_trap_mac_rule_capacity | 10-22 | Pass / Pass | Pass | |
| SWITCH_AVV_064 | switch_trap_llc_rule_capacity | 10-22 (both slots since `2a6dd20d` 11-23) | Fail / Fail | Fail | TRAP_LLC_2 dead in RTL; CS-3611, fix 723_0_006 |
| SWITCH_AVV_065 | switch_trap_vlan_rule_capacity | 10-22 | Pass / Pass | Pass | One VLAN trap per port (RAM indexed by channel) |
| SWITCH_AVV_066 | switch_trap_ethertype_miss_forwarding | 10-22 | Fail / Fail | Fail | Same family as 062 |
| SWITCH_AVV_067 | switch_trap_mac_miss_forwarding | 10-22 | Pass / Pass | Pass | |
| SWITCH_AVV_068 | switch_trap_llc_miss_forwarding | 10-22 | Pass / Pass | Pass | |
| SWITCH_AVV_069 | switch_trap_vlan_miss_forwarding | 10-22 | Pass / Pass | Pass | |
| SWITCH_AVV_070 | switch_trap_all_per_port | 10-22 | Pass / Pass | Pass | TRAP_ALL dst is port index |
| SWITCH_AVV_071 | switch_trap_ethertype_rule_remove | 10-22 | Fail / Fail | Fail | Same family as 062 |
| SWITCH_AVV_072 | switch_trap_mac_rule_remove | 10-22 | Pass / Pass | Pass | |
| SWITCH_AVV_073 | switch_trap_llc_rule_remove | 10-22 | Pass / Pass | Pass | |
| SWITCH_AVV_074 | switch_trap_vlan_rule_remove | 10-22 | Pass / Pass | Pass | |
| SWITCH_AVV_075 | switch_trap_untagged_aft_untagged_only | 10-24 `a7f29814` | Pass / Pass | Pass | |
| SWITCH_AVV_076 | switch_trap_untagged_aft_admit_all | 10-24 | Pass / Pass | Pass | |
| SWITCH_AVV_077 | switch_trap_untagged_vlan_disabled_aft_untagged_only | 10-24 | Pass / Pass | Pass | |
| SWITCH_AVV_078 | switch_trap_untagged_vlan_disabled_aft_admit_all | 10-24 | Pass / Pass | Pass | |
| SWITCH_AVV_079 | switch_trap_multiple_rule_match | 10-24 `9253b17c` (priority updated `b404ab97` 11-19) | Fail / Fail | Fail | Code order CPU > TRAP_ALL > MAC > VLAN > EtherType > LLC (723_0_006 doc); sheet column J says MAC > EtherType > VLAN |
| SWITCH_AVV_080 | switch_trap_llc_tagged | 11-03 `c11e3b29` (was 999; expects trap since 12-04) | Fail / Not Run | Fail | Tagged LLC not trapped; CS-3673, fix 723_0_006; ZeBu Fail |
| SWITCH_AVV_998 | switch_trap_ethertype_vlan_priority_bug | 11-03 `c11e3b29` | (no row) | Pass | Reproducer asserting VLAN-beats-Ethertype; encodes old documented order; doc fix in 723_0_006 |

### 5.6 VLAN (avv_vlan.c, group vlan); all added 10-25 `15aba88b` unless stated

| Code ID | Name | D / E | 2659 | Notes |
|---|---|---|---|---|
| SWITCH_AVV_033 | switch_vlan_accept_tagged_tagged_only | Pass / Pass | Pass | |
| SWITCH_AVV_034 | switch_vlan_drop_untagged_tagged_only | Pass / Pass | Pass | |
| SWITCH_AVV_035 | switch_vlan_drop_tagged_untagged_only | Pass / Pass | Pass | |
| SWITCH_AVV_036 | switch_vlan_accept_untagged_untagged_only | Pass / Pass | Pass | |
| SWITCH_AVV_037 | switch_vlan_accept_tagged_admit_all | Pass / Pass | Pass | |
| SWITCH_AVV_038 | switch_vlan_accept_untagged_admit_all | Pass / Pass | Pass | |
| SWITCH_AVV_039 | switch_vlan_tagged_unaffected_by_vlan_processing | Pass / Pass | Pass | |
| SWITCH_AVV_040 | switch_vlan_untagged_assigned_port_defaults | Pass / Pass | Pass | PVID 200, PCP 1, DEI 1 |
| SWITCH_AVV_041 | switch_vlan_priority_tagged_accept_afts | Pass / Pass | Pass | Same VID 0 assumption as 042 |
| SWITCH_AVV_042 | switch_vlan_priority_tagged_unaffected_by_vlan_processing | Pass / Pass | Pass | Asserts VID 0 kept (005 behaviour); per 802.1Q and CS-3705 (fixed 723_0_007) must expect PVID |
| SWITCH_AVV_043 | switch_vlan_add_entry | Pass / Pass | Pass | VID 10 |
| SWITCH_AVV_044 | switch_vlan_remove_entry | Pass / Pass | Pass | |
| SWITCH_AVV_045 | switch_vlan_flush_table | Pass / Not Run | Pass | 4095 VIDs, VID 0 skipped; ZeBu Fail 1389/4095 |
| SWITCH_AVV_046 | switch_broadcast_flood (11-18 `fb7db0f6`) | Pass / Pass | Pass | VLAN-scoped flood |
| SWITCH_AVV_047 | switch_unknown_ucast_flood (11-18 `6d38daf2`) | Pass / Pass | Pass | |
| SWITCH_AVV_048 | switch_unknown_mcast_flood (11-18) | Pass / Pass | Pass | |
| SWITCH_AVV_049 | switch_fdb_hit_valid_fid (11-18) | Pass / Pass | Pass | VID 10 -> FID 5 |
| SWITCH_AVV_050 | switch_fdb_miss_invalid_fid (11-18) | Pass / Pass | Pass | |
| SWITCH_AVV_051 | switch_vlan_egress_tagged_keeps_tag | Pass / Pass | Pass | |
| SWITCH_AVV_052 | switch_vlan_egress_tagged_native_vid_stripped | Pass / Pass | Pass | |
| SWITCH_AVV_053 | switch_vlan_egress_tagged_untagged_ingress_inserts_pvid | Pass / Pass | Pass | |
| SWITCH_AVV_054 | switch_vlan_egress_tagged_untagged_ingress_vlan_disabled_bypass | Pass / Pass | Pass | |
| SWITCH_AVV_055 | switch_vlan_egress_prio_tagged_forces_vid_zero | Pass / Pass | Pass | TAG_PRI egress |
| SWITCH_AVV_056 | switch_vlan_egress_prio_tagged_untagged_ingress_inserts_prio_tag | Pass / Pass | Pass | |
| SWITCH_AVV_057 | switch_vlan_egress_prio_tagged_untagged_ingress_vlan_disabled_bypass | Pass / Pass | Pass | |
| SWITCH_AVV_058 | switch_vlan_egress_untagged_strips_tag | Pass / Pass | Pass | |
| SWITCH_AVV_059 | switch_vlan_egress_untagged_untagged_ingress_stays_untagged | Pass / Pass | Pass | |
| SWITCH_AVV_060 | switch_vlan_forward_member_port (11-18) | Pass / Pass | Pass | |
| SWITCH_AVV_061 | switch_vlan_drop_nonmember_port (11-18) | Pass / Pass | Pass | |

### 5.7 FMR (avv_fmr.c, group fmr)

| Code ID | Name | Added | D / E | 2659 | Notes |
|---|---|---|---|---|---|
| SWITCH_AVV_081..085 | fmr_force_store_and_forward_mode / fmr_single_traffic_class_ctf_enable / fmr_all_traffic_classes_ctf_enable / fmr_ctf_reception_disabled_port / fmr_ctf_tc_port_combination | not coded | Blocked / Not Run | n/a | CTF not observable by SW (needs timing/ILA) |
| SWITCH_AVV_086 | fmr_non_cpu_forwarding_disable_enable | 11-18 `4d7e022c` (was 093) | Pass / Pass | Pass | |
| SWITCH_AVV_087 | fmr_cpu_traffic_forwarding_bypass | 11-18 (was 094) | Fail / Fail | Fail | PORT_STATE CPU exemption only port 5; CS-3672, fix 723_0_007 |
| SWITCH_AVV_088..090 | fmr_invalid_speed_configuration_fallback / fmr_ctf_bad_fcs_frame_propagation / fmr_store_and_forward_bad_fcs_filtering | not coded | Blocked / Not Run | n/a | Board cannot generate bad FCS |
| (none) | fmr_ctf_forwarding_all_tcs | 11-18 `4d7e022c`; 10000 frames/TC `e7aba11c`; ingress mask fixed 12-04 | (no row; PC id switch_997) | Fail | CTF 100M->100M frames never reach link partner; CS-3715 |
| SWITCH_AVV_091 | fmr_rx_mirroring_single_port | 11-18 `7cec1cf3` (was 098) | Pass / Pass | Pass | RX mask = ingress port |
| SWITCH_AVV_092 | fmr_rx_mirroring_multiple_ports | 11-18 (was 099) | Pass / Pass | Pass | Uses PORT_ALL=255 dual-NIC send |
| SWITCH_AVV_093 | fmr_tx_mirroring_single_port | 11-18 (was 100) | Pass / Pass | Pass | |
| SWITCH_AVV_094 | fmr_tx_mirroring_multiple_ports | 11-18 (was 101) | Pass / Pass | Pass | |
| SWITCH_AVV_095 | fmr_combined_rx_tx_mirroring | 11-18 (was 102) | Pass / Pass | Pass | One copy per frame for RX+TX match |
| SWITCH_AVV_096 | fmr_mirror_destination_port_rotation | 12-04 `55d7de3b` | Pass / Pass | Pass | |
| SWITCH_AVV_097 | fmr_mirror_frame_integrity | drafted 12-04, not applied | Not Run / Not Run | n/a | Draft in /tmp/fmr097 (lost) [s:597de286] |
| SWITCH_AVV_098 | fmr_ctf_rx_mirroring_interaction | 12-04 | Fail / Not Run | Fail | CTF 100M->100M |
| SWITCH_AVV_099 | fmr_ctf_tx_mirroring_interaction | 12-04 | Fail / Not Run | Fail | CTF 100M->100M |
| SWITCH_AVV_100 | fmr_rx_mirroring_with_forwarding_disabled | 12-04 | Pass / Pass | Pass | |
| SWITCH_AVV_101 | fmr_tx_mirroring_with_forwarding_disabled | 12-04 | Pass / Pass | Pass | |
| SWITCH_AVV_102 | fmr_mirroring_with_mirror_port_forwarding_disabled | 12-04 (was 995) | Pass / Pass | Pass | |
| SWITCH_AVV_103, 104 | fmr_ctf_frer_enable / fmr_ctf_frer_disable | not coded | Blocked / Not Run | n/a | |

### 5.8 Statistics (avv_statistics.c, group statistics); all added 2026-12-02 `f7ad91c8` (drafted 11-25..12-01, s:bb76c97c)

| Code ID | Sheet ID | Name | D / E (sheet row) | 2659 | Notes |
|---|---|---|---|---|---|
| SWITCH_AVV_105 | same | switch_stats_rx_clear_all | Pass / Pass | Pass | Uses cco_stats_clear_port_stats (`821d1eb2`) |
| SWITCH_AVV_106 | same | switch_stats_rx_byte_eth | Pass / Pass | Pass | 10 x 516 B incl FCS; ZeBu basic 10 |
| SWITCH_AVV_107 | same | switch_stats_rx_byte_sdma | Pass / Pass | Pass | SDMA bytes exclude FCS |
| SWITCH_AVV_108 | same | switch_stats_rx_ucast_eth | Pass / Pass | Pass | |
| SWITCH_AVV_109 | same | switch_stats_rx_ucast_sdma | Pass / Pass | Pass | |
| SWITCH_AVV_110 | same | switch_stats_rx_mcast_eth | Pass / Pass | Pass | |
| SWITCH_AVV_111 | same | switch_stats_rx_mcast_sdma | Fail / Fail | Fail | CPU-port stats count mcast/bcast as unicast |
| SWITCH_AVV_112 | same | switch_stats_rx_bcast_eth | Pass / Pass | Pass | |
| SWITCH_AVV_113 | same | switch_stats_rx_bcast_sdma | Fail / Fail | Fail | Same as 111 |
| (none) | SWITCH_AVV_114 | switch_stats_rx_drop_eth | Blocked / Not Run | n/a | Needs bad-FCS frames |
| SWITCH_AVV_115 | same | switch_stats_rx_undersize_eth (variant 1 PHY loopback `#if 1`; variant 2 cabled ports `#if 0`) | Pass / Not Run | Pass | 48 B runts; loopback forced to negotiated speed full duplex (`0d253271`) |
| SWITCH_AVV_117 | SWITCH_AVV_116 | switch_stats_rx_oversize_eth | Pass / Not Run | Pass | MTUs via cco_port_set_mtu; USB NICs max MTU 1500 |
| SWITCH_AVV_119 | SWITCH_AVV_117 | switch_stats_tx_clear_all | Pass / Pass | Pass | |
| SWITCH_AVV_120 | SWITCH_AVV_118 | switch_stats_tx_byte_eth | Pass / Pass | Pass | +4 B inserted VLAN tag on untagged SDMA frames; ZeBu basic 10 ("120") |
| SWITCH_AVV_121 | SWITCH_AVV_119 | switch_stats_tx_byte_sdma | Pass / Pass | Pass | |
| SWITCH_AVV_122 | SWITCH_AVV_120 | switch_stats_tx_ucast_eth | Pass / Pass | Pass | |
| SWITCH_AVV_123 | SWITCH_AVV_121 | switch_stats_tx_ucast_sdma | Pass / Pass | Pass | |
| SWITCH_AVV_124 | SWITCH_AVV_122 | switch_stats_tx_mcast_eth | Pass / Pass | Pass | |
| SWITCH_AVV_125 | SWITCH_AVV_123 | switch_stats_tx_mcast_sdma | Fail / Fail | Fail | CPU TX counts all as unicast |
| SWITCH_AVV_126 | SWITCH_AVV_124 | switch_stats_tx_bcast_eth | Pass / Pass | Pass | |
| SWITCH_AVV_127 | SWITCH_AVV_125 | switch_stats_tx_bcast_sdma | Fail / Fail | Fail | Same as 125 |
| SWITCH_AVV_128 | SWITCH_AVV_126 | switch_stats_tx_flood_per_port | Fail / Not Run | Fail | CPU-member pass bcast counter 0; ZeBu Fail (12-16) |
| SWITCH_AVV_129 | SWITCH_AVV_127 | switch_stats_tx_filtered_no_count | Pass / Pass | Pass | |
| SWITCH_AVV_130 | SWITCH_AVV_128 | switch_stats_q_clear_all | Pass / Pass | Pass | |
| SWITCH_AVV_131 | SWITCH_AVV_129 | switch_stats_q_enqueue_tc | Pass / Pass | Pass | Enqueue counted on ingress-port slot (inferred from PASS) |
| SWITCH_AVV_132 | SWITCH_AVV_130 | switch_stats_q_dequeue_tc | Pass / Pass | Pass | |
| SWITCH_AVV_133 | SWITCH_AVV_131 | switch_stats_q_sdma_queue | Pass / Pass | Pass | |
| SWITCH_AVV_134 | SWITCH_AVV_132 | switch_stats_q_flood_per_port | Pass / Pass | Pass | Flaky "dequeued Expected 10 Was 11" seen 12-03 |
| (none) | SWITCH_AVV_133 | switch_stats_q_drop_cnt_tests | Not Run / Not Run | n/a | "Waiting on the reply of comcores" |

- Code/sheet ID offset in statistics: code = sheet + 1 for oversize, code = sheet + 2 from tx_clear_all onward (cause: code kept gaps for 114/116/118 when sheet was compacted 12-04). Match by name, not ID. [s:5ac967d6] [s:242d1ae1]

### 5.9 PSFP (avv_psfp.c + inc/avv_psfp.h, group psfp); all added 2026-12-30 `7275199e` (written 12-23..28, s:5f53c067; debugged FRQ runs 2648-2657, s:ed329670)

| Code ID | Name | Sheet name if different | D / E | 2659 | Notes |
|---|---|---|---|---|---|
| SWITCH_AVV_138 | switch_cb_insert_hash_table | | Not Run / Not Run | Pass | Table 1 sub-hash must be the 69-fold (fixed line 215, run 2650) |
| SWITCH_AVV_139 | switch_cb_insert_cam | | Not Run / Not Run | Pass | |
| SWITCH_AVV_140 | switch_cb_capacity_limit | | Not Run / Not Run | Pass | 516 entries; failed 260/516 with simple_70 (run 2652), fixed (2653) |
| SWITCH_AVV_141 | switch_cb_remove_hash_table | | Not Run / Not Run | Pass | Same sub-hash fix |
| SWITCH_AVV_142 | switch_cb_remove_cam | | Not Run / Not Run | Pass | |
| SWITCH_AVV_143 | switch_qci_sti_insert_pcp | switch_qci_sti_insert | Not Run / Not Run | Pass | 8 PCPs -> 8 SFIs |
| SWITCH_AVV_144 | switch_qci_sti_capacity_limit | | Not Run / Not Run | Pass | 2048 = 256 handles x 8 PCP |
| SWITCH_AVV_145 | switch_qci_sti_remove | | Not Run / Not Run | Pass | Failed "Expected 1 Was 8" from stale PC switch_145 stats handler, fixed in script |
| SWITCH_AVV_146 | switch_qci_sti_sfi_id_vld | | Not Run / Not Run | Pass | |
| SWITCH_AVV_147 | switch_tpu_stream_parameter_table_read | | Not Run / Not Run | Pass | Uses P_N_SFI 256, P_N_SGI 4, P_N_FMI 16, 1U<<P_GCL_ADDR_WIDTH 32, P_TOD_WIDTH 96, P_N_GCL_TICKS_WIDTH 32 |
| SWITCH_AVV_148 | switch_tpu_enable | | Not Run / Not Run | Pass | MaxSDU / closed gate / CBS-100 meter, EN=1 vs EN=0 |
| SWITCH_AVV_149 | switch_tpu_trapped_frame_policed | switch_tpu_trapped_frame_exempt | Not Run / Not Run | Pass | Rewritten 12-30: trapped frames ARE policed [m:psfp-trapped-cpu-frames-policed] |
| SWITCH_AVV_150 | switch_tpu_cpu_port_ingress_policed | switch_tpu_cpu_port_ingress_exempt | Not Run / Not Run | Pass | Same; CFG_CPU_PORT 0x10 confirmed run 2656 |
| SWITCH_AVV_151 | switch_sfi_insert | | Not Run / Not Run | Pass | MaxSDU 100 B (sheet/md text still say 500/1000 B) |
| SWITCH_AVV_134..137, 152..188 | 41 plan-only PSFP rows (CB hash/mask, SFI capacity/remove/sgi/fmi/fm_en/sbdtofe, 13 FMI, 12 stream gate, 6 SFI stats) | | Not Run / Not Run | n/a | 152-157 drafted in chat only [s:5f53c067] |

### 5.10 Benchmark (switch_benchmark.c, group benchmark)

| Code ID | Name | Added | Sheet | 2659 | Notes |
|---|---|---|---|---|---|
| (none) | bench_001_rx_throughput_sweep | 11-24 `5fb2e54f` (first-frame/timing fixes 12-09, 12-28) | not in sheet | Pass | Sizes 64..1518 x rates 1..100 Mbit/s, 5 s per point; PC pktgen |
| (none) | bench_002_tx_throughput_sweep | 11-24/25 (fixed `3ed2b407` 12-28) | not in sheet | Pass | PC tshark capture; regex fix for tshark 4.6.6 |
| — | SWITCH_BENCH_001..006 (bench_l2_throughput_eth0_to_eth1, bench_l2_latency_eth0_to_eth1, bench_l3_throughput, bench_l3_latency, bench_l4_throughput, bench_l4_latency) | sheet only (rows 276-281) | Not Run | n/a | Code benchmarks measure SDMA, not eth0->eth1 forwarding |

### 5.11 Plan rows with no code (switch sheet), 2026-12-30
- SWITCH_AVV_000..003 register tests (Pass in C/D from tests_baremetal suites; ZeBu Not Run); 081-085, 088-090, 103, 104 (Blocked); 097; 114 (Blocked); 133; 134-137 and 152-188 (PSFP); SWITCH_BENCH_001-006. Code tests with no sheet row: SDMA_AVV_997 x2, SWITCH_AVV_996, SWITCH_AVV_998, fmr_ctf_forwarding_all_tcs, bench_001, bench_002. [s:242d1ae1] [s:be0a8bd0] [s:5ac967d6]

### 5.12 Historical / removed / draft-only tests

| ID / name | Where | Dates | Fate |
|---|---|---|---|
| SWITCH_AVV_110_switch_stats_rx_core_reset_zero, SWITCH_AVV_125_switch_stats_tx_core_reset_zero (and planned q_core_reset_zero) | avv_statistics.c | 11-26..12-02 | Removed `c11b747f`/`0d253271` 2026-12-02: SWITCH_CORE.CORE.clr (0x1280) has no internal effect on this build (run 1766) [s:bb76c97c] |
| SWITCH_AVV_018_switch_learning_fifo_ordering | sheet only (old numbering) | 10-19..11-17 | Judged redundant with 014/015, removed from plan [s:621eb77e] |
| switch_fdb_lookup_hit_table / _hit_cam / _lookup_miss / dual_table_lookup_hit, switch_trap_destination_port_mask | sheet only | 11-11..12-10 | Covered by existing tests; rows removed 2026-12-10 [s:242d1ae1] |
| SDMA_AVV_996_sdma_ingress_irq_delivery | avv_sdma_ingress.c (local) | 11-02..11-17 | APLIC level vs edge experiment; superseded by SDMA_AVV_011 [hist:2026-11-05] |
| fmr_mirror_destination_port_rotation as SWITCH_AVV_103 | draft | 11-16 | Became SWITCH_AVV_096 on 12-04 |
| switch_throughput (avv_sdma_egress.c ~l.673) and switch_tx_rx_throughput (avv_fdb.c) | user drafts | 11-20..11-23 | Never committed; methods moved to bench_001/002 [s:82684f90] [s:58aa1132] |
| rx_throughput (avv_sdma_ingress.c) | 11-19..11-23 | | Became bench_001 [s:42991a6a] |
| SWITCH_AVV_040_switch_l2_throughput (C++ AF_PACKET receiver proposal) | proposal | 11-18 | Not applied [s:82684f90] |
| ZEBU_AVV_001_switch_flood_eth_send (kit --eth-send) | draft | 12-15 | Not applied [s:845d97e4] |
| Stats drafts 121 rx_drop_sdma, 123 rx_undersize_sdma, 125 rx_oversize_sdma, 138 q_core_reset_zero, 139 q_clear_all (old IDs), 144 q_drop_ingress, 145 q_drop_lookup | drafts 12-01 | | 145 ran (run 1784 Fail: lookup drops not counted) then removed; others not applied [s:bb76c97c] |
| RGMII_AVV_000..008 | feat/avv_rgmii | 10-28 | Local branch only |
| test_switch_queue drop test via TAS gate closure | design 12-09 | | Not implemented [s:8fbde882] |

## 6. Renumbering maps (chronological)

- SDMA 2026-10-19 [s:7a12723f]: old `SDMA_AVV_009..031_test_*` -> `SDMA_AVV_004..021` names (wire IDs "004".."021"); collision of two SDMA_AVV_022 resolved: correct_descriptor=017, self_port_loopback=018, cpu_port_misconfiguration_drop=019, long tx=020, long rx=021. Blind `sed s/AVV_SDMA_/SDMA_AVV_/g` corrupted macros (AVV_SDMA_MIN_FRAME_LEN, AVV_SDMA_Q_INDEX); reverted individually.
- SDMA 2026-11-24 per user table 000-027 [s:32545721]: 011 frame_rx->012, 012 queue_exhaustion->013, 013 queue_recovery->014, 014 frame_size_variation->015, 015 queue_wraparound->016, 016 disabled_queue->017, 017 correct_descriptor->018, 018 self_port_loopback->019, 019 cpu_port_misconfiguration_drop->020, 020 long_duration_tx->021, 021 long_duration_rx->022, 022 cpu_port_unmarked_fdb_forwarding->023; new 010 polling, 011 interrupt_generation, 024, 025, 026. Sheet lacked SDMA_AVV_010 until 2026-12-04 (row inserted; codes then equal sheet). [s:be0a8bd0]
- Switch 2026-10-19..11-02: FDB 004-012, learning 013-018, trap 019-031 then 032-036, VLAN 037-063, LLC tagged 064 -> 999 (11-02), 998 added; bug reproducers counted down from 999 (999 llc_tagged, 998 ethertype_vlan_priority_bug, 997 SDMA reset corruption, 996 gateway echo, 995 mirror-port forwarding disabled). [s:7a12723f] [hist:2026-11-02]
- Switch 2026-11-11/12 [s:42991a6a]: new hash 019-021 -> trap 019-026 renumbered +50 to 069-076; new forwarding 026-034 -> trap 027-036 renumbered +50 to 077-086 (commit `26a5c2b0`/`9192cb9b` body lists SWITCH_AVV_019->069 ... 036->086); aging/bank 035-037; VLAN old 037-049 -> 038-050, new 051-055 (051 broadcast_flood, 052 unknown_ucast_flood, 053 unknown_mcast_flood, 054 fdb_hit_valid_fid, 055 fdb_miss_invalid_fid), old 055-063 -> 056-064, new 065/066 (vlan forward member / drop nonmember); FMR 093/094, 098-102.
- Switch 2026-11-23 to match plan workbook (commit `35758bb3`/`53654c11`, 70 renames) [s:42991a6a]: hash 018-020, forwarding 021-029, aging 030-032, VLAN 033-061, trap 062-080 (switch_trap_llc_tagged 999 -> 080), FMR 093/094 -> 086/087, 098-102 -> 091-095; reproducers 996/997/998 kept. (A first pass that day against the older workbook produced 67 renames and was superseded.)
- Statistics: drafted 110-145 (11-25); 12-01 renumber in .c and .py (122->121, 124->123, 126-137 -> 125-136, 139-143 -> 138-142) [s:887190fd]; 12-02 removal of 110/125 and renumber tx 126-136 -> 125-135, queue 138-142 -> 136-140 [s:2c0792e6]; 12-04 stats 111-141 -> 105-135 (minus 6) and 995 -> 102, sheet fmr_ctf_frer 102/103 -> 103/104, bench rows -> SWITCH_BENCH_001-006 at sheet end (commit `ecbaca12`/`b84e81c6`) [s:be0a8bd0].
- PSFP sheet: 2026-12-22 rows SWITCH_AVV_134..186 (53 tests); 2026-12-23 two exempt tests inserted as 149/150 -> following rows 149-186 -> 151-188 [s:7a8536a7].
- PC wire IDs follow `TEST_ID_RE = (?:switch_|bench_)?\d{3}` (test_automation.py:111); a non-numeric wire ID hangs the board. [s:7a12723f]

## 7. Key source files and helpers (HEAD 7275199e)

| File | Role / helpers |
|---|---|
| `tests/tests_avv/src/avv_main.c` | Unity runner `runAllTests()`: `soc_ethss_init()` failure counts `Unity.TestFailures++`; `avv_init()` failure branch only logs and returns (no failure counted, open); groups list; `avv_deinit()` + `soc_ethss_deinit()`; ZeBu `FW DONE` marker lives only on test/zebu-avv-runs |
| `src/avv_eth_common.c` / `inc/avv_eth_common.h` | `avv_init()` / `avv_deinit()` (cco_hw_reset, then GMII_RX clear released per port at line 362; the 10-20 `avv_fmr_init()` helper no longer exists at HEAD: FMR CONFIG_MODE=1 is now written through `cco_fmr_set_non_cpu_forwarding_enabled()` -> `cco_fmr_control_update()` [s:597de286]), `avv_phy_init()` (exported; PHY probe, advert, link poll, PHY resolved speed mapped by `cco_port_phy_speed_to_fmr_speed()` into `fmr_speed[P_N_PORTS]`), `avv_port_init()` (CFG_PCP regen 0x76543210, FC PCP2TC 0x76543210, ETS and FC TC2FT 0x22222222 = Express, forwarding enabled, `cco_fmr_ps_set()` per port), `avv_sdma_init()` (all used ports x 8 TCs, `AVV_SDMA_BUF_IN_TCM` gating), `avv_fdb_init()`, `avv_fdb_prepare_entry()` / `avv_fdb_execute()`, `avv_sdma_build_frame()`, `avv_sdma_send_and_wait()`, `avv_eth_tx_bc_frames()` (stats address bug fixed 11-12), `avv_print_mac()`, `avv_sdma_recv_frame()` (writes SW_READ_PTR = end of frame; does not wait) |
| `src/avv_automation.c` / `inc/avv_automation.h` | UART1 protocol: `avv_auto_start()` (blocks on "started", no timeout), `avv_auto_uart_handshake()`, `avv_auto_egress_begin()`, `avv_auto_egress_captured_frames(port)` ("return count, <port>"), `avv_auto_ingress_begin()`, `avv_auto_ingress_send_frames()` / `_send_vlan_frames()` ("<port>, <frames>, <size>, <tc>, <vid>"), `avv_auto_ingress_recv_count()` ("return count", port-less by design), `avv_auto_test_end()`; `AVV_AUTO_PORT_ALL` 255; `g_avv_auto_count_pending` enforces request/count order; `AVV_AUTO_UART_TX_TIMEOUT_MS` 1000 |
| `src/avv_fdb.c` / `inc/avv_fdb.h` | `avv_fdb_select_bank(wr, rd)`, `avv_fdb_flush()`, `avv_fdb_rx_frames()` (has the `continue` timeout pattern), `avv_fdb_rx_dropped()`, `avv_fdb_clear()`, `avv_fdb_set_hash(simple, htype)`, `avv_fdb_rj_bucket()`, `avv_fdb_flooding_enable()`, `avv_fdb_select_age_bank()`, `avv_fdb_aging_read()` / `_clear()`; `AVV_FDB_BASE_MAC` 02:00:00:00:00:00, `AVV_FDB_MCAST_MAC` 03:..., `AVV_LEARN_BASE_MAC` 02:11:22:33:44:55 |
| `src/avv_learning.c` | `avv_learn_rx_frames()`, `avv_learn_fifo_status()`, `avv_learn_fifo_read()` |
| `src/avv_trap.c` / `inc/avv_trap.h` | Static rule setters (`avv_trap_ethertype_set/_clear`, `_mac_`, `_llc_`, `_vlan_`, `_all_`, `avv_trap_clear_all`), `avv_trap_recv_cb()` with `g_avv_trap_frames[]` expected context, `avv_trap_rx_frames(q_index, size, count)` |
| `src/avv_vlan.c` / `inc/avv_vlan.h` | `avv_vlan_filter_enable(en, flooding)`, `avv_vlan_egress_tagging_set()`, `avv_vlan_table_write()` / `_flush()`, `g_avv_vlan_vid_seen[4096]` |
| `src/avv_fmr.c` | `avv_fmr_rx_frames()` (IRQ-vector polling, 2 s idle), `avv_fmr_rx_frames_all_ports()`; teardown re-enables forwarding, clears mirroring and CTF |
| `src/avv_statistics.c` | `avv_stats_print_rx/_tx/_queue()` (TEST_LOG_DEBUG dumps), `avv_stats_recv_cb()` |
| `src/avv_psfp.c` / `inc/avv_psfp.h` | `avv_psfp_set_hash(bool simple, uint32_t htype)` (RMW CFG_HASH_SID keeping LENGTH), `bool avv_psfp_set_gate(bool static_mode, const struct cco_qci_sgi_entry *sgi, const struct cco_qci_sgate_cfg *cfg)` (static: stop schedule then write SGI; scheduled: clock init, SGI insert, cco_qci_sgate_config, wait base time); own CB insert at exact bucket |
| `src/switch_benchmark.c` | `avv_bench_nic()` ("nic setup/ready/start/running/stop/stopped/capture/captured"), `avv_bench_rx()`, `avv_bench_drain()`, `avv_bench_tx()`; results printed with TEST_LOG (visible in Release) |
| `src/avv_sdma_egress.c` / `avv_sdma_ingress.c` | `sdma_egress_q_halted()`, `avv_sdma_next_ptr_offset()`, `avv_sdma_rx_cb()`, `avv_sdma_next_rx_wr_ptr()`, `avv_sdma_port_irq_mask()`, `sdma_rx_isr()` |
| `scripts/test_automation.py` (1405 lines) / `test_automation.sh` | PC partner: scapy frame builders, FrameCapture (inbound BPF, 16 MB SO_RCVBUFFORCE with SO_RCVBUF fallback), dual NIC `AVV_ETH_IFACE_0/1`, pktgen/tshark control, `PROGRAM_LIFETIME 900`, `TEST_LIFETIME 120`; PSFP handlers lines 969/1357; deployed copy on mipsbtc805 at `/srv/nfs/avv_automation` must be updated by hand |
| `third_party/drivers/cco874/CMakeLists.txt` | cco874_baremetal sources added by Adarsh: cco_trap.c (10-21), cco_hash.c (11-11), cco_stats.c + cco_counter.c (11-26), tsn/qci.c + tsn/fmdb.c + cco_clock.c (12-30) |
| `middleware/osa/cco_osa_baremetal.h` | `os_bf_shf` define added 12-30 (needed by tsn/qci.c) |
| `tests/tests_baremetal/src/*` | PHY test_phy.c (group phy_dp83865), test_sram.c, test_misc.c, test_sdma.c, test_mdio_gbl.c, test_switch_core.c, 12 x test_switch_<module>.c (36 RO/WO/RW tests); `tests/tests_manual/src/test_phy_{linkdown,loopback}.c` |
| `middleware/diag_test/{bringup.c,bringup.h,diag.c}` | `diag_handle_bringup()`, PHY BIST TX, raw SDMA TX, `diag_bringup_recv_test_frame()` (branch feat/diag-bringup-recv) |
| Off-repo tooling | `~/automation_scripts/elf_to_axi_tcl.py` (JTAG-AXI fast loader), `~/some_imp_files/zebu_auto/{zrun.sh,zsel.py,zparse.py,zsummary.py,zxlsx.py}`, `~/.claude/skills/update-test-plan/update_test_plan.py`, `/tmp/frq_submit.py` (transient) |
