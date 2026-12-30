# Workstream: early bring-up, PHY/MDIO, register tests, loopback, diag_test, 2-PHY adaptation, knowledge base (Jun..Oct 2026)
scope: Everything Adarsh did before and around the start of the AVV suite (2026-06-29..~2026-10-06), plus later follow-ups on the same artefacts (register re-audit on 723_0_005, PHY register verification, diag_test recv, RGMII/100M bisect branch). Sources for July..mid-Nov are only prompt history [hist:*] and git [c:*]; transcripts exist only from 2026-10-19. Outcomes in the July..Sept period are known only when a later prompt or a commit states them.
see_also: 01_profile_and_context.md, 02_timeline.md, 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 11_code_inventory_git_tests.md, 14_open_items_handover.md, 15_glossary.md

## 0. Quick facts

| Item | Value |
|---|---|
| Period | git activity from 2026-06-29; prompts from 2026-07-17 [hist:2026-07-17]; AVV design decision 2026-10-06 [hist:2026-10-06] |
| Repo | `~/work` = `MIPS/swp-sdk-ravendrive-nw`; integration branch `dev` [static §1] |
| Main test dirs | `tests/tests_baremetal/{src,inc}` (114 commits by Adarsh, largest author), `tests/tests_manual/src` (old name `tests_mannual`), `middleware/diag_test/` [static §1.1] |
| Board | proFPGA btc804 (`mipsbtc804.mipstec.com`), VU19P, 2 x TI DP83865DVH on `EB-PDS-GBITETHERNET-R1` = switch ports 0 and 1; port 2 has no PHY [m:claude-knowledge-base; ~/claude/02_phy_dp83865.md] |
| RTL on board | 722_0_003 bitfiles ("old release", actually Comcores 723_0_003 RTL) until 2026-10-26, then 723_0_005 [m:MEMORY index; ~/claude/05_known_hw_issues.md] |
| Toolchain | `~/tools/riscv-elf/v3.12` (GCC 15.2.0, riscv32-mti-elf) [hist:context] |
| Merged PRs from this period | #10, #17, #19, #21, #18, #23, #27, #26, #31, #50, #49, #52 (table §9) [static §1.2] |
| Self-description | "I am new to embedded world" (2026-07-24) [hist:2026-07-24]; "software guy, not RTL guy" [hist:style] |
| Final state (KT 2026-12-16) | "PHY ---> Work is complete" (merged) [hist:themes; static §6 kt.md] |

## 1. Unity/test-framework fixes and misc unit tests (2026-06-29..2026-08-04)

- First commits fix the Unity test framework: `267b2dc7` declare `UNITY_OUTPUT_FLUSH_HEADER_DECLARATION` with `(void)` (-Wstrict-prototypes), `4d61a1d5` void prototype for `test_framework_flush` (2026-06-29) [c:267b2dc7] [c:4d61a1d5].
- README binary paths: `6680e0aa` (06-29), `778359b6` (07-02) [c:6680e0aa].
- `afa3e9cd` (06-30) and `d906b859` (07-02): initialise `cco_data` from `cco_config` and check errors with Unity macros [c:d906b859].
- `os_mul_u64_u64_div_u64()` test: `963890ac` (07-08) test, `4a3479c0` CMake, `1f92bda8` test group; renamed `717195d5` to `test_os_mul_u64_u64_div_u64_returns_expected_results`, group renamed `test_misc` (`353b8905`, 07-10); `b8e1da68` (07-31) add `test_misc.c` to build [c:963890ac] [c:353b8905].
- 64-bit Unity: review comment said set `UNITY_SUPPORT_64` via CMake (`tests/tests_baremetal/src/CMakeLists.txt`), not by editing `unity_config.h` [hist:2026-07-24]; commit `4ae66a66` "Enable support for 64-bit in UNITY Framework" (07-24) [c:4ae66a66]. PR #21 `test/u64-mul-div` (`bee0db21` hex printing, merged 2026-08-03) [static §1.2].
- Copilot review fixes PR #17 `fix/copilot-pr-review` (7 commits, merged 2026-07-30): trailing spaces, `cco_free()` in TEST_TEAR_DOWN of `tests_freertos/src/test_phy.c` (`846b60f4`) [c:846b60f4]. PR #19 `fix/build-breakage` `f0b3cc51` removed invalid `cco_free()` return check, added `unity_fixture.h` [c:f0b3cc51].
- 2026-07-28 session 09b4c234: README for `fix/copilot-pr-review`; a 115 KB diff produced an "API error" (context limit) [hist:2026-07-28].

## 2. SRAM / ROM / MRAM execution-region work (2026-07-17..2026-09-07)

- First problem (2026-07-17, sessions 306ebcf0, 4ca95220): `tests_baremetal.elf` did not run `test_dp83865` tests (`tests_baremetal/test_phy.c`, group `phy_dp83865`); wanted all tests_baremetal to run from SRAM (`sram_mem` at 0x10000000); checked `build/baremetal-debug/**/tests_baremetal.map` for `_start` at 0x10000000 [hist:2026-07-17].
- 2026-07-24..28 (5eff0fc0): how to run from SRAM; `PI_VECTOR_ADDR[0]=0x10000000`; checked `tests_baremetal.map` [hist:2026-07-24].
- Commits (PR #18 `test/sram-execution-and-linker-validation`, merged 2026-09-01; 16 user commits):
  - `96d1dc7b` (07-25) execute helloworld from SRAM; `b0fb685b` (07-25) read/write whole 1 MB SRAM region; `098f5950` SRAM length 1 MB [c:96d1dc7b] [c:b0fb685b].
  - `8401a13f`, `244744ed` volatile SRAM pointer; `60401511` const `gSRAMRegion` [c:8401a13f].
  - `db105ec9` (07-29) "Generate separate ELF files for ROM and SRAM execution" (map/bin/disasm for both; selective placement in ROM, SRAM or both) [c:db105ec9].
  - `a9c32d95` (08-24) define `EXEC_REGION_ROM` and `EXEC_REGION_SRAM` explicitly for all builds; `f77d0f11` (09-07) assign test groups to ROM and SRAM regions [c:a9c32d95] [c:f77d0f11].
- `test_sram.c` group `sram`: `test_sram_read`, `test_sram_write`, `test_sram_write_read`, `test_sram_write_read_whole_region` [static §1.6; code check].
- MRAM (PR #27 `test/mram-execution-linker`, merged 2026-09-08): `9cf466df` (09-02) MRAM linker script + MRAM execution; `2b73e403` helloworld_mram app; `8357e3e0` add to bare-metal build list; `67f1e02b` MRAM 8 MB -> 4 MB; `3765c125`, `0751526c` `_write` fixes (return error for unsupported fd, full length after UART write, single return) [c:9cf466df] [c:67f1e02b].
- 2026-09-04 (69f4a74d): new app `helloworld_mram` needed ELF/preset; implement `_write` for tests_baremetal so `os_printf` in `cco_phy.c:397` prints [hist:2026-09-04].
- Open, never merged: `fix/rom-exec-build-break-and-sram-bug` `ee19d734` (09-07) "separate ROM/SRAM test coverage and avoid SRAM self-overwrite" [static §1.3]. Listed as B6 in the KT branch audit [s:13205f4a].
- Later relevance: the FPGA fast-load flow uses vectable = ORIGIN>>2 (SRAM 04000000, MRAM 18000000, ROM 06000000) [m:fpga-run-flow]; Bumblebee MRAM_0 is at 0x40000000 and `corvi_mram.ld` needed `--defsym=__nvm_origin=0x40000000` for tests_avv (found 2026-12-30) [s:ed329670]. See 07_ws_infra_automation_runs.md.

## 3. Bare-metal MDIO / PHY register access and trap debugging (2026-07-20..2026-07-28)

- Goal (2e1fa2b4, 07-20..21): minimal bare-metal code to read/write PHY registers without the `phy_dp83865` libraries; found MDIO base / MDIO control base; asked whether `os_fpga_iowrite32()` is OS dependent; polling with `delay_us(10)`, timeout 10000 for a 25 MHz CPU; new file `tests_baremetal/test_phy_reg.c`; asked why `C22_MDIO_MDIO_SETUP_BASE_ADDR` is unused [hist:2026-07-20].
- Pointer-arithmetic bug (5eb33d99, 07-21): `volatile uint32_t *reg_addr = C22_MDIO_BASE_ADDR + addr + (MDIO_LANE_STRIDE * lane);` [hist:2026-07-21].
- Comparison with Comcores `cco_mdio.c` (71fdd29f, 07-21..23): address formulas, macro expansion; "setup read hangs"; read switch-core IP ID at 0x00ac1000 ("case b"); read the integration doc; learned `cco_gbl_init()` is needed to enable MDC; asked about `cco_hw_init()`, `cco_init()` parts (`cco_hw_detect` configures SDMA + switch, `cco_ptp_init`, `cco_clock_init`) [hist:2026-07-21..23].
- Trap (07-22): debugger showed trap on `lw a3,4(a5)` with a5=0xac7000 (PC 0x18000248 -> trap vector 0x18000680); someone gave code to print `mcause`/`mtval`; integrated a trap printer and a "store-fault override" into `test_phy_reg.c` on branch `feature/phy-test-cases`; asked about PMP/region config for 0x00ac7000 [hist:2026-07-22]. 2026-08-04 (962ea58d): meaning of `mcause = 0xB0000FFE` [hist:2026-08-04].
- Temp commit `e462e433` on `temp/phy-test-cases` (07-20): phy_dp83865 group built for SRAM, "Testing is not done yet" (never merged) [c:e462e433].
- 2026-08-04 (b50cb2e7): 4 MDIO control registers and lane bits 28..24 vs only 4 ports [hist:2026-08-04].
- Outcome of the raw-MDIO path is not stated in prompts; the merged PHY suite uses the cco874 driver (`cco_phy_*`) (inferred from test file contents).

## 4. PHY DP83865 test suite (2026-07-02..2026-09-28)

### 4.1 Tests (code at HEAD)

| File | Unity group | Tests |
|---|---|---|
| `tests/tests_baremetal/src/test_phy.c` | `phy_dp83865` | `test_phy_reset`, `test_phy_reg_read`, `test_phy_reg_write_readback`, `test_phy_autoNegotiation`, `test_phy_autoNegotiation_custom_speed`, `test_phy_report_configuration` (13 user commits, 9 by sagrawal) [static §1.6] |
| `tests/tests_manual/src/test_phy_linkdown.c` | `phy_linkdown` | `test_phy_reset`, `test_phy_report_configuration`, `test_phy_detects_link_down` |
| `tests/tests_manual/src/test_phy_loopback.c` | `phy_loopback` | `test_phy_reset`, `test_phy_report_configuration`, `test_phy_loopback_autoNegotiation`, `test_phy_custom_speed_no_autoNegotiation` |

### 4.2 Commit history

| Date | Commit | Content |
|---|---|---|
| 2026-07-02 | `6dfb71d3` | feature: test for AutoNegotiation [c:6dfb71d3] |
| 2026-07-08 | `f5ac915f` | remove syntax errors in autoneg code |
| 2026-07-10 | `240d9acc` | remove test_phy.c changes as part of PR#6 |
| 2026-07-13 | `dad8daa6` | PHY status and configuration reporting test |
| 2026-07-13 | `759ba4e5` | PHY link-down detection test |
| 2026-07-13 | `8daaee71` | PHY probe test |
| 2026-07-13 | `ea97836c` | PHY reset test |
| 2026-07-13 | `a3244af3` | simplify autoneg test (TEST_PRINTF, drop redundant PHY address init) |
| 2026-07-13 | `4b8ad313` | register test covering all DP83865 registers, write-readback, `SET_TEST_ERR_ON_FAILURE()` macro [c:4b8ad313] |
| 2026-08-24 | `0eb46aed` | autoneg of the 2 PHYs available on FPGA |
| 2026-08-25 | `8828790b` | loopback autoneg test |
| 2026-09-07 | `e1b35e7e` | rename `gEthData` -> `ccod` (driver naming) |
| 2026-09-07 | `e81e7b98` | Copilot review: assert in `set_test_err_on_failure`, NULL terminator in driver table, comments, validate exact negotiated speed |
| 2026-09-07 | `e658cc32` | manual tests in separate file (`tests_mannual`) |
| 2026-09-07 | `7bb24e59` | add `cco_phy.h` via `target_include_directories` |
| 2026-09-08 | `290037cb` | custom speed test with autoneg disabled |
| 2026-09-08 | `4ed8c697` | PR review: rename manual-tests file; enable 1000 Mb/s in custom-speed tests |
| 2026-09-09 | `b4aadcb9` | use "-" instead of em-dash |
| 2026-09-28 | `c8736c95` | "Limit PHY/MDIO access to 2 PHYs wired on FPGA Board" (merged via PR #49, 2026-11-11) [c:c8736c95] |

- PRs: #10 `feature/tests-comcores-port` (14/14 user commits, merged 2026-07-30: PHY autoneg, reset, probe, link-down, status, u64 mul/div, Unity 64-bit, freertos test fixes); #26 `feature/phy-test-cases` (18 commits, merged 2026-09-09: 2-PHY autoneg, loopback autoneg, custom speed no-autoneg, manual tests file) [static §1.2].

### 4.3 PHY debug episodes (from prompts)

- 2026-08-19 (823c2cda, baf4e9d1): `test_phy.c` build break; UART print mechanism (`apps/helloworld/main.c`); `os_printf` from `cco_phy.c` not printing -> added `_write` stub in `test_main.c` [hist:2026-08-19].
- 2026-08-21 (ff3000db): own `test_phy_baremetal.c` timed out where Comcores `cco_phy_read()` worked; wrote bare-metal "report PHY status" (incl. link partner 10/100/1000), advertisement + restart-autoneg test using `adv_all_link_modes`, reset test (BMCR 0x8000, wait, poll bit 15, expect 0x1140). User then: "auto-neg done, link established, now tell me a way to send the packets" [hist:2026-08-21].
- 2026-09-07 (76608eea): new folder `tests_mannual` (CMake), `phy_loopback.c`, `phy_linkdown.c` (file-top config comment); comment "Do not use cco_probe() here, as it resets the PHY and initiates auto-negotiation..."; `test_common.h` included per test file, not via `test_config.h` [hist:2026-09-07].
- 2026-09-08 (3a448cf6): `os_printf` in `cco_phy_set_config`; `ret = -95`; tab in TEST_PRINTF; `test_phy_custom_speed_no_autoNegotiation` placed after `test_phy_loopback_autoNegotiation` [hist:2026-09-08].
- 2026-09-25: GMII wiring but 100 Mb/s wanted: MII `mode_sel` in `CFG_ETH_PORTS`; did not work with the GMII bitfile [hist:2026-09-25].

### 4.4 Later PHY-related facts (cross-period, for completeness)

- PHY ID: DP83865 driver ID `0x20005c7a`, mask `0xfffffff0`; `PHYSTS` 0x11 speed [4:3], duplex [1]; PTP delays TX 152 ns, RX 384 ns; reset >=150 us low then 500 us before MDIO [~/claude/02_phy_dp83865.md].
- Registers the firmware touches, verified against code 2026-11-17: 0x00 BMCR R/W, 0x01 BMSR R, 0x02 PHYID1 (0x2000), 0x03 PHYID2 (0x5c7a), 0x04 ANAR R/W, 0x05 ANLPAR R, 0x09 GBCR R/W, 0x0A GBSR R, 0x0F GBESR R (cco_phy.c); 0x11 PHYSTS (ti_dp83865.c); 0x19 BIST_CFG1 and 0x1A BIST_CFG2 (`middleware/diag_test/bringup.c`). Defined but unused: 0x06 ANER, 0x07 ANNPTR, 0x08 ANNPRR, 0x0D MACR, 0x0E MAADR, 0x18 BIST_CNT. KB note had listed ANER wrongly; corrected [s:621eb77e].
- No DP83848 driver (ID 0x20005c90) exists; cco874 PHY layer has TI DP83865, TI DP83867, Marvell 88E15xx, Microchip LAN8742 + LAN8830, JLSemi JL2121; no generic Clause-22 fallback; how-to-add described (2026-11-17) [s:8972242a].
- Driver IDs (masked 0xfffffff0): DP83865 0x20005c70, DP83867 0x2000a230, Marvell 88E15xx 0x01410dd0, JL2121 0x937c4030 [s:95dc7d36].
- `&ti_dp83865_driver` was listed 3x in `phy_driver_table[]` (cco_phy.c:43/49/55) plus 3x duplicate includes (merge leftover from 874_3_006 integration `35d84479`); removed in `b1dfc288`/`26c8b6d8` "Restore default PHY driver flags and drop duplicate DP83865 entries" (2026-12-09); `03ddabd4` "Group TI PHY drivers to avoid reordering changes" (2026-12-15) [s:95dc7d36] [s:5141513f] [c:26c8b6d8] [c:03ddabd4].
- Comcores ticket CS-3570: `cco_phy_find_driver` PHY ID mask bug (documented section s10 on Confluence page 3542942574) [s:621eb77e].
- No software or RTL path writes DP83865 AUX_CTL (0x12, bits 13:12); `ti_dp83865.c` (90 lines) does zero register writes; MDIO master driven only by register bus, decoupled from GBL mode_sel (723_0_005 RTL); used to answer colleague Charan on GMII vs RGMII straps (2026-11-02). Straps RGMII_SEL0/1 changed 0,0 -> 1,1 on 2026-10-22; hardware still behaves GMII at 1G (contradiction with board XML unresolved) [s:7a12723f] [~/claude/02_phy_dp83865.md].
- btc805: `cco_phy_probe failed: -5` (MDIO TAERR) on every ELF since FRQ reprogram 2026-11-16 08:31; `.cfg` vs `.prj` strap mismatch on btc804 proFPGA config (`eth_phy2` RGMII_SEL=1,1, PHY_ADDR1=1 -> addr 3) [s:854803da] [m:check-cmake-platform-before-frq].
- ZeBu PHY models sit at MDIO addresses 0,1,2 on bus 0 (PHY ID 0x2000_5C70); board uses `HW_PHY_ADDRS {1,3,1}`, `HW_PHY_MDIO_BUS {0,0,2}`; fixed in `bsp/profpga_18gb/inc/hw_config.h` and `soc.h` (commit `16317905`) [s:95dc7d36].
- KT (2026-12-16): PHY work complete [static §6].

## 5. Register read/write test suites (2026-07-25..2026-09-16; re-audit 2026-10-26..28)

### 5.1 Framework

- Macros in `tests/tests_baremetal/inc/test_common.h` (moved there from `test_config.h`; 2026-08-18 changed to use `os_fpga_ioread32()`; print written/readback values per mentor) [hist:2026-07-31] [hist:2026-08-17] [c:f91907e4]:
  - `TEST_RO_REG(base, offset, size, expected, name)`
  - `TEST_WO_REG(base, offset, size, value, name)`
  - `TEST_RW_REG(base, offset, size, value, name)` (write, read back, restore)
  - `TEST_RW_REG_NO_RESTORE(...)` (staged programming; commit `9cbc4c09`, 2026-09-07)
  - `TEST_WO_STROBE_REG(base, offset, size, strobe, expected, name)`
  - `TEST_WO_STROBE_POLL_REG(base, offset, size, strobe, ready_mask, expected, timeout, name)` (poll timeout added 2026-08-03 week) [code check; hist:2026-08-03]
- Each module file has `test_readonly`, `test_writeonly`, `test_readwrite` (3 tests each) [static §1.6]. HEAD has about 276 `TEST_*_REG` invocations across the module files (fp_le_wrapper 59, tpu_fc_wrapper 46, reu_fmr_wrapper 34, egress_traffic_scheduler 29, sdma 24, tss 20, ingress_statistics 19, switch_core 8, queue_statistics 8, egress_statistics 7, rx_ports_layer 6, mdio_gbl 6, frame_buffer_system 5, congestion_management 3, tx_mac 2) [code grep 2026-12-30].
- Expected values: named macros instead of magic numbers (`2c66d7bd`, `09c7ec4f`, `b6604087`, 07-28/29); header of named expected values (e.g. `0x4D444D41` SDMA IP ID, `sdma_ip_value`, `*_default_value`) [hist:2026-07-28] [c:2c66d7bd].
- Rule for RO defaults (user's instruction template 2026-08-07): check driver first, then `third_party/drivers/cco874/regmaps/d74_parameters_pkg.h`, then the HTML regmap ("in html file it's wrong sometimes") [hist:2026-08-07].
- STB timer: `static volatile uint32_t *STB_base = (volatile uint32_t*) 0x01000000UL; *STB_base |= (1U<<0);` added to every relevant TEST_SETUP (needed for WO_STROBE tests; `050f0dd4`, 2026-08-25); later replaced by `TIME_init()` (`0f4e0950`, 2026-11-04) [hist:2026-08-25] [c:050f0dd4] [c:0f4e0950].
- Mentor review (2026-08-17/18): print written/readback values; print queue index for SDMA HW write/read/in-flight pointer lines (`f91907e4`); TODO comments for non-working registers, e.g. "Re-enable CBS register validation once the CBS registers are functional and accessible in hardware/FPGA" in `test_switch_egress_traffic_scheduler.c`; "/* TODO: Documented as RW, currently behaves as WO. Revisit after fix. */" (`45cdf915`, 08-25) [hist:2026-08-17] [hist:2026-08-25].
- 2026-07-31: mentor asked to think about a Python script generating expected-value .h from the HTML regmap (not shown as done) [hist:2026-07-31].
- User warnings to Claude in this period: "it takes mine effort to clean up your code"; "don't directly write into file, first tell me what will you write" (2026-08-05) [hist:2026-08-05].

### 5.2 Module coverage (commit, date, notes)

| Module / file | Commits | Notes |
|---|---|---|
| SDMA `test_sdma.c` (d89_stream_dma_core) | `affcf88f`, `1b30cf0b` RW, `1f966dfd` WO, `6c86e18f` RO (2026-07-25); `09c7ec4f` macros | 07-25: extended for `SW_WRITE_PTR`, `Q_READY_INGRESS/EGRESS_0/1`, `MSIX_IRQ_ENABLE_EGRESS/INGRESS_0/1`. Suspected `SW_WRITE_PTR` write-only though doc says RW (read test failed). `q_in_use_ingress` documented RO but not in code. WO values from driver: pointers are offsets >>3, queue base 128-byte aligned, queue length 8 KB, `SDMA_QUEUE_BASE_ADDR = SRAM_MEM_BASE_ADDR`, `SDMA_QUEUE_SIZE_BYTES = 8 KB`; `SRAM_BASE_ADDR` wrong as WO test value. HW read/write pointers are RW -> moved to RW test (reset then read back). HW_*_PTR documented RO but driver writes them (`cco_sdma_hal.c`) [hist:2026-07-25] [hist:2026-07-28] [hist:2026-08-25] |
| Switch core `test_switch_core.c` (d74_switch_core) | `50ac7232` (07-27), `2c66d7bd` | first named `test_switch.c`, renamed, group `switch_core`; typecast fix `(uint32_t *)(HW_FPGA_SWITCH_BASE_ADDR + D74_SWITCH_CORE_CORE_BASE_ADDR)` [hist:2026-07-27] |
| Frame parser + lookup engine `tests_switch_fp_le_wrapper.c` | `8e24f0f2` (07-29), `3df01123` (07-30), `7a4fb677` strobe macros (07-31), `ff3d0b74` (09-07) | RO/WO/RW tables from HTML `d74_1g_tsn_switch_register_map_full (1).html`; real values e.g. `CFG_QINQ` 0x20 TPID 0x8100/0x88A8; six frame-parser RAM registers crashed the code -> moved to WO test (07-29); submodules d74_cb_lookup_engine, d74_qci_lookup_engine, d74_fdb_lookup_engine; `D74_CB_LOOKUP_ENGINE_EXECUTE` failing and all CB register tests hung (commented out); `LE_CB_EXECUTE_STROBE` changed from Flush bit to Execute bit (`ff3d0b74`); CB and QCI registers uncommented when working (`45a1391b`, 08-20) [hist:2026-07-29] [c:ff3d0b74] |
| TPU/FC wrapper `test_switch_tpu_fc_wrapper.c` (filter statistics, stream instance, traffic policing, gate processing, frame classification) | `b23ca70c`, `11ec3bb3` (08-05), `744cd38b`, `2818115c`, `a22d7094` (08-07), `b3f8cc0b` (08-12), `9f82bf13` (08-20) | config ordering: enable bit only after valid config; FMI table 1 written last after tables 2,3,4, then WSTRB; RO defaults `CFG_SP_TABLE_1 = 0x00040100`, `CFG_SP_TABLE_2 = 0x00100010` (flow_meter=16=P_N_FMI, list_max=16), `CFG_SP_TABLE_3 = 0x00200060` (cycle_max=96, interval_max=32); `GCL_OP_CTRL` strobe test failed "Expected 0x10000110 Was 0x40000110"; use `D74_FRAME_CLASSIFICATION_CFG_FC_PCP2TC_SIZE` not 5 [hist:2026-08-03] [hist:2026-08-07]. Re-audit 723_0_005: `SIT_CFG_SP_TABLE_2 supported_list_max` is 0x20 [~/claude/05_known_hw_issues.md] (later PSFP study: `0x00200010`, list max 32 [s:3037f299]) |
| Congestion management `test_switch_congestion_management.c` | `06a258b9` (08-07) | file/header created 08-07 [hist:2026-08-07] |
| Egress/queue/ingress statistics | `f31ec3d1`, `1819b55c`, `de05779b` (08-09); `e460d6b4`, `464b5f6f`, `c97ef085` (08-12); `58e2dbfa` (08-20) | statistics registers: RO test only (`58e2dbfa`) [c:58e2dbfa] |
| TX ports layer / TX MAC `test_switch_tx_mac.c` | `d84f177e` (08-09), `9f2062d9` (08-21) | `CFG_VLAN_TXP` is write-only per driver; HTML wrong (08-10); RW test for tx_mac_port (08-21) [hist:2026-08-10] |
| Forward mode resolution | `1a37e8a5` (08-09) | port state RW only; mixed RO/RW bits [hist:2026-08-09] |
| REU instance table + REU stream statistics `test_switch_reu_fmr_wrapper.c` | `4ed9a4e3` (08-09), `4d35a704` (08-20) | 13 RO regs individual calls; ID `0x44464D52` [hist:2026-08-09] |
| Frame buffer system | `3b4ea00d` (08-10) | `FBS_CFG` halt on both RO/RW [hist:2026-08-10] |
| RX port layer `test_switch_rx_ports_layer.c` | `a8c8f728` (08-10), `6e438300` MAC_Indication | `MAC_CONF` suspected write-only (test RW first, expect 0x0) [hist:2026-08-09]; later `2f58b855` clear MAC FIFO for each lane, `cddba26b` use `MAC_CONF_0` to clear FIFO of all MACs (PR #31 `fix/switch_reg_rw`, merged 2026-09-16) [c:2f58b855] [c:cddba26b] |
| Egress traffic scheduler (TAS, CBS, ETS) | `99f55b27`, `9d423037`, `eaf15743`, `e99c0f4f` comment CBS (08-11); `dc2a37ee` (08-12); `c0698e59` uncomment working CBS (08-20) | `CBS_IDLE_SLOPE_WR` max 0x1FFF (qav.c:37, 1 Gb/s), strobe 0x00002100 expect 0x00002000; `CBS_IDLE_SLOPE_WR` and `CBS_DEF_IDLE_SLOPE_WR` are RW; `TAS_OPER` default 0x0000FF00 (re-audit 723: reset 0, `TAS_OPER_EXPECTED 0x0`); tas_cfg mixed bits custom test; d74_ets all write-only [hist:2026-08-11] [hist:2026-10-26] |
| TSS / TOD `test_switch_tss.c` | `fe85a768` (08-11), `a1d7b8e1` (08-25) | `TS_FIFO_OP` wo_strobe; time-of-day trigger regs SET/CAPTURE/INC_STATUS wo_strobe; `GET_ACCESS` RO vs 0x0; `TOD_PUT_ACCESS_RAM`, `TOD_REG_CAPTURE_ALL`; "Documented as RW, currently behaves as WO" TODO [hist:2026-08-11] [hist:2026-08-25] |
| MDIO + GBL `test_mdio_gbl.c` | `1bcadd4b` (09-02) | 3 registers excluding MDIO control/data; tests `test_mdio_gbl_reg_readonly`, `_readwrite` [hist:2026-09-02]. Later baremetal FRQ runs 1237/1248: `test_mdio_gbl.c:39` read-back 0x796D0000 failure [s:42991a6a] |
| FDB lookup engine aging data | (08-25) | `FDB_LOOKUP_ENGINE_AGING_DATA` documented RO but driver reads and writes [hist:2026-08-25] |
| `D74_TRAFFIC_POLICING_CORE_CFG_TPU` | (08-12) | check whether driver reads it [hist:2026-08-12] |
| Misc | `ad2c6ae1` (09-02) all test files in CMake; `1b0ca009` include test_common.h; `ccbb5448`, `bba9fdbe` (09-16) macros for port counts | — |

- 2026-08-12 series "Use Correct register access test based on driver implementation" (`dc2a37ee`, `e460d6b4`, `464b5f6f`, `c97ef085`, `b3f8cc0b`, `aeb64210`): access type taken from driver behaviour where docs disagree [c:aeb64210].
- PR #23 `feature/test-Eth-SS` (61/61 user commits; merged 2026-09-08 by amalviya-mips) = all switch submodule + SDMA register tests; branch name `feature/lookback-tests` used for part of the register work (`584f9459` merge dev 08-07) [static §1.2-1.3]. PR README written 2026-08-04 (rebased on dev, 14 commits) [hist:2026-08-04].
- d2ab097a (2026-07-29..09-02, 161 prompts) was the main register-test session [hist:sessions].
- Open question (07-30): is `parameters_pkg.h` regenerated per FPGA bitfile ("will ask the fpga guy") [hist:2026-07-29].

### 5.3 Discrepancy reporting

- Register doc discrepancies were reported to Comcores via the weekly sync: user checked the list in "MSP-MIPS _--_ Comcores SW team weekly syncup (12-08-2026)" PDF against the 723_0_004 HTML (2026-10-05) [hist:2026-10-05]. Confluence page 3436872026 "MIPS<->Comcores SW weekly syncup (12-08-2026)" v13 (2026-08-12) was created by Adarsh [s:13205f4a].
- Comcores tickets: CS-3558 "Register access mismatches between spec, driver and HW across Eth-SS modules" (Closed); CS-3566 "TSN Switch subset of registers still not matching documented behavior" (Waiting for customer) [s:621eb77e].
- Old-release register discrepancies vs 723_0_004 RTL; `FRAME_PARSER_CFG_VLAN` read used to halt (d3ca27cd, 2026-09-22) [hist:2026-09-22]. Final RTL explanation: RAM-backed frame-parser registers (CFG_VLAN, CFG_TRAP_ALL, CFG_TRAP_VLAN, CFG_TRAP_VLAN_DST, CFG_QINQ, CFG_PCP) are write-only in 722 (`ram_ack_array = wr_a` only); reading hangs the CPU bus [s:7a12723f].
- Readback replies to Comcores (Christopher) on read-only registers (2026-11-02..04) [hist:2026-11-02].

### 5.4 Re-audit for 874_3_007 / 723_0_005 (2026-10-26..2026-10-29)

- New bitfile on btc804 (2026-10-26): `rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release/ProFpga_top.bit` = RTL `1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005` (regmap `doc/c23_subsystem_register_map.html`) [hist:2026-10-26].
- Branch `fix_test_baremetal/integrate-rel-874_3_007` (from teammate's integration); build `cmake --preset tests_baremetal -DTOOLCHAIN_DIR=$TOOLCHAIN_DIR && cmake --build build/tests_baremetal --target tests_baremetal_sram --parallel`; Claude ran on FPGA via btc804 (Vivado TCL, minicom). Fixes: memory-map changes, switch core reset for 4 vs 3 GMII ports, deprecated offset; do not edit autogenerated `P_CF_EN`; remove macsec/time changes; `TAS_OPER_EXPECTED 0x0`; PHY port 0 not connected [hist:2026-10-26].
- Commit `423a9295` "fix register read-write tests by modifying the expected values" (PR #52, merged 2026-10-27) [c:423a9295].
- Session bf22a2c6 (10-27..28): audited every `TEST_*_REG` in tests_baremetal against the 723_0_005 HTML; tests moved into RO/RW blocks; result tables vs 722 issues list; user complaints on run time and "why didn't you ask me for programming?" [hist:2026-10-27].
- Branch `test/reg-audit-723_0_005` commit `b5e86ac5` (2026-10-28) "Align baremetal register tests with 723_0_005 register map: Table RAMs are readable in 723 RTL, so test them as RW instead of WO" (FP cfg_vlan/qinq/pcp/trap_*, FC pcp2tc/tc2ft, WRED green/yellow, FBS cfg_vlan_txp, ETS pcp2tc/tc2ft/subports; `*_ack = rdce|wrce`); SDMA hw_write_ptr/hw_read_ptr RW; scripts `/tmp/regaudit` (parse2.py, extract.py, xref.py); log `~/automation_scripts/uart2_run_723_regaudit.log`. Built, awaiting board run; never merged (local only) [m:reg-audit-723-branch] [c:b5e86ac5].
- Other re-audit findings: `IP_VERSION`/`IP_GIT_*` read 0; TX MAC/MDIO/GBL base addresses moved from 0x2b90-0x2bbc to 0x3420-0x344c [~/claude/05_known_hw_issues.md].
- Jira on 874_3_007 (ee4c2560, 2026-10-27): ID/version registers zeroed; delivered regmap headers base addresses differ from documentation (c22_mdio 0x2b9c vs 0x342c, c2x_gbl 0x2bbc vs 0x344c, d74_tx_mac 0x2b90 vs 0x3420); reference commit 70cea32e36977f625a2a33c2368a59ed1b10d303; merged into one ticket [hist:2026-10-27]. Second Comcores memory-map update PR description (df5f2fdc) [hist:2026-10-29].
- `03a34b85` (2026-10-29, branch `fix/comcores-regmap-update`, later on dev) "Check RX MAC FIFO_CLEAR_DONE only on ports with a PHY" [c:03a34b85].
- In tests_avv, `os_fpga_ioread32/iowrite32` replaced by `avv_ioread32/avv_iowrite32` (2026-10-28) [hist:2026-10-28].

### 5.5 Mapping to the test plan

- The AVV workbook reserves SDMA_AVV_000..003 (`sdma_reg_reset_default_values`, `sdma_reg_read_write_access`, `sdma_reg_strobe_bit_self_clear`, `sdma_reg_reserved_field_handling`) and SWITCH_AVV_000..003 (`switch_reg_*`) for register tests; sheet shows Pass (P-SoC and R-SoC) but no AVV `TEST()` exists; the coverage is the tests_baremetal suites above [s:242d1ae1] [static App.A].

## 6. Functional test plans from driver; loopback tests (2026-08-18..2026-09-09)

- 2026-08-18 (2b919150): functional (not driver-implementation-based) test plans from `third_party/drivers/cco874/tsn/fmdb.c/h`, then `frer.c/h`, then qci [hist:2026-08-18].
- 2026-08-17: asked whether a basic networking send/receive test exists; `looptest_send_recv()` explained [hist:2026-08-17].
- SDMA data-path study (6901bec8, 5c973401, 90cc4254; 08-25..28): SDMA memory test options; switch->SDMA RX path (`neta_rx_collector`, `lwip_rx_dispatcher`, `sw_sdma_rx_cb`); TX path (pbuf -> `sw_low_level_output` -> `sdma_hal_send_frame` -> SW_WRITE_PTR); `tests/loopback_tests/looptest_helper.c`; `cco_api_fdb_insert(cfg.cpu_port, s_dst_mac, VLAN)`; loopback tests built only with `1g_switch_freertos` app (cco_shell); ran single `lb_test_stats_port`; descriptor generation, fake-switch ingress; SDMA test plan columns S.No / IP block / Test Category / Test Type / Test Name / Description / Method / Pass-Fail / Status / Note [hist:2026-08-25].
- 2026-09-02 (4834ff86): SDMA is not a general-purpose DMA (switch only); egress->switch->ingress loopback sketch with `sdma_hal_send_frame`/`recv_frames` [hist:2026-09-02].
- 2026-09-03 (c575b52c, 65cfe01a): loopback tests with preset `1g_switch_freertos` (release); ran `lb_test_phy_speeds`; analysed `lb_test_fdb_multicast.c` (mcast 01:23:45:67:89:AB to CPU), queue-to-port mapping; one-line descriptions for every enabled test in `tests/loopback_tests/loopback_tests.c`. Mentor asked to add missing tests to the loopback test plan; user listed own TSN tests (stream replication, IOM gate, frame parser) and marked tested/not tested; checked qci.c for IOM [hist:2026-09-03].
- 2026-09-08..09 (82a77c08): loopback test plan short names (fdb_multicast, fdb_capacity, qci_max_sdu, ...) with pass/fail criteria and APIs; VLAN basics (tagged/untagged member, PVID, `cco_vlan_add`), `fp_qinq_doubletag`; "we have moved to freertos"; line-by-line `pktgen_net_send_raw()`, `lwip_get_netif`, `pbuf_alloc`, linkoutput; does HW expose FMDB hit info [hist:2026-09-08].
- Loopback tests themselves are team-authored (sagrawal/madhank; 0 Adarsh commits in `tests/loopback_tests`) [static §1.1].
- Pre-existing bug found: `LOOPTEST_CPU_PORT_NUM` defaults to 4 in `tests/loopback_tests/looptest_helper.c:54` (2026-09-27) [hist:2026-09-27].
- Later test descriptions for loopback plan (switch_qci_sweep_drop, switch_vlan_filtering, ...); loopback test comment wrong: VLAN membership is checked at lookup for hits too (d7409a3d, 09-22..29) [hist:2026-09-22].

## 7. First SDMA functional test in FreeRTOS and trap debugging (2026-08-31..2026-09-02)

- 898b58f4 (08-31): `test_ingress_queue_initialization` in `test_sdma.c`; HAL sequence `sdma_hal_enable_queue_config` -> `sdma_hal_config_queue` -> `sdma_hal_init_queue` (user corrected Claude); mutex is OS (FreeRTOS), `os_atomic`; loop over all queues. Build error: `os_flush_kernel_vmap_range()` has no bare-metal implementation -> moved to FreeRTOS [hist:2026-08-31].
- b1d843f1 (09-01..02): `tests_freertos/src/test_sdma.c` halts after line 59; ILA capture; ends in `freertos_risc_v_trap_handler`; added CSR print function in `test_main.c` called from `portASM.S` before `pxCurrentTCB` use. Loop prints "### TRAP ###" when reading HW write pointer of queue 1; commenting the HW pointer read lets the loop complete 64 queues; same `os_fpga_ioread32` worked on bare-metal branch `feature/test-Eth-SS` [hist:2026-09-01]. Root cause not stated in prompts; consistent with later finding that reading certain SDMA registers jams the register port (SW_READ_PTR/SW_WRITE_PTR write-only) (inference, low confidence) [m:sdma-ingress-queue-must-exceed-8k].
- Later (2026-10-08) `e6b22240` added bare-metal `os_flush_kernel_vmap_range` / `os_invalidate_kernel_vmap_range` to osa_baremetal for the AVV suite [c:e6b22240].

## 8. Shell commands, raw frames, CPU-port index Jira (2026-09-07..2026-09-18)

- 2026-09-07 (76608eea): `NUM_PHY_CONNECTED` vs `NET_N_ETH_PORTS`: FPGA has 2 PHYs; changing `NET_N_ETH_PORTS` breaks the CPU port index (no `CPU_PORT_IDX` macro). Listed all places where port count is used as CPU port index (`cco.c:401 ccod->cpu_port_idx = ccod->num_ports;`, `looptest_get_cpu_port`, Linux cco-api `bridge.c`) for a Jira to the developer; noted `num_ports` and `P_N_PORTS` duplication [hist:2026-09-07].
- 2026-09-17..18 (9a3bfdbe): cco_shell command list, `phy_read` handler (`phy_read 1 0 0x18`); new cco_shell command to send a hardcoded raw frame ("sample frame", padded) to a mini PC with Wireshark (lwIP disabled); HW pointer advanced by 9 but frame not seen and cpu_stats 0; under/oversize frames; flooding default; MAC RX config; MAC_CONF bit 31; `read32 0xac2f14`; `tx_pkt_byte_count` 0xAC4E5C for port 0; 1g_freertos SDMA base addresses [hist:2026-09-17]. Outcome not stated.
- 2026-09-11 (a68c6b26): PR description for a one-commit branch (MCUSDK Jira link added by user) [hist:2026-09-11].

## 9. 2-PHY FPGA adaptation (2026-09-24..2026-10-17)

- cc98a898 / d61a5d0b (09-24..25): 2-PHY FPGA port changes (`P_N_ETH_PORTS`, `static_assert`, CPU port 4/5) [hist:2026-09-24].
- 8d731e9a (09-27..28): 2-PHY adaptation of `1g_switch_freertos`: keep `P_N_ETH_PORTS`, guard PHY/MDIO calls in `cco_mdio.c` and `cco_phy.c`, `ccod->num_ports = P_N_ETH_PORTS`; macros `P_N_FPGA_MDIOS` / `P_N_FPGA_ETH_PORTS` (later `P_N_USED_ETH_PORTS` / `P_N_USED_MDIOS` in `cco_config.h`); PR description; used Claude workflow `two-phy-port-audit-wf` (`~/claude/work-repo/.claude/workflows/two-phy-port-audit.js`: 7 parallel auditors, 3-lens verify, critic, design judge panel) [hist:2026-09-27] [static §4.3].
- Commit `c8736c95` "Limit PHY/MDIO access to 2 PHYs wired on FPGA Board" on `fix/fpga-2eth-bringup` (2026-09-28), merged via PR #49 `feat/integrate-rel-874_3_006` (2026-11-11) [c:c8736c95] [static §1.2].
- `0720274d` (2026-10-17) "define P_N_USED_* and honour UNITY_PRINTF_NO_LOCATION" (P_N_USED_ETH_PORTS, P_N_USED_MDIOS; wired PHY counts; fixes clean-build failure) [c:0720274d].
- Final semantics: `P_N_ETH_PORTS=3` (IP ports) vs `P_N_USED_ETH_PORTS = P_N_BOARD_ETH_PORTS = 2` unless `CCO_CFG_LIMIT_USED_ETH_PORTS=0` (`cco_config.h:1023`); PHY/MDIO/SDMA/network stack should use USED [s:5e6a71a7].
- Port map (723 build): ports 0-2 Ethernet, 3 CAN gateway (p8), 4 = SDMA 0, 5 = SDMA 1 [~/Notes memory d74-switch-doc-sources] [s:bb76c97c]. 722 regmap HTML used `P_N_PORTS=5` [static §3.3].

## 10. diag_test / eth_test middleware and bring-up command (2026-09-29..2026-12-29)

- 2a400d47 (09-29..30): new middleware command set `eth_test`/`diag_test` (`middleware/diag_test/diag.c`, `diag.h`, `phy.c`, `phy.h`), CMake for FreeRTOS build, argument parsing modelled on cco_cli (`libcli.h`), MISRA style, optional args with defaults, `phy_tx` registers. From 2026-09-29: "don't make changes in any code files. Just give me suggestion" [hist:2026-09-29]. bd9c286b: `diag_test_exec` not recognised [hist:2026-09-29].
- 39b884c6, f000330c, 6a5de865 (10-02..05): `diag_handle_bringup` (`middleware/diag_test/bringup.c`): check link twice, send raw frame via `pktgen_net_send_raw` on each Ethernet port; PR; Jira draft per mentor's instructions [hist:2026-10-02].
- Commit `8fee56f6` (2026-10-03) "feat: Add commands for bringup activity - Add command to start phy transmitter engine and send packets out of PHY - Add command to check PHY link and send raw packet out from SDMA" (PR #50 `feat/eth_bringup`, merged 2026-11-03). Uses BIST_CFG1 0x19 / BIST_CFG2 0x1A [c:8fee56f6] [s:621eb77e].
- 2026-11-03: Swapnil asked whether diag_test bringup prints RX statistics and to create a Jira -> `jira-1.md` [hist:2026-11-02].
- 2026-11-05..11 (aec996ef): `feat/integrate-rel-874_3_006` removed an include in `middleware/diag_test/diag.h` [hist:2026-11-05].
- Team later moved middleware into `_tsnss` folders (`1a292342`, 2026-11-10) and added CCO_LOG prints (not Adarsh) [git log].
- Recv rework per Jira MCUSDK-383 (session 5e6a71a7, 2026-12-29, branch `feat/diag-bringup-recv`): `diag_bringup_recv_test_frame()` with `pktgen_net_dump_open/recv/close`, 10 s timeout (`BRINGUP_RX_TIMEOUT_MS 10000`), prints DMAC, SMAC, tag (TPID 0x8100), VID/PCP/DEI, EtherType, first 42 bytes (`BRINGUP_RX_DUMP_BYTES 42`); reads live PVID/AFT via `cco_api_vlan_get_pvid`/`cco_api_vlan_get_aft`; loop over `P_N_USED_ETH_PORTS`; added `diag_bringup_send_test_frames()` (5 x 60 B broadcast, EtherType 0x88B5) called from `diag_handle_bringup()` before recv; final design: no FDB entry, filter broadcast DMAC, partner command `sudo arping -I <partner_ifname> -b -c 5 192.168.1.10`. Commit `95cda0df` "feat: Add support for the recv functionality for diag_test bringup command" (bringup.c +207/-17; transcript cites earlier local hash 8ff4af81); last edits uncommitted; cco_cli-style usage printer `diag_print_cmd_usage()` sits in `stash@{1}` "WIP diag-bringup-recv before switching to feat/avv_switch for benchmark run". Branch OPEN [s:5e6a71a7] [s:a393efbf] [c:95cda0df] [static §1.3].

## 11. Learning the IP and knowledge-base articles (2026-09-10..2026-10-19)

### 11.1 Questions studied (prompts)

- b69368e0 (09-11..14): `halt_q_egress`, `in_flight_hw_read_ptr`, `MSIX_IRQ_EGRESS_0`; ingress IRQ set by HW; simultaneous TX/RX; overflow handling; disable learning; TSN standards (802.1Qbu/802.3br, Qbv, Qav, Qci, CB); `d74_rx_ports_layer` and `d74_tx_mac` registers; FDB hardware table, hash/table id, bank switch; cuckoo (20 iterations) and CAM [hist:2026-09-11].
- 810c606c (09-10..20, 66 prompts): VLAN AFT/membership, PCP; suspected bug in SDMA overflow check with wrap-around (`p_bytes = (hw_offset - sw_offset) & q_len_mask`); read "879-00007 Stream DMA IP User Manual", "874-00028 1G TSN Switch IP User Manual - v1.002.pdf", `d89_stream_dma_register_map_full.html`; `vid_to_fid` in SVL mode = port_mask; learning FIFO behaviour, aging bank select (1 bit) vs FDB bank select (2 bits), flood port mask register, flooding default; aging data bits; dual lookup (SA learn, DA forward) [hist:2026-09-16..20].
- 94931042 (09-21): `cco_hash_rj65` key (custom_bit, cfg, MAC, FID), simple vs full hash; trap-by-VLAN registers unused in driver; trap counters; `cfg_cpu_port`; Stream ID hash registers and mask bits/bytes; `CFG_PCP` (0x40) remap; QinQ/TPID parsing; FDB bank A/B naming; rate_sel ratio (test passed with PHY 1G + GBL 10/100, failed with PHY 100/10) [hist:2026-09-21].
- 4a94c3f1 / d7409a3d / d3ca27cd / cc98a898 (09-22..29, `~/new_release/swp-comcores-rtos`): 723_0_004 drop with RTL (`1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_004`); "from here the user asks Claude to answer from RTL"; `looptest_detect_cpu_port`; 2 SDMAs = 2 CPU ports; full frame flow RX MAC -> MACsec -> FBS -> frame parser -> lookup -> TPU/FC -> CMU -> REU/FMR -> ETS -> FBS TX -> frame modification -> TX MAC; VLAN membership in RTL; `cfg_vlan_txp` PVID; minimal-config switch; TC classification; CRC check stage; CTF reception vs CTF forwarding; `PORT_STATE.disable_forwarding` (offset 0xC, d74_forward_mode_resolution) and port_speed; static vs dynamic FDB entry is software-only; 2 banks x 2 tables + CAM; hash_type 4 bits; v_tag_vld / v_tag_orig_vld tag actions; rehash risk; AFT/vlan_en classification tables; unknown unicast/multicast to CPU; queue index to port/TC mapping (queue 0 -> port 0, queue 8 -> port 0 TC 1; interleaved by port then TC); DV test from a senior "SDMA0 -> switch -> SDMA1" [hist:2026-09-22..29].
- Releases moved to `~/Releases/old_release` and `~/Releases/new_release` (2026-10-05) [hist:2026-10-05].

### 11.2 Documents written

| Document | Date | Content | Evidence |
|---|---|---|---|
| `~/documents/document.md`, `document1.md`, `document2.md` | 2026-09-20 | table terminology + Change Buffer; flooding/multicast/broadcast registers; rehashing and two banks (vlan add/del rehash); VLAN article (frame parser, VLAN table, VLAN flooding, egress VLAN + membership, PVID vs VID). `~/documents` no longer exists at 2026-12-30; content lives on in `~/Notes` and Confluence | [hist:2026-09-20] |
| Confluence organisation of the 3 docs | 2026-09-21 | generic folder name (a9146547) | [hist:2026-09-21] |
| Internal tech talk deck (dd88e6b3) | 2026-09-25 | 10 slides from document.md/document1.md + sdma.md; block flow; SDMA diagram; fill level formula `level = ((SW_write_ptr – HW_read_ptr) << 3) & (queue_size – 1)` | [hist:2026-09-25] |
| `~/Notes/Claude_ref_files/{codebase_map.yaml (328 lines), docs_map.yaml (1514 lines), rtl_map.yaml (733 lines)}` | 2026-09-26/10-05 | AI reference maps of repo (branch_head cf70268), 723_0_004 docs (memory report 2,833,664 bits), 723_0_004 RTL (synth top `c23_1g_tsn_switch_subsystem_wrapper`, fpga part xczu21dr, `d74_axi2ip` bridge) | [static §5] |
| `~/Notes/SDMA.md` (31 KB) | 2026-09-26 (a74367c, dc2b335), 2026-10-19 (a1c20a2) | queue architecture, pointer semantics, descriptor format, registers, empty/full, init sequences, egress/ingress pointer simulations, min queue 4 KB location, "driver should advance sw_read_ptr to hw_write_ptr", TODO HALT_Q_EGRESS recovery; 10-19 added IRQ set/clear conditions + Issue1 (722_003 data written even if Q_READY_INGRESS not set) + Issue2 (single-queue reset causes frame corruption) | [static §5] [hist:2026-09-26] |
| `~/Notes/FDB.md` (36 KB) | 2026-09-26 (007e86c), 10-03 | architecture, entry format/key, static/dynamic, insert/remove, hash selection, learning FIFO, timestamps, aging banks (opposite by design; AGING_DATA write strobe writes zeros), CAM bank-independent, rehash on live CAM, learn0/learn1 layout, aging index formula; 10-03 flooding-to-CPU clarification, port_mask (0x4), driver deletes entries one by one instead of flush, FAQ from knowledge-sharing session (multicast cannot be learnt, static mcast) | [static §5] [hist:2026-10-03] |
| `~/Notes/FMR.md` (20 KB) | 2026-09-27 (9956c79) | S&F vs CTF, FCS, latency, CTF conditions, registers ID 0x00, CONTROL 0x04, CTF_RECEPTION 0x08, PORT_STATE 0x0C, PORT_SPEEDS 0x10+4p, MIRROR_PORT 0x28, MIRROR_RX 0x2C, CTF_FRER 0x34; frame type ft 0/1/2; CPU frames bypass lookup only; manual §3.1.2.8 speed sentence contradicts RTL | [static §5] [static §3.3] |
| `~/Notes/FrameParser.md` (21 KB) | 2026-09-27 (15b84f9), 10-04 | CFG_PCP (0x40), CFG_HASH simple/full, CFG_HASH_SID + MASK_BITS/BYTES, CFG_CPU_PORT (0x88), CFG_VID2FID, trapping (TRAP_ALL, MAC, ...); trap evaluation order removed (7282822) | [static §5] [hist:2026-10-04] |
| `~/Notes/RX_PORT_LAYER.md` | Sep–Oct | Comcores Q&A: RX_PORTS_LAYER reset values (mac_conf mfs 0x5f2, quanta_cycles 0x40), FIFO clear works with RX disabled; rate_sel table and Javier's reply: rate_sel[2:1] line speed (00 1G, 01 100M, 10 10M), rate_sel[0] TX core clock (0 = 125 MHz, 1 = 312.5 MHz), GMII ignores rate_sel; HW_CLOCK_PERIOD_NS answer pending | [static §5] |
| `~/Notes/TPU.md`, `L2 Switch Fundamentals.md` (5753a5f), `document2.md` (VLAN), `FrameFlow.html` | Sep–Oct | policing vs shaping; L2 basics; VLANs in cco874/D74; SVG frame-flow diagram (single-slide HTML, "no blue", 10-09) | [static §5] [hist:2026-10-09] |
| `~/Notes/To_do_things.txt` | Oct | draft Comcores Jira on CTF prerequisites (CONFIG_MODE=1, CTF_ENABLE[tc], CTF_RECEPTION, PORT_STATE, CFG_FC_PCP2TC; does CFG_FC_TC2FT participate) + frame-parser todos | [static §5] |
| `~/Notes` commit 86179c6 | 2026-10-05 | FAQs + issues from knowledge-sharing session | [static §5] |
| `freertos.md` | 2026-10-06 | FreeRTOS basics (648812c1) | [hist:2026-10-06] |
| Confluence "List of things that could only be understood from Comcores RTL (not present in docs & code)" (page 3542188076, edited) | 2026-10-08 | documented "queues interleaved" | [hist:2026-10-07] [s:13205f4a] |

- Confluence pages created later from these notes (ids from kt.md / live API): 3515221421 L2 Switch Fundamentals; 3515221445 FDB Design; 3515646312 VLAN Handling in the cco874 Switch; 3523215739 SDMA; 3539173914 FMR; all in folder 3515646296 "cco874 1G TSN Switch Design Notes" (MSP space) [static §5] [s:597de286] [s:13205f4a]. See 09_communications_jira_confluence.md and 10_deliverables_docs_presentations.md.
- Notes-repo memory: doc style preferences (diagram-led, plain register wording, facts before use, short answers) [static §3.3].

### 11.3 Comcores questions raised in this period (Jira, Sep–Oct)

| Topic | Date | Ticket mapping (from Confluence page 3542942574 sections) |
|---|---|---|
| HALT_Q_EGRESS trigger / no API to detect and clear; ingress overflow discard-or-overwrite, no error register (Jira already raised by others -> added a comment) | 2026-09-16 | CS-3581 s7 "SDMA queue halt/overflow" [hist:2026-09-16] [s:621eb77e] |
| Frame parser QinQ / CFG_QINQ, VLAN tag detection | 2026-09-21 | CS-3585 s3 |
| FDB bank A/B naming (open-ended) | 2026-09-21 | (section not mapped) |
| rate_sel ratio (CFG_ETH_PORTS) + HW_CLOCK_PERIOD_NS | 2026-09-21 | CS-3588 s2 (answered by Javier) |
| VLAN-based trapping registers unused by driver | 2026-09-21 | CS-3584 s6 |
| RX Ports Layer reset values + FIFO clear | Sep | CS-3589 s1 |
| Subport functionality (no RTL mentions) | 2026-10-07..08 | CS-3598 s4 |
| PORT_STATE.disable_forwarding "not from CPU" | 2026-09-22..29 (draft) | later filed 2026-11-16 (CS-3672, see 05/09) |
| CTF enable conditions | Oct | CS-3592 s5 |
| `cco_phy_find_driver` PHY ID mask bug | (date unclear) | CS-3570 s10 |
| HALT egress recovery procedure (code, doxygen, 723 and 722 manuals; bcf2acdd / fbf464d5) | 2026-10-02..08 | used later for SDMA_AVV_008/009 (see 04) |

- Third party (Comcores) answered "everything is in documents, comments, tests or applications" at one point (2026-09-16) [hist:2026-09-16].
- Style rule developed: Jira to Comcores short, observations + direct questions, never reveal RTL access [m:comcores-jira-short-no-internals].

## 12. RGMII / 100 Mb/s bring-up investigation (2026-10-12..2026-11-01) (summary; details in 07)

- 2026-10-12..13 (b03eab92): 100 Mb/s external loopback with 2 PHYs (one not 1G capable), GMII-only interface -> MII not possible (EB-PDS-GbitEthernet PDF) [hist:2026-10-12].
- 2026-10-26 (2ce2457b): test group `release_005`: external PHY-to-PHY loopback at 100M full [hist:2026-10-26].
- Branch `feat/avv_rgmii` (OPEN, never merged, 2026-10-28): `d76d15a0` release GMII RX reset of used ports in `avv_port_init` (874_3_007 `cco_hw_reset()` asserts GMII_RX.CLR on every port and only `cco_link_status` releases it); `992fa861` RGMII_AVV_000 port/PHY register dump + RGMII_AVV_008 PHY internal loopback bisect; `6deb6f3b` `-DAVV_LINK_MBPS=1000/100` and `-DAVV_IFACE_GMII=0/1` options (default RGMII 1G); `b961d3b4` RGMII_AVV_001..007 manual group (link/GBL/FMR check, egress tx / size / long duration, ingress rx / size / burst); `4ec2f132` port to 874_3_007 + 723_0_005 regmaps (6 MACsec instances, P_CF_EN=1; re-register ti_dp83865 in probe table); `a35a571e` btc804 automation update. Co-authored-by Claude Fable 5.1 [static §1.3].
- Root cause (2026-10-30, `~/claude/eth_100m_knowledge_base.md`, `100m_test_matrix.md`): FPGA top `rd_per1_subsys_top_c23.sv` = plain 8-bit SDR GMII, constant 125 MHz gtx_clk, PHY TX_CLK unused. GMII 1G OK both directions; RGMII 100M RX dead (`rx_er = rx_dv`); MII 100M long frames CRC-bad (FRQ 5663/5664: 005 21/24, 020 4412/4800 = 8.1 % lost; ~57 ppm slip). Fix belongs to FPGA team (vkadam1 project), not Comcores, not software [static §4.1] [s:0054ba76].
- 723 ETS/FBS honour TC->frame type; reset 0 = preemptable never transmits while Qbu verify is disabled; `avv_port_init()` writes 0x22222222 to `CFG_ETS_TC2FT` and `CFG_FC_TC2FT` (difference to 722) (df5f2fdc, 2026-10-29) [hist:2026-10-29] [~/claude/05_known_hw_issues.md].
- R-SoC Bumblebee later used RGMII 100M (commit `d47834d7`, 2026-11-03); KT open issue: R-SoC bitfile RGMII 100M RX+TX OK, 1G only RX, 10M only TX [static §6].

## 13. Transition into the AVV suite (2026-10-03..2026-10-08)

- 7961ccf5 (2026-10-03): where to place AVV SDMA tests (ingress/egress init, enable/disable, reset, egress TX, IN_FLIGHT_HW_READ_PTR...). Decision: separate ELF and folder (`tests/avv/sdma`, `tests/avv/switch` proposed) [hist:2026-10-03].
- 648812c1 (2026-10-06): mpu_init/soc init/llp_biu; SDMA RX polling vs APLIC interrupt; decisions of the day: one egress test, minimal SDMA init, folder `tests/avv_tests`, Unity, one ELF for all AVV; first "FreeRTOS without tasks", then final: bare-metal + cco-api; CMake presets; `_start` link error; `cco874_baremetal` lib [hist:2026-10-06].
- Continues in 04_ws_avv_sdma.md (first commits `ba29454a` AVV init and `9b0c67e6` sdma_egress_frame_tx on 2026-10-08).

## 14. Open items from this workstream (as of 2026-12-30)

- `test/reg-audit-723_0_005` (`b5e86ac5`) built, never board-run, never merged [m:reg-audit-723-branch].
- `fix/rom-exec-build-break-and-sram-bug` (`ee19d734`) unmerged [static §1.3].
- `feat/avv_rgmii` (RGMII_AVV_000..008) unmerged; 100M clocking fix owned by FPGA team [static §1.3].
- `feat/diag-bringup-recv`: final edits uncommitted; usage printer in stash; MCUSDK-383 ticket text never fetched by Claude [s:5e6a71a7].
- tests_baremetal failures seen in FRQ runs 1237 (84 tests, 3 fail: `test_mdio_gbl.c:39` read-back 0x796D0000, `test_phy.c:182` GBSR 0x6800, `test_irq_sweep.c:152` 610/619 APLIC IRQs) and 1248 (78 tests, 2 fail: mdio_gbl, irq_sweep 609/619) — not root-caused in sources [s:42991a6a].
- `tests_baremetal` target had pre-existing build errors in `test_phy_bringup.c` (`HW_FPGA_MDIO_BASE_ADDR` undeclared) in late Nov (team file) [s:32545721] [s:8359bddf]; `tests_baremetal_rom` overflows ROM by ~1 KB [s:5e6a71a7].
- Mentor idea (2026-07-31) of a Python HTML-regmap -> expected-value header generator: no evidence it was built [hist:2026-07-31].
- See 14_open_items_handover.md for the consolidated list.
