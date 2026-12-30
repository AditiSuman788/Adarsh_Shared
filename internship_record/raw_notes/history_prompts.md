# history.jsonl prompt record (2026-07-17 .. 2026-12-30)

Source: /home/amalviya/.claude/history.jsonl, 4,614 prompts (sorted by timestamp; local time). Only the text the user typed is in this file. "[Pasted text]" bodies and Claude replies are NOT in the source. Facts below are what the prompts say; the outcomes are given only when a later prompt states them. Secrets: the user pasted Atlassian API tokens in the prompts on 2026-11-02, 2026-12-05 and 2026-12-14. They are not copied here. On 2026-12-18 the user said the token was "already revoked".

Prompt count per week (week start = Monday): 07-13:11, 07-20:64, 07-27:93, 08-03:79, 08-10:35, 08-17:32, 08-24:41, 08-31:73, 09-07:65, 09-14:116, 09-21:309, 09-28:118, 10-05:218, 10-12:366, 10-19:497, 10-26:313, 11-02:350, 11-09:150, 11-16:195, 11-23:336, 11-30:288, 12-07:126, 12-14:283, 12-21:190, 12-28:266.

Context given in prompts: internship period "8 june to 31 dec" (presentation title slide, 2026-11-24); student at MNIT Jaipur (Malaviya National Institute of Technology), roll no. 2023UEE1046 (report, 2026-12-05); company MIPS, a GlobalFoundries company. Machine: WSL Ubuntu-24.04, host BLRHAW11-YhRjqC, repo ~/work. Toolchain ~/tools/riscv-elf/v3.12 (GCC 15.2.0, riscv32-mti-elf).

## 1. WEEK-BY-WEEK TIMELINE

### Week 2026-07-13 (first prompts 07-17) — first contact, SRAM execution
- Sessions 306ebcf0, 4ca95220. Ran /init in ~/work. Problem: tests_baremetal.elf did not run the test_dp83865 tests. File tests_baremetal/test_phy.c, test group phy_dp83865.
- Wanted all tests_baremetal to run from SRAM (sram_mem at 0x10000000). Asked about linker changes and apps/phytest/CMakeLists.txt. Checked build/baremetal-debug/**/tests_baremetal.map for _start / 0x10000000.

### Week 2026-07-20 — bare-metal PHY register read/write via MDIO; trap debugging
- 9746ecf8: asked how to see org API usage (Claude Code admin question).
- 2e1fa2b4 (07-20..21): wants minimal bare-metal code to read/write PHY registers without the phy_dp83865 libraries. Found MDIO base / MDIO control base. Asked about os_fpga_iowrite32() (OS dependent? where defined). Polling with delay, delay_us(10), timeout 10000 for a 25 MHz CPU. New file tests_baremetal/test_phy_reg.c (name and test group chosen with Claude). Asked why C22_MDIO_MDIO_SETUP_BASE_ADDR is unused; uint32_t vs int; "unity_fixtures.h" not found in VS Code.
- 5eb33d99: pointer-arithmetic bug in `volatile uint32_t *reg_addr = C22_MDIO_BASE_ADDR + addr + (MDIO_LANE_STRIDE * lane);`; how to see chat history (claude -r).
- 71fdd29f (07-21..23): compared test_phy_reg.c with Comcores cco_mdio.c (address formulas, macro expansion). Print for MDIO_CONTROL_0 missing; "setup read hangs". Claude proposed reading switch-core IP ID at 0x00ac1000; result "case b". Read integration doc for MDIO bring-up. Learned cco_gbl_init() is needed to enable MDC; asked why reset core / port cco_hw_init(); which parts of cco_init() matter (cco_hw_detect configures SDMA+switch, cco_ptp_init, cco_clock_init). Still no PHY access. On 07-22 used debugger: trap on `lw a3,4(a5)` with a5=0xac7000 (PC 18000248 -> trap vector 18000680). Someone gave code to print CSR mcause/mtval; integrated a trap printer and "store-fault override" into test_phy_reg.c on branch feature/phy-test-cases. Asked about PMP/region config for 0x00ac7000.
- 619dd6ab (07-23): make third_party/drivers/cco874/regmaps/* macros and bsp/profpga_18gb/inc/hw_config.h HW_FPGA_*_BASE_ADDR available to tests_baremetal/test_Eth_SS_reg_read.c.
- fb417e5e (07-24): test_misc.c uses TEST_ASSERT_EQUAL_UINT64; review comment said set UNITY_SUPPORT_64 via CMake (tests/tests_baremetal/src/CMakeLists.txt) instead of editing unity_config.h.
- 5eff0fc0 (07-24..28): "I am new to embedded world"; how to run code from SRAM, PI_VECTOR_ADDR[0]=0x10000000; checked tests_baremetal.map. 07-25: extend tests_baremetal/src/test_sdma.c test(test_sdma_reg_readwrite) for D89_STREAM_DMA_CORE_SW_WRITE_PTR_ADDR, Q_READY_INGRESS_0/1, Q_READY_EGRESS_0/1, MSIX_IRQ_ENABLE_EGRESS_0/1, MSIX_IRQ_ENABLE_INGRESS_0/1. Suspected SW_WRITE_PTR is write-only (doc says RW; read test fails) — checked cco_sdma.c / cco_sdma_hal.c. Learned queue->q_offset, q_index semantics; looked for q_in_use_ingress register (documented RO, not found in code). Asked for VS Code inline integration.

### Week 2026-07-27 — register R/W test suites per switch module (tests_baremetal)
- 5eff0fc0 cont.: why include is "regmaps/d89_stream_dma_core_memmap.h" (CMake include paths). New test_switch.c for d74_switch_core (RO vs default, WO, RW write/readback/restore) -> renamed test_switch_core.c, group switch_core, CMake + test_main updated. Fixed typecast of `(uint32_t *)(HW_FPGA_SWITCH_BASE_ADDR + D74_SWITCH_CORE_CORE_BASE_ADDR)`. SRAM_BASE_ADDR wrong as SDMA write-only test value (pointers are offsets). Queue base must be 128-byte aligned. HW read/write ptrs are RW: moved to RW test, reset then read back.
- 09b4c234 (07-28): branch fix/copilot-pr-review, write README; "API error" from 115 KB diff (context limits).
- c40fb15f (07-28..29): SDMA write-only values from driver: pointer >>3 offset, queue length 8 KB; macros SDMA_QUEUE_BASE_ADDR = SRAM_MEM_BASE_ADDR, SDMA_QUEUE_SIZE_BYTES = 8 KB, ptr macro = 0. Created header of named expected values (e.g. 0x4D444D41 SDMA IP ID; names like sdma_ip_value, *_default_value) for test_sdma.c and switch core. New tests_baremetal/tests_switch_fp_le_wrapper.c (frame parser + lookup engine): table of RO defaults / WO values / RW values from an HTML regmap (`d74_1g_tsn_switch_register_map_full (1).html` in ~/documents); real values requested (e.g. CFG_QINQ 0x20 TPID 0x8100/0x88A8). Documentation table (excel/txt) and README. Frame-parser RAM registers crashed the code -> moved six RAM registers to write-only test (07-29, d2ab097a).
- 6e95f29d (07-29): summaries of branches test/sram-execution-and-linker-validation (6 commits) and feature/test-Eth-SS (10 commits by "adarsh").
- d2ab097a (07-29..09-02, 161 prompts, main register-test session): lookup engine submodules d74_cb_lookup_engine, d74_qci_lookup_engine, d74_fdb_lookup_engine. D74_CB_LOOKUP_ENGINE_EXECUTE test failing; all CB register tests hang the code (commented out). Asked whether parameters_pkg.h is regenerated per FPGA bitfile ("will ask the fpga guy").
- 3b407a27 (07-30, ~/work_temp): unrelated Python Excel task: filter columns FundUCN/Family Name/Analyst/Fund Name/Source/Source Type where source empty; multi-sheet; pivot table via pywin32.
- 07-31: mentor asked to think about a Python script that generates expected-value .h from the HTML regmap. Cleanup: remove "\n" from TEST_PRINTF; generic RO/WO/RW (+RAM, +strobe) macros moved to test_config.h; one-line human-style comments.

### Week 2026-08-03 — TPU/FC wrapper, gate processing, classification, CMU, statistics, ports, ETS
- d2ab097a: d74_tpu_fc_wrapper / d74_traffic_policing_core: config ordering (bit only after valid config), FMI table1 written last after tables 2,3,4, then WSTRB. CFG_SP_TABLE_1 = 0x00040100, CFG_SP_TABLE_2 = 0x00100010 (flow_meter=16=P_N_FMI, list_max=16), CFG_SP_TABLE_3 = 0x00200060 (cycle_max=96, interval_max=32) — RO defaults explained. Added poll timeout. User warned: "it takes mine effort to clean up your code" and "don't directly write into file, first tell me what will you write" (08-05). GCL_OP_CTRL strobe test failed: Expected 0x10000110 Was 0x40000110. Asked absolute addresses of filter statistics, CB and QCI lookup engines.
- b50cb2e7 (08-04): 4 MDIO control regs and lane bits 28..24 vs only 4 ports.
- 962ea58d (08-04): mcause = 0xB0000FFE meaning.
- 08-04: PR README for feature/test-eth-ss (rebased on dev, 14 commits).
- 08-07: gate processing constants rewritten after deletion; d74_frame_classification (use D74_FRAME_CLASSIFICATION_CFG_FC_PCP2TC_SIZE not 5); d74_congestion_management -> test_switch_congestion_management.c/.h. Instruction template: for RO defaults check driver, then third_party/drivers/cco874/regmaps/d74_parameters_pkg.h, then HTML ("in html file it's wrong sometimes").
- 08-09: strobe regs CFG_SRF_TABLE_4 / CFG_SSF_TABLE_2 (write 1,2,3 then strobe, preserve reserved bits with `*reg_addr = (og_value) | (value)`); a module where doc said RW but driver shows all write-only; d74_reu_stream_statistics (13 RO regs, individual calls); ID 0x44464D52; port state RW only; mixed RO/RW bits; MAC_CONF suspected write-only (test RW first, expect 0x0). 08-10: FBS_CFG halt on both; CFG_VLAN_TXP is write-only (driver), HTML wrong.
- 08-11: CBS_IDLE_SLOPE_WR max 0x1FFF (qav.c:37, 1 Gbps), strobe 0x00002100 expect 0x00002000; CBS_IDLE_SLOPE_WR and CBS_DEF_IDLE_SLOPE_WR are RW; TAS_OPER default 0x0000FF00; tas_cfg mixed bits handled by custom test; d74_ets (egress traffic scheduler) all write-only; TS_FIFO_OP wo_strobe; time-of-day trigger regs SET/CAPTURE/INC_STATUS as wo_strobe; GET_ACCESS RO vs 0x0.

### Week 2026-08-10 — wrap-up of register suites
- 08-12: check whether driver reads D74_TRAFFIC_POLICING_CORE_CFG_TPU.

### Week 2026-08-17 — mentor review; first test plans from driver; PHY debug prints
- d2ab097a: macros in test_common.h changed to use os_fpga_ioread32(); print written/readback values (mentor request); print queue index for SDMA HW Write/Read/In-flight ptr lines (mentor comment); TODO "Re-enable CBS register validation once the CBS registers are functional and accessible in hardware/FPGA" in test_switch_egress_traffic_scheduler.c and other commented tests. Asked whether a basic networking (not switching) send/receive test exists; looptest_send_recv() explained.
- 2b919150 (08-18): functional test plans (not driver-implementation-based) from third_party/drivers/cco874/tsn/fmdb.c/h, then frer.c/h, then qci.
- 823c2cda, baf4e9d1 (08-19): test_phy.c build break; UART print mechanism (apps/helloworld/main.c); os_printf from cco_phy.c not printing -> add _write stub in test_main.c.
- ff3000db (08-21): test_phy_baremetal.c (own code) times out where Comcores cco_phy_read() works — compare. Wrote bare-metal "report PHY status" (incl. link partner 10/100/1000), advertisement + restart-autoneg test using adv_all_link_modes, reset test (BMCR 0x8000, wait, poll bit 15, expect 0x1140). "auto-neg done, link established, now tell me a way to send the packets".

### Week 2026-08-24 — SDMA data path understanding, loopback tests
- d2ab097a (08-25): time-of-day regs TOD_PUT_ACCESS_RAM, TOD_REG_CAPTURE_ALL; TODO comment "/* TODO: Documented as RW, currently behaves as WO. Revisit after fix. */"; FDB_LOOKUP_ENGINE_AGING_DATA documented RO but driver reads and writes. Added `static volatile uint32_t *STB_base = (volatile uint32_t*) 0x01000000UL; *STB_base |= (1U<<0);` to every relevant TEST_SETUP.
- 6901bec8, 5c973401, 90cc4254 (08-25..28): SDMA memory read/write test options; traced switch->SDMA RX path (neta_rx_collector, lwip_rx_dispatcher, sw_sdma_rx_cb), TX path (pbuf -> sw_low_level_output -> sdma_hal_send_frame -> SW_WRITE_PTR). tests/loopback_tests/looptest_helper.c; cco_api_fdb_insert(cfg.cpu_port, s_dst_mac, VLAN); loopback tests built only with 1g_switch_freertos app (cco_shell); run single lb_test_stats_port. HW_*_PTR documented RO but driver writes (cco_sdma_hal.c). SDMA test plan with columns S.No/IP block/Test Category/Test Type/Test Name/Description/Method/Pass-Fail/Status/Note. Descriptor generation, fake-switch ingress.

### Week 2026-08-31 — first SDMA functional test (FreeRTOS), trap debugging
- 898b58f4 (08-31): test_ingress_queue_initialization in test_sdma.c; HAL sequence sdma_hal_enable_queue_config -> sdma_hal_config_queue -> sdma_hal_init_queue (user corrected Claude); mutex is OS (FreeRTOS); os_atomic; loop over all queues. Build error: os_flush_kernel_vmap_range() has no bare-metal implementation -> move to FreeRTOS.
- b1d843f1 (09-01..02): tests_freertos/src/test_sdma.c halts after line 59; ILA capture; ends in freertos_risc_v_trap_handler; added CSR print function in test_main.c called from portASM.S before pxCurrentTCB use. Loop prints "### TRAP ###" when reading HW write pointer of queue 1; commenting the hw ptr read lets loop complete 64 queues. Compared with bare-metal branch feature/test-Eth-SS where same os_fpga_ioread32 works.
- 4834ff86 (09-02): SDMA is not a general-purpose DMA (switch only); sketch of egress->switch->ingress loopback with sdma_hal_send_frame/recv_frames.
- d2ab097a (09-02): register test for MDIO + GBL (3 regs, excluding MDIO control/data) -> file test_mdio_gbl.c/h.
- c575b52c, 65cfe01a (09-03): bring up loopback tests with preset 1g_switch_freertos (release), run lb_test_phy_speeds; analysed lb_test_fdb_multicast.c (mcast 01:23:45:67:89:AB to CPU), queue-to-port mapping; one-line test descriptions for every enabled test in tests/loopback_tests/loopback_tests.c. Mentor asked to add missing tests to loopback test plan; user listed own TSN tests (stream replication, IOM gate, frame parser tests) and marked tested/not tested; checked qci.c for IOM.
- 69f4a74d (09-04): new app helloworld_mram needs ELF/preset; implement _write for tests_baremetal so os_printf in cco_phy.c:397 works.

### Week 2026-09-07 — manual PHY tests, CPU-port index bug, VLAN learning
- 76608eea (09-07): new folder tests_mannual (CMake), phy_loopback.c, phy_linkdown.c (file-top config comment); comment "Do not use cco_probe() here, as it resets the PHY and initiates auto-negotiation...". test_common.h to be included per test file, not via test_config.h. NUM_PHY_CONNECTED vs NET_N_ETH_PORTS: FPGA has 2 PHYs; changing NET_N_ETH_PORTS breaks CPU port index (no CPU_PORT_IDX macro). Listed all places where port count is used as CPU port index (cco.c:401 `ccod->cpu_port_idx = ccod->num_ports;`, looptest_get_cpu_port, Linux cco-api bridge.c) for a Jira to developer. Also noted num_ports and P_N_PORTS duplication.
- 3a448cf6 (09-08): os_printf in cco_phy_set_config; ret = -95; tab in TEST_PRINTF; test_phy_custom_speed_no_autoNegotiation placed after test_phy_loopback_autoNegotiation.
- 82a77c08 (09-08..09): loopback test plan short names (fdb_multicast, fdb_capacity, qci_max_sdu...) with pass/fail criteria and APIs; VLAN basics (tagged/untagged member, PVID, cco_vlan_add), fp_qinq_doubletag; "we have moved to freertos"; line-by-line pktgen_net_send_raw(), lwip_get_netif, pbuf_alloc, linkoutput; queue-to-port config; does HW expose FMDB hit info.
- 810c606c starts 09-10 (66 prompts, to 09-20).

### Week 2026-09-14 — SDMA registers and Comcores Jira questions; shell raw frame
- b69368e0 (09-11..14): halt_q_egress and in_flight_hw_read_ptr; MSIX_IRQ_EGRESS_0; ingress IRQ set by HW?; simultaneous TX/RX; overflow handling; disable learning; TSN standards (802.1Qbu/802.3br, Qbv, Qav, Qci, CB); d74_rx_ports_layer and d74_tx_mac registers; frame parser needed?; FDB hardware table, hash/table id, bank switch; cuckoo (20 iterations) and CAM.
- a68c6b26 (09-11): PR description for one-commit branch (MCUSDK Jira link added by user).
- 09-16: Claude Code settings.json malformed (sessions 29e912b0, e0744e83, 5f8f8f83).
- 810c606c (09-16): VLAN AFT/membership questions; PCP; bug suspicion in SDMA overflow check with wrap-around (p_bytes = (hw_offset - sw_offset) & q_len_mask). Drafted Comcores Jira: (1) HALT_Q_EGRESS trigger conditions / no API to detect and clear; (2) ingress overflow: discard or overwrite, no error register. Read "879-00007 Stream DMA IP User Manual" PDF, "874-00028 1G TSN Switch IP User Manual - v1.002.pdf", d89_stream_dma_register_map_full.html. Jira already raised by others so added a comment. Third party said "everything is in documents, comments, tests or applications"; checked ingress interrupt generation. vid_to_fid in SVL mode = port_mask.
- 09-17: aging data bits; dual lookup (SMAC learn, DMAC forward).
- 9a3bfdbe (09-17..18): cco_shell command list, phy_read handler (phy_read 1 0 0x18); new cco_shell command to send a hardcoded raw frame ("sample frame" padded) to a mini PC with Wireshark (lwIP disabled); HW ptr advances by 9 but frame not seen and cpu_stats 0; under/oversize frames; flooding default; MAC RX config; MAC_CONF bit 31; read32 0xac2f14; tx_pkt_byte_count AC4E5C for port 0; 1g_freertos SDMA base addresses.

### Week 2026-09-21 — knowledge-base documents; new release 723_0_004 RTL; first Comcores questions
- 810c606c (09-20): learning FIFO behaviour, aging bank select (1 bit) vs FDB bank select (2 bits), flood port mask register, flooding default; wrote articles: table terminology + Change Buffer; flooding/multicast/broadcast registers; rehashing and two banks (vlan add/del rehash); VLAN article (frame parser, VLAN table, VLAN flooding, egress VLAN + membership, PVID vs VID). Docs ~/documents/document.md, document1.md, document2.md.
- a9146547 (09-21): Confluence organisation of the 3 docs; generic folder name.
- 94931042 (09-21): cco_hash_rj65 key (custom_bit, cfg, MAC, FID), simple vs full hash; trap-by-VLAN registers unused in driver -> Jira question; trap counters; cfg_cpu_port; Stream ID hash registers and mask bits/bytes; CFG_PCP (0x40) remap; QinQ/TPID parsing questions -> Jira text "Frame Parser logic ... CFG_QINQ"; FDB bank A/B naming question (open-ended Jira); Jira on rate_sel ratio (test passed with PHY 1G + GBL 10/100, failed with PHY 100/10).
- 4a94c3f1 (09-22, ~/new_release/swp-comcores-rtos): looptest_detect_cpu_port; 2 SDMAs = 2 CPU ports (ports 3 eth? clarified: ports 0-2 eth, 3? and 4,5 CPU); folder 1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_004 (docs + RTL). From here the user asks Claude to answer from RTL.
- d3ca27cd: old-release register discrepancies vs new release RTL; FRAME_PARSER_CFG_VLAN read used to halt; compare with ~/old_release/1G_TSN_SWITCH_SUBSYSTEM_SRC_722_0_003.
- d7409a3d (09-22..29, 105 prompts): full frame flow RX MAC -> MACsec -> FBS -> frame parser -> lookup -> TPU/FC -> CMU -> REU/FMR -> ETS -> FBS TX -> frame modification -> TX MAC; VLAN membership in RTL; cfg_vlan_txp PVID; minimal-config switch; TC classification; CRC check stage; CTF reception vs CTF forwarding; PORT_STATE.disable_forwarding (offset 0xC, d74_forward_mode_resolution) and port_speed; drafted Jira on disable_forwarding "not from CPU". SDMA test plan from HW view; zero-length/oversize frames; test descriptions for loopback plan (switch_qci_sweep_drop, switch_vlan_filtering...); static vs dynamic FDB entry is software-only; VLAN membership checked at lookup for hits too (loopback test comment wrong); 2 banks x 2 tables + CAM; hash_type 4 bits; v_tag_vld / v_tag_orig_vld tag actions.
- cc98a898 (09-24..25): rehash risk; AFT/vlan_en classification tables from RTL; 2-PHY FPGA port changes (P_N_ETH_PORTS, static_assert, CPU port 4/5).
- dd88e6b3 (09-25, ~/documents): internal tech-talk presentation from document.md/document1.md + sdma.md (10 slides, block flow, SDMA diagram); fill-level formula `level = ((SW_write_ptr – HW_read_ptr) << 3) & (queue_size – 1)`.
- 09-25: GMII wiring but 100 Mbps: MII mode_sel in CFG_ETH_PORTS; did not work with GMII bitfile.
- 68c0ab0a + 4097f3c8 (09-26..10-03, ~/Notes): Claude_ref_files YAML index of RTL/manual/regmap/code; SDMA.md proofread (TODO HALT_Q_EGRESS recovery, pointer meanings, egress/ingress pointer simulations, min queue 4 KB location, RTL check that frame at SW_READ_PTR is free, "driver should advance sw_read_ptr to hw_write_ptr"); FDB.md (CAM bank-independent, rehash on live CAM, learn0/learn1 layout, aging index formula, aging banks opposite by design, AGING_DATA write strobe writes zeros); vid2fid table; CB/QCI engines purpose; frame parser doc (cfg_pcp, cfg_hash simple/complex); FMR doc (CTF vs S&F, TC, frame type ft 0/1/2, port_speed, CTF conditions list, CPU frames bypass lookup only); simple-hash learning collisions.
- 8d731e9a (09-27..28): 2-PHY FPGA adaptation of 1g_switch_freertos: keep P_N_ETH_PORTS, guard PHY/MDIO calls in cco_mdio.c and cco_phy.c, `ccod->num_ports = P_N_ETH_PORTS`; macros P_N_FPGA_MDIOS / P_N_FPGA_ETH_PORTS (later P_N_USED_ETH_PORTS / P_N_USED_MDIOS in cco_config.h); pre-existing bug LOOPTEST_CPU_PORT_NUM defaults to 4 in tests/loopback_tests/looptest_helper.c:54; PR description. Used a Claude "Workflow" (two-phy-port-audit-wf).

### Week 2026-09-28 — diag_test shell; AVV test location decision
- 3b31d7c5: function prototypes in 1g_switch_freertos.c; release vs debug preset.
- d7409a3d (09-29): unknown unicast/multicast to CPU; how RTL identifies mcast/bcast; DV test from senior "SDMA0 -> switch -> SDMA1"; queue index to port/TC mapping (queue 0 -> port 0, queue 8 -> port 0 TC 1; queues interleaved by port then TC).
- 2a400d47 (09-29..30): new middleware command set eth_test/diag_test (middleware/diag_test/diag.c, diag.h, phy.c, phy.h), CMake for FreeRTOS build, arg parsing modelled on cco_cli (libcli.h), MISRA style, optional args with defaults, phy_tx registers. From 09-29: "don't make changes in any code files. Just give me suggestion".
- bd9c286b: diag_test_exec not recognised.

### Week 2026-10-05 (incl. 10-02..10-04) — bringup command; tests/avv_tests created; first SDMA AVV egress
- bcf2acdd / fbf464d5: HALT egress recovery procedure in code, doxygen, 723 and 722 manuals.
- 39b884c6, f000330c, 6a5de865 (10-02..05): diag_handle_bringup (middleware/diag_test/bringup.c): check link twice, send raw frame via pktgen_net_send_raw on each eth port; PR; Jira draft following mentor's instructions.
- 68c0ab0a (10-03): FDB doc: flooding to CPU clarification; port_mask register (0x4) coverage; driver deletes entries one by one instead of flush; FAQ section from knowledge-sharing session (multicast cannot be learnt, static mcast, why multicast).
- 7961ccf5 (10-03): where to place AVV SDMA tests (list of 5+ tests: ingress/egress init, enable/disable, reset, egress TX, IN_FLIGHT_HW_READ_PTR...). Decision: separate ELF and folder tests/avv/sdma, tests/avv/switch.
- 03f06ac3 (10-04): cfg_pcp (0x40), cfg_cpu_port (0x88) to md doc; stream parameter table, 802.1Q terms, max_stream_filter_instances 256 / gate instances 4, Admin/OperControlListLength.
- d4ac3f73 (10-05): check list in "MSP-MIPS _--_ Comcores SW team weekly syncup (12-08-2026)" PDF of register doc discrepancies against 004 HTML; FRAME_PARSER_CFG_VLAN RW?
- 36fae34b, 815a71dc (10-05): flood vector design (~port_mask, bcast/mcast to CPU, then VLAN); CPU got frames in old release without static entry; absolute addresses (SDMA base 0xac0000, rx_ucast_pkt_count for port 4). Releases moved to ~/Releases (old_release, new_release).
- 648812c1 (10-06): mpu_init/soc init/llp_biu; FreeRTOS basics -> freertos.md; SDMA RX polling vs APLIC interrupt; tasks design; decisions of the day: one egress test, minimal SDMA init, folder tests/avv_tests, Unity, one ELF for all AVV; first "FreeRTOS without tasks", then final: bare-metal + cco-api. CMake presets; `_start` link error; cco874_baremetal lib.
- a5c5391c (10-07..08, 79 prompts): avv_init()/avv_deinit in avv_eth_common.c (minimal SDMA init, later all IPs); FIELD_PREP macros; avv_sdma.c first test sending one frame; os_udelay; pointers not advancing; list of config needed before egress (PHY, GBL, TX/RX MAC... from RTL); cco_init usable bare-metal; avv_switch_bringup_cfg flooding enable; AXI reset vs core reset; avv_port_init, GBL config, mdio_init/enable, PHY probe, link status (test_phy_port macro, cco_phy_get_status_as_str); avv_init once before first test (g_avv_ccod); 3 s link wait; static aligned buffer vs os_dma_alloc_coherent; queue 8 = port 0 TC 1 needs PCP remap; sdma_hal_send_frame iov explanation; documented "queues interleaved" on Confluence page "List of things that could only be understood from Comcores RTL (not present in docs & code)"; Jira questions on subport (no RTL mentions).
- 47b9a802: PTP and clock init needed; set in avv common.
- 84dfe602: tx_pkt_byte_count absolute address CPU port 4 (switch base 0xac1000).
- bf455b91 (~/Releases/new_release): PCP remap with vlan.en=0; two PCP2TC (frame classification and ETS); q_end uint8_t*; iov.
- bafc58f5 (10-09, ~/Notes): single-slide HTML frame-flow diagram (no blue); RX MAC purpose.
- 8fd51ec0: why rehash, vlan add/del rehash.
- f50a0d62 (10-09): trap at `lhu a5,0(s3)` PC 60000ea6; queue 5 config; SDMA-to-SDMA frame not received; HW_WR=0x11 after two frames.
- b63fae4b, df2e962d (10-09..10): build errors; interrupts after changing AVV_HW_SDMA_RX_Q_LEN / AVV_CFG_SDMA_DMA_BUF_SIZE ((1<<7) vs (1<<14) * P_N_USED_ETH_PORTS * 2 * P_N_TCS) — "I figured it out by myself"; 60-byte frame allowed; test sdma_egress_queue_wraparound (6 x 1.5 KB frames in 8 KB queue, ALIGN(8+1522,8)=1536, check HW_RD_PTR wrap e.g. 0x1E90 -> 0x490); Wireshark "Bogus IPv4" -> use ethertype 0x88b5 test frames; 4-byte alignment; max-MTU TX time.
- 4a4a7286 (10-10): TEST_ASSERT stops test; btc804 UART ttyUSB layout; plan PC automation: board runs shell-like listener, Linux PC sends test name over UART, PC counts captured frames and returns count.

### Week 2026-10-12 — SDMA ingress AVV tests, recv bug, PC automation, test plan sheet
- b03eab92 (10-12..13): 100 Mbps external loopback with 2 PHYs (one not 1G capable), GMII-only interface -> MII not possible (EB-PDS-GbitEthernet PDF); RGMII 100?; flooding disabled but frames still seen; vlan.en/AFT; subport; hashtype; sdma_hal_recv_frames context and dump callback in avv_sdma_ingress.c; RX via nping (--ether-type 0x0842 to 00:11:22:33:44:55); ingress overflow condition from RTL; queue size alignment. FOUND: MSIX ingress IRQ bit not clearing; driver sdma_hal_recv_frame sets SW_READ_PTR to start of descriptor of processed frame instead of end of frame -> wrote own simple avv_sdma_recv_frame (sw_ptr = end of processed frame). Drop-path test on queue 1.
- c85e9176: VNC to mipsbtc805.mipstec.com:1 failing.
- fb6e9314 (10-12..14): commit messages; D74_FRAME_PARSER_CFG_CPU_PORT_BASE_ADDR include; UART control for tests (egress_frame_tx did not need it — "rhetorical question and you failed"); AFT macros (untagged only, tagged only, admit all) and TPID macro; egress tag with CFG_VLAN_TXP V_TAGGED/TAG_PRI; sdma_ingress_disabled_queue test (re-enable without reset); sdma_ingress_correct_descriptor (frame_len_1 == frame_len_2, per TC on port 1); RX callback context (smac, dmac, tpid, pcp, dei, vid, first payload word).
- 206c622d (10-13, ~/Notes): senior's test "send on SDMA0 queue 0 reaches SDMA1" — user wanted strong evidence to prove it wrong; AVV code cleanup plan (common init from main, common helpers in common.c, macros like TEST_PORT=1 in eth_common.h, regmap includes in .h); use time_init, os_fpga_ioread/write32 instead of cco_mgmt_write; egress tests reviewed one by one with name + description at top: sdma_egress_frame_tx, sdma_egress_frame_size_variation, sdma_self_port_loopback, sdma_egress_queue_wraparound, sdma_egress_disabled_queue, sdma_halt_q_egress_fault, sdma_halt_q_egress_fault_recovery, sdma_cpu_port_misconfiguration_drop.
- 9cd804c4 (10-14..15, 71 prompts): AVV_FDB_TEST_MAC 0x001122334455ULL, simple hash = MAC LSB & ((1<<P_N_FDB_HASHSIZE)-1); avv_sdma_recv_frame minimal rewrite; sdma_ingress_interrupt_generation, sdma_ingress_queue_wraparound, sdma_ingress_frame_size_variation (AVV_SDMA_MIN/TYPICAL/MAX_FRAME_LEN), sdma_ingress_queue_exhaustion (+ split sdma_ingress_queue_recovery); send_frame.py on PC; all frames on queue 1 (PCP2TC reset value); Wireshark shows PCP 3 for PCP 7 frames (vlan_default_pcp = 0xE = pcp<<1|DEI); bitfile scp from btc804 /home/nalex/work_share/SDK_proFPGA-KingV/bitfile/rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release; standard TEST_FAIL()+TEST_ABORT(); "%d not %u", "%x only". Disabled ingress queue: HW ptr still advances after re-enable (frame parked) -> RTL check in old_release. Switch core addresses differ old vs new release.
- 2a2b6d09 (10-15): TEST_PRINTF %02x not supported -> UnityPrintNumberHex(…,2).
- a08bc3f3 (10-16, 66 prompts): UNITY_PRINTF_NO_LOCATION idea; first "skill": TEST_PRINTF on one line; per-TC ingress tests with mask macro; AVV_FDB_TEST_MAC_BYTES; 16 KB queues; Python automation in ~/automation_scripts (test IDs 015 sdma_ingress_interrupt_generation, 016...), avv_auto_ingress_send_frames(count,size,tc) pulled from a colleague; SDMA_AVV_016_sdma_ingress_frame_rx fail Expected 0x41 Was 0x40 (pointer prediction); SDMA_AVV_017 exhaustion 50 s; drop threshold 8192 with 16384 queue (left_bytes=7216); first-frame-all-zeros RCA started (uncached memory).
- 40a7fd90: logical sequence for switch_fdb_insert_table_bank_a/_bank_b/_insert_cam.
- cbf7ccbf + 49537e8a (10-16..17): sdma_hal_reset_queue does not zero pointers; variable names max_frame_size_aligned/frames_to_threshold; wraparound batched; avv_sdma_rx_wr_ptr_after_frames() pointer prediction (HW ptr points to last byte written, off by one after wrap); RCA "aligner story": first frame after reset gets header overwritten (shared pile / static block). Documented in ~/Notes/SDMA.md: (1) disabled ingress queue still writes frames in 722_003 (fixed 723_004), (2) aligner story. Recv optimisation: advance SW ptr after N bytes/frames (1 KB or 20 frames); 200 x 512 B test.
- ba78192b (10-17, ~/test_plans): Excel BB_SDK_AVV: new sheet for SDMA test cases from RD_NW_SDK_AVV_Plan, IDs AVV_SDMA_000.., hardware tests only, Setup/Test Flow/Validation Criteria from code.
- 8083aaaf (10-18): avv_fdb.c tests: switch_fdb_insert_table_bank_a (fdb_base_mac 02:00:00:00:00:00), bank_b, cam, switch_fdb_capacity_limit (512+4 frames, fdb_entry_hit[] array, AVV_FDB_TABLE_ENTRIES/CAM_ENTRIES/TOTAL_ENTRIES=516), switch_fdb_entry_remove_table, switch_fdb_entry_remove_cam.
- 64777f15 starts 10-18 (to 11-13): IRQ clears when SW_READ_PTR == HW_WRITE_PTR; 1g_switch app shadow copy; sdma_hal_recv never sets equal.

### Week 2026-10-19 (497 prompts, busiest) — FDB/learning/trap AVV, bugs found, test plan sheets
- 36a1ef5d: correct IRQ set/clear text.
- 64777f15: automation handler for all FDB tests (DMAC increments from avv_fdb_base_mac); fdb_002 (bank B) fails: Expected Not-Equal; RTL check: simple hash same for table0/1; CAM bit overrides table field; FOUND (HW+RTL): 722 lookup always reads bank 0 (BANK_B ignored for lookup), capacity test passes for both because insert...; flush CAM entries in teardown (FLUSH does not clear CAM); P_N_USED_* in cco_config.h; tests switch_fdb_cam_persist_bank_switch, switch_fdb_cam_survives_flush; helpers avv_fdb_flush, avv_fdb_rx_frames, avv_fdb_select_bank, avv_fdb_rx_dropped; IDs SWITCH_AVV_004..012 (switch_fdb_exact_match_same_hash), UART command "switch_xxx" not "fdb_xxx"; learning tests switch_learning_fifo_new_source_mac, _field_extraction, _fifo_full (16 entries), _mac_move_update, _duplicate_source_mac, _ordering; learn FIFO read into struct; avv_fdb_recv_cb; avv_print_mac(); statistics registers explained (ingress/egress/queue), avv_stats_read, stats asserts for egress tests; stats failing ("bug in hardware?"), avv_stats_clear_err.
- 7a12723f (10-19..11-23, surviving transcript): RD_NW_SDK_AVV_Plan -> BB_AVV_NW sheets (SDMA, switch FDB Management, learning); naming convention SWITCH_AVV_xxx; trap test descriptions; Python script terminating; command `sudo -b env AVV_ETH_IFACE=enp44s0 setsid bash ~/work/automation/test_automation.sh /dev/ttyUSB1`. vid2fid ignored with simple hash. FMR init function. Trap tests (new file avv_trap.c): ethertype (IPv4 0x0800, IPv6 0x86DD, 802.1Q 0x8100, ARP 0x0806; later PTP 0x88F7, LLDP 0x88CC as miss), MAC (AVV_TRAP_MAC_1/2_BYTES 0A:11:22:33:44:55..), LLC, VLAN, rule capacity / miss forwarding / trap_all_per_port / rule_remove; FDB entry to port 0 in setup so CPU sees frames only by trap; alternating failure of SWITCH_AVV_019 across reruns; 10-22 "hey idiot ... dst port zero, not port mask zero"; trap remove tests SWITCH_AVV_028..031; frame 5 (UDP broadcast from PC) reached CPU; restrict enp44s0 to scapy traffic.
- a984b600 (10-21..22): trap by VLAN and TPID; tagged-only frames from PC; FOUND (RTL): LLC rule 2 configurable but never traps (722 and 723); own static trap insert/remove functions; untagged trap tests switch_trap_untagged_aft_untagged_only / _aft_admit_all / _vlan_disabled_aft_untagged_only / _vlan_disabled_aft_admit_all; "i want you to control the fpga, but how?" (FRQ run queue, port-forward).
- 4815de81: 156-line paste RCA vs old_release RTL.
- 56e2ad90 (10-23..11-06, 182 prompts): BB_AVV_NW final sheet vs RD_NW_SDK_AVV_Plan rough; Jira draft "how many LLC trap rules" (0xAA/0xAA and 0x42/0x42, only first traps; moving 0x42 to FRAME_PARSER_CFG_TRAP_LLC_1 works); RTL trap model; tests/tests_avv/docs/trap_debugging.md tables (trap priority, AFT rules, offsets; "Rules are global"); FOUND: ethertype+VLAN trap masks ORed in FMR ("OR bug"); PC VLAN_VID=1, vid2fid[1]=1, AVV_FDB_FID; avv_fdb_prepare_entry(mac, fid, port_mask) + avv_fdb_execute in eth_common; avv_fdb_config/avv_fdb_init (vid2fid, simple hash); new test SDMA_AVV_022_sdma_cpu_port_unmarked_fdb_forwarding; tagged SDMA frame header (0x8100 VID AVV_FDB_VID, ethertype 0x88b5); trap tests re-verified test by test (020, 024, 019, 023, 022, 026, 021, 025, 029, 030, 031); port_cfg snapshot/restore.
- 5d28df63 (10-23..25, 139 prompts): known-issues doc tests/tests_avv/docs/ (avv_known_issues): SDMA ingress disable not functioning (not-ready queue parks frame, re-delivers on re-enable), SDMA 8 KB free buffer minimum for ingress, FDB BANK_B lookup not honoured; note that tests ran on 722 and 723 comparison is AI-only. Trap ctx array g_avv_trap_frames (type, dmac, ethertype, vid, dsap/ssap, tagged, tpid, received); egress VLAN processing off for trap tests; trap priority test switch_trap_multiple_rule_match; AVV_TEST_PORT_1 (=1) / AVV_TEST_PORT_2 (=0) macros; dual-port PC capture idea; VLAN_CONTROL_1/2 registers; new file avv_vlan.c: switch_vlan_accept_tagged_tagged_only, _drop_untagged_tagged_only, _drop_tagged_untagged_only, _accept_untagged_untagged_only (PVID assigned), _accept_tagged_admit_all, _accept_untagged_admit_all, tagged unaffected by vlan_en, switch_vlan_untagged_assigned_port_defaults (PVID 200, PCP 1, DEI 1), switch_vlan_add_entry/remove_entry/flush_table (4095 VIDs, g_avv_vlan_vid_seen[]), priority-tagged tests (IDs 45, 46), egress tagging tests up to SWITCH_AVV_059 (prio-tagged forces VID 0, native VID stripped, inserts PVID, VLAN-disabled bypass, untagged strips tag), avv_vlan_egress_tagging_set(); avv_auto_ingress_send_vlan_frames(frames,size,vid); timeout 5 s macro; RD_NW_SDK_AVV_Plan checkboxes cols D/E; commit "test: Add test case for ..." list, git commit --amend.
- f7d43e6e (10-24): btc804 vs btc805 scripts (Python 3.6 vs 3.10; only tty and NIC differ) in ~/work/tests/tests_avv/script.
- d82d6768 (10-25): Jira for ethertype rule remove (FDB lookup consulted when ethertype trap hits on tagged frame?); Comcores portal Markdown comments; egress VLAN action table ("recipe tag", tagged+priority) in trap_debugging.md.

### Week 2026-10-26 — 723_0_005 bitfile, Claude runs FPGA, register re-audit, RGMII 100M
- 2ce2457b (10-26): branches feat/avv_sdma vs feat/integrate-rel-874_3_007; test group release_005: external PHY-to-PHY loopback at 100M full.
- 76c8d6d8 (10-26, 45 prompts): new bitfile btc804:/home/nalex/work_share/SDK_proFPGA-KingV/bitfile/rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release/ProFpga_top.bit = release 1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005 (regmap doc/c23_subsystem_register_map.html). Branch fix_test_baremetal/integrate-rel-874_3_007 (from teammate's integration). Build: `cmake --preset tests_baremetal -DTOOLCHAIN_DIR=$TOOLCHAIN_DIR && cmake --build build/tests_baremetal --target tests_baremetal_sram --parallel`. Claude given SSH to amalviya@mipsbtc804.mipstec.com, /home/nalex/work_share/profpgascripts, lock ./fpga_lock/fpga_ctl acquire, Vivado TCL (POR, warm reset, load address, enable hart), minicom; strict read-only rule. SRAM 0x10000000 1M, vectable = ORIGIN>>2. Speed: FRQ preloads in <1 s; use ~/claude/run_tests.tcl and ~/claude/uart2_run.log on btc804. Good-practice rules (ask before programming bitfile, always lock, never force-release, close only own UART session) -> made an AI skill. Fixes: memory map changes, switch core reset for 4 vs 3 GMII ports, deprecated offset; don't edit autogenerated P_CF_EN; remove macsec/time changes; TAS_OPER_EXPECTED 0x0; PHY port 0 not connected; run baremetal + helloworld (MRAM/SRAM); results md in automation_scripts.
- 3c5f1883 (10-26..27): macro consolidation (AVV_TEST_MAC in eth_common.h, AVV_FDB_BASE_MAC and LEARN_BASE_MAC in fdb.h, trap/vlan own macros); SDMA AVV Jira; rebase feat/avv_sdma on dev conflicts; PR title/description for SDMA AVV suite (note SDMA_AVV_016_sdma_ingress_disabled_queue failing, expected to pass on 723_0_005); Excel update.
- 502b845b (10-27): egress tests failed after DMAC change (UART not connected); long-duration RX test (200 frames per size, queue 9, request_no bug in Python).
- bf22a2c6 (10-27..28): re-audit tests_baremetal register R/W against 723_0_005 HTML (RO/WO/RW per doc), result tables vs 722 issues list; Claude ran on FPGA (user complaints on time; kill own vivado sessions; "why didn't you ask me for programming?"); moved tests into RO/RW blocks; md doc for SDMA_AVV_022 vs senior's DV test (SDMA0->SDMA1 fabric loopback; 722 has one SDMA); replace os_fpga_ioread32/iowrite32 with avv_ioread32/avv_iowrite32 in tests_avv.
- ee4c2560 (10-27): Jira on 874_3_007: ID/version registers zeroed; delivered regmap headers base addresses differ from documentation (c22_mdio 0x2b9c vs 0x342c, c2x_gbl 0x2bbc vs 0x344c, d74_tx_mac 0x2b90 vs 0x3420); reference commit 70cea32e36977f625a2a33c2368a59ed1b10d303; merged into one ticket.
- 7336d175 (10-28): RGMII 100M now possible; branch from feat/avv_switch onto feat/integrate-rel-874_0_007; RGMII test group; no frames on Wireshark even at 1G.
- df5f2fdc (10-29..11-01, 101 prompts, renamed "Code intergation for new rtl"): PHYID read error lane 1 (proFPGA cfg eth_phy1/eth_phy2 straps RGMII_SEL0/1, PHY_ADDR); frames not sent while 1g_freertos works; FOUND: 723 ETS/FBS honour TC->frame type, reset 0 = preemptable, never transmits while Qbu verify disabled (difference to 722); queue statistics; PR description for second Comcores memory-map update; RGMII 100 Mbps: egress ok, ingress not; Claude allowed 2 h with FRQ skill; MII 100 egress frames corrupted; clocking explanation (xMII converter, who drives TX clock; FPGA wrapper does not use PHY gmii_0_tx_clk — fix belongs in FPGA wrapper); FPGA team (vedant / vkadam1 project /home/vkadam1/revan_projects/revan_base_system/CL5121007_raven_rd_vu19p/raven_1corvi_1c4vc_25MHz_1x1_vu19p/raven_1c4vc.xpr) vs Comcores; test matrix of cfg/GBL/FMR settings; "vedant had the minicom lock".
- 283afe56 (10-30): knowledge base ~/claude (RTL releases, PHY datasheet, scripts, cfg, codebase).
- af5a6e45 (10-30, ~/claude): fpga_run.md vs skill; FRQ preferred.
- 37fa0708 (10-30..11-01): run scripts in /srv/nfs (venv); btc804 script on btc805.

### Week 2026-11-02 — Confluence, bug table, frame-corruption repro, Bumblebee/R-SoC, dual-port automation
- f4cc56d2 (11-02): middleware commands tasks; update ~/test_plans/BB_SDK_AVV from FRQ runs 5724 and 5712 (btc804:8000) — read logs only; "main" = BB_SDK_AVV, "sample" = RD_NW_SDK_AVV_Plan; unique IDs FDB management..FMR.
- e0b6e0cc (11-02..04, 81 prompts): merged skills .claude2 -> .claude; Confluence read/write skill (email then amalviya@mips.com); page "AVV Findings Facts and Issues Identified During Testing 722_0_003 Release" (id 3571122483): LLC trap issue text, release 723_0_005; bug table (Bug summary / Found in RTL / Expected fix / Status with Comcores; "fixed in new rtl (005) and verified tested", "Bug confirmed by comcores... next release"); issue SWITCH_AVV_064_switch_trap_llc_tagged as IP limitation ("in automotive generally tagged llc frames are not sent"); write-ups for sdma_ingress_queue_reset_frame_corruption (300 frames x 512 B; descriptor length correct but frame content lost) and ethertype/VLAN priority bug; ~/jira_comcores.md; replies to Comcores (Christopher) on read-only registers and trap tests; Teams reply about unity.c change vs TEST_PRINTF override; Jira for diag_test bringup RX statistics (Swapnil's request) -> jira-1.md; Comcores portal Jira list; page "Comcores Jira Responses Clarifications" (id 3542942574) TOC top-level only.
- 6a195b71: rebase feat-avv/integrate-rel-874_0_007 on feat/avv_switch.
- 47b066f4: link at 10 Mbps.
- 1ffdbcc7 (11-02..17, 132 prompts): FPGA reprogram resets SDMA/aligner; switch core resets; repro test for ingress corruption after queue reset (500/1000 frames, ctx_debug, global sequence counter) -> SDMA_AVV_997; bug test IDs counted backwards from 999 (SWITCH_AVV_999_switch_trap_llc_tagged, SWITCH_AVV_998_switch_trap_ethertype_vlan_priority_bug, SDMA_AVV_997_sdma_ingress_queue_reset_frame_corruption); duplicate block in aligner FIFO explanation (512 B = 4 blocks, 1518 B = 12 blocks, 128 blocks; 11-12 rounds vs 32); moved .claude out of repo to ~/claude; cherry-pick from feat-avv branch commit cbcb80a3…; switch_trap_llc_tagged test; merge conflict accept current vs rsoc branch (timing .h); new R-SoC "bumblebee": bb_soc_init needed, UART 9600 baud in .sh/.py, only RGMII 100M works, `-Wl,--defsym=__sram_length=512K` for bumblebee, BB_SOC_SRAM0_CACHEABLE=0; PC dropped frames (ip -s link stats); FRQ runs 5937, 5951, 6044, 6045, 6055; SDMA holds one frame -> caching; port-0 test on btc805; Python port-aware protocol; 11-05 port 0 replaced in many tests (AVV_TEST_PORT_2), halt recovery procedure from Comcores (detect, stop producing, wait in_flight == sw_write, guard, ...) applied to SDMA_AVV_009; AVV_PRINT_HDR macro; ingress IRQ clear needs HW_WRITE_PTR==SW_READ_PTR (005 RTL); SDMA_AVV_996_sdma_ingress_irq_delivery (APLIC, ISR calls callback; level vs edge); queue statistics 48, ingress 40; mentor PR on feat/integrate-rel-874_3_006 tests 24 of 96 counter registers.
- ea73af22 (11-02): Claude ran 3 bug tests without FRQ in 3 min.
- 56e2ad90 (11-03..06): dual-port capture: one capture thread per NIC, env AVV_ETH_IFACE_1/AVV_ETH_IFACE_2 (later _0/_1), port number in UART commands, no "main port"; commands e.g. `sudo -b env AVV_ETH_IFACE_0=enp0s20f0u5 AVV_ETH_IFACE_1=enp0s20f0u6 AVV_UART_BAUD=9600 setsid bash ./test_automation.sh /dev/ttyUSB3`; FRQ btc804 runs 6130, 6161 (port 0 vs port 1, queue 8 vs 16 halt behaviour); btc805 runs 690, 694, 699, 708-727 (ARP from PC: nmcli managed no + ip addr flush -> ~/work/command.md); collapsed egress API to avv_auto_egress_captured_frames. 11-05 18:04 mentor task list (see PEOPLE). Mentor asked why separate preset tests_avv and Release; user answer drafted. 11-06: update BB_SDK_AVV from btc805 run 710 (R-SoC); Jira on ingress IRQ clear / SW_READ_PTR (jira.md) — also present in 007 driver.
- aec996ef (11-05..11): feat/integrate-rel-874_3_006 removed include in middleware/diag_test/diag.h; rebase feat/avv_switch on dev (delete test_phy.c as 006 did).

### Week 2026-11-09 — multiport switching tests (fdb), aging, FMR mirroring
- aec996ef (11-11): reply to Christopher: corruption seen on ingress queues, no halted queues, middle of 300 frames.
- 68e86b87 / 64777f15 (11-11): switch_learning_mac_move_update with frames from two PHYs.
- 42991a6a (11-11..11-23, 229 prompts, surviving transcript): hashtype salt and 2 algorithms; hash tests (switch_hash_simple_ignores_vid2fid...); unicast known/unknown flood port mask/flood disabled; multicast known/unknown; broadcast flood; broadcast/multicast CPU override (FOUND: *_TO_CPU send to SDMA instance 1 = P_N_PORTS-1, not CPU port 4; run 968; gateway echo of multicast, test passes with 04 instead of 03 MAC; "how many such cases you made me missed"); port mask variable all-bits; aging tests SWITCH_AVV_035 seen-bit (512 entries x 10), 036 dual bank, 037 bank switch operation; VLAN flood tests; switch_fdb_hit_valid_fid / miss_invalid_fid; SWITCH_AVV_065/066 VLAN forward member / drop nonmember; update BB_SDK_AVV column D from btc805 run 1054 (92 run vs 72 shown); FMR file: fmr_ctf_forwarding_all_tcs (dummy; CTF bug run 1059), fmr_rx_mirroring_single_port / multiple_ports, tx mirroring, combined (SWITCH_AVV_102), mirror destination rotation; FCS cannot be corrupted from scapy/board.
- 80c0fe9c (11-13): fmr_force_store_and_forward_mode approach; Jira for SDMA instance 0 issues (bcast/mcast to CPU and CPU forwarding disable only for instance 1) -> ~/work/jira.md.

### Week 2026-11-16 — Jira filing, ZeBu branch prep, regression YAML (transcripts start 11-17)
- fb207a31 (11-16): Jira FLOOD_CONTROL.broadcast_to_cpu/multicast_to_cpu with 005 addresses; Jira PORT_STATE "Disable Forwarding for packets not from CPU" works only for SDMA instance 1 (no RTL disclosure); updated AVV findings page; cherry-pick feat/zfsoc-testing~3..; branch feat/avv_switch_zebu, merge feat/integrate-rel-874_3_007, restore test_phy.h dropped in 653fb68e; ZeBu FRQ btc803:3198 jobs 1063/1066.
- 42991a6a: gateway echo bug test SWITCH_AVV_996 style backward ID.
- 1ffdbcc7 / 854803da (11-16..19): deterministic repro for 997: 32 reset rounds; then exact scenario (reprogram, 60 x 120 B, reset, 1 x 1518 B) -> SDMA_AVV_997_..._eg_2; FRQ btc805 runs 1095, 1135, 1142; Comcores reply; 723_0_006 checked (fixed?).
- 8972242a, 621eb77e, 81abe79c (11-17, surviving): DP83848 driver (ID 20005c90); DP83865 registers; regression YAML for tests_avv in worktree feat/regression-testing-rsoc (9600 baud, timeout 1000); redundant tests; update R-SoC status from run 1061 and create "update-test-plan" skill; Jira LLC tagged; Jira two SDMA instances; CTF validation Jira; PDF reading skill.
- Later weeks have surviving transcripts; summaries below are brief.

### Week 2026-11-23 (11-18 onward has transcripts) — throughput, interrupts, college presentation
- 82684f90, 58aa1132: L2 throughput/latency plan (pktgen, C++/tshark, hardware timestamps), SDMA queues in DTCM (SOC_DTCM_BASE), SRAM cacheable.
- b3521e40: mail to manager Prasad about tagged-LLC trap need.
- a93c1454, 854803da, 42991a6a (11-18..23): ARP commands; renumber tests from Excel; interactive rebase to split "temp commit"; 10 MHz R-SoC port; rx_throughput with csr_read_mcycle (8 MHz bitfile); switch_benchmark.c with pktgen rate sweep; table md; Jira gateway multicast echo (SWITCH_AVV_996).
- 32545721 (11-24..25): APLIC interrupt (LEVEL_RISING fails, EDGE works); renumbered SDMA IDs; SDMA_AVV_024 long tx/rx, 025/026 all-ports simultaneous rx/tx (16 threads); 026 failures (q_offset alignment).
- 0ce774a4, 597f4964: 1M frames; PTP timestamp precision; benchmark plan rows; bugs testable with one port; bench_002_tx_throughput_sweep.
- 31342f03 (11-24..29): college presentation "Automated Validation Framework for an Ethernet Switch DMA Engine on FPGA" (~/presentations/clg_presentation.pptx, GF + MNIT logos), resume experience section (STAR); topic renamed "Ethernet switch and DMA engine".
- bb76c97c (11-25..12-01, 137 prompts): TSN feature list (excluding MACsec, gateway) -> ~/docs/TSN_AVV_FEATURES.md; statistics tests SWITCH_AVV_110..147 (rx/tx/queue counters, clear all, core reset, undersize/oversize with MTU change, flood per port, filtered no count); Jira mcast/bcast not counted on CPU ports; Jira switch core clear bits.
- 5c21a78a, 0b20415d: queue statistics; statistics Jira.

### Week 2026-11-30 — PSFP/TSN study, 10 MHz R-SoC, log levels, ZeBu start
- 35810add: TSS/ToD registers, PTP; Qci registers (stream instance tables, SFI/SGI/FMI, cfg_hash_sid, cfg_sti_table 0x140c, cfg_null_stream, cfg_tpu 0x1410).
- 8359bddf, 0b68ee4a: 10 Mbps RX failing; R-SoC 10 MHz.
- 887190fd: statistics IDs in Excel/.py/.c.
- 2c0792e6 (12-02..03): cleanup; priority-tag VID 0 (test plan wrong per 802.1Q); speed from PHY resolved to GBL/FMR; TEST_LOG_INFO replaces TEST_PRINTF; log levels; rebase onto dev.
- 846d40ca: run automation on ZeBu (~/docs/bb_ep1_design.html, kit ~/bitfiles/bb_emu_kit_v0758_20261126, emu_run.sh, FRQ btc803:3198, Charan's scripts).
- 597de286 (12-03..05): SDMA_AVV_026 free_bytes formula; debug/release presets (tests_avv-debug); PR for feat/avv_switch; statistics Confluence doc (~/statistics.md); mirroring with forwarding disabled tests (SWITCH_AVV_100/101), CTF 100->100 corruption vs 100->10 ok; Confluence "Networking test logs" page (id 3639215521) table.
- be0a8bd0: SWITCH_AVV_111 fails; cco_stats_clear_port_stats; Excel update from run 2101.
- ad0f5015 (12-05): internship report Word doc (sample Gaurav_Internship_Report); facts: 104 switch test cases, 88 executed, 82 passed (to be corrected to include SDMA).

### Week 2026-12-07 — misc
- 0596d391: presentation for "uber system design clone" project (PSO paper slides) — personal.
- 8fbde882: Comcores reply on drop_count; Confluence title "Some Counter Behaviours Confirmed by Comcores".
- 95dc7d36 (12-09..14, renamed Zebu_run_commands): PR review fixes (PHY driver table defaults, ZeBu SOC clock, SDMA instance index, fail run on ETH_SS init failure), avv_bench_rx/bench_002 cleanup, ZeBu manual runs (emu_run.sh options, U0.M2/M3, venv, kill_emulation.sh).
- 242d1ae1: Excel rows 13..80 / 105+ edits.
- 5c9c9412 (12-11): Jira "Test 005 TSN Switch bugs on 723_0_006 P-SoC (RGMII) with SW release 874_3_008" (bitfile CL5133103_rd_1c_4vc_cc_tsn_723_0_006_10base_t1s_022_20261119, original revan_10base_t1s_baseline_20261119); Jira for ZeBu selective AVV testing.

### Week 2026-12-14 — ZeBu campaign, KT plan
- 8c0da149: PR review reply (%u), 20 ZeBu basic tests list.
- 404818df (renamed zebu-run-agent): multi-agent ZeBu campaign (low-cost runner agents, Opus thinker), results tables ~/work/zebu_basic_tests.md, Excel ZeBu column.
- 845d97e4 (renamed zebu-confluence-page): ZeBu Confluence page (id 3660121252) in ASD-STE100; SharePoint log links; MCUSDK-511 comment (coverage 68% on ZeBu); commit "feat: ZeBu networking bring-up for AVV tests".
- 13205f4a (renamed KT plan): mentor KT request; KT flow; ~/work/kt.md; open issues/branches; Confluence pages list; learning engine never learns from CPU-port ingress note on FDB design page; export ~/claude_adarsh; VLAN Confluence tables.
- 5141513f, 87ea9e92, 3e095106, 79a470a6, b7143a78: rebase conflicts; Jira flood disable for broadcast; VLAN priority-tag Jira (CS-3705 confirmed bug in 005); bitfile releases page row; PR feat/zebu-networking-bringup -> dev (~/work/zebu_pr.md); prestart.S idea for SRAM release.

### Week 2026-12-21 (incl. 12-18..20) — PSFP test plan and code, final company presentation, to-do Jiras
- 3037f299: CB bank switch, cfg_sti_table, null stream, GCL, flow meter (coupling flag, color aware/blind), filter statistics bug (max_sdu_pass / gate_pass).
- 47a8fb3b (renamed final_presentation): final company presentation "Pre-Silicon Validation of the 1G TSN Ethernet Switch IP for BumbleBee" (GF template), speaker notes.
- 7a8536a7: PSFP test cases (~/work/psfp_test_case.md -> Excel), CB hash/mask tests, SGI static IPV, filter stats, TPU enable, trapped/CPU-port frames.
- a7927af6 (renamed to-do's / psfp_documentation): to-do Jiras (CB BANK_SWITCH, FMI CIR/EIR unit, flow meter color/DEI, PCP2TC source PCP, GCL cycle time, fmi_drop, coupling flag, QCI entry delete).
- 9d7f55db: MCUSDK-511 update; child Jira MCUSDK-542 for PSFP under MCUSDK-464.
- 207ad18d: PSFP documentation md.
- 5f53c067 (renamed psfp-test-codes): PSFP AVV code SWITCH_AVV_138..151 (CB insert hash/CAM, capacity, remove, QCI STI, TPU, SFI).
- e85fc081: friend's (Aditi) college presentation — personal.

### Week 2026-12-28 — benchmarks, TCM ELFs, bringup RX, exports
- 0054ba76, f0b6eb97: benchmark throughput (98 vs 72-85 Mbps), csr_read_time, bench_002 TX fix, Confluence "Comcores TSN Switch Performance Benchmarks" (id 3678602812), MCUSDK-546 subtask.
- a393efbf: SDMA queues in TCM (AVV_SDMA_BUF_IN_TCM==1), steps for MCUSDK-547, automation knowledge base (ASD-STE100), Jira CTF 100->100 corruption, Jira QCI table no flush + match_rule_remove, task to retest eth1 egress corruption on RGMII 006 bitfile.
- 5e6a71a7 (renamed bringup-recv): diag_test bringup RX (MCUSDK-383) on feat/diag-bringup-recv; 3 ELFs tests_avv_all / tests_avv_bench_sram / tests_avv_bench_tcm (commit aa1c589a).
- 315c4246: export all chats/skills to ~/claude_adarsh.
- 153f30e8/5b60b7a2/d75ee96f/82b94e63/affdc2e6 (~/Adarsh_Shared): presentations/reports for a friend (Aditi, "Sloop" recommendation) and own semester-waiver college presentation/report — personal.
- ed329670: MRAM linker run 2683; SRAM fit; PSFP tests runs 2648, fails 145/149/150 -> trapped/CPU frames ARE policed (commit 7275199e).
- 5ac967d6: predicted pass/fail for full suite, run 2659.
- f476f156: request to build this internship record.

## 2. SESSION IDS

Format: id | first..last | project | prompts | transcript survives (Y/N) | inferred topic. Sessions with 1 prompt that is only "hi", "-", /model, /resume or empty are trivial.

306ebcf0 | 2026-07-17 | ~/work | 3 | N | /init; tests_baremetal does not run test_dp83865
4ca95220 | 2026-07-17 | ~/work | 8 | N | run tests_baremetal from SRAM (linker/map)
9746ecf8 | 2026-07-20 | ~/work | 4 | N | Claude org API usage question (trivial)
2e1fa2b4 | 2026-07-20..07-21 | ~/work | 10 | N | bare-metal MDIO PHY R/W test_phy_reg.c, delays, types
5eb33d99 | 2026-07-21 | ~/work | 6 | N | pointer arithmetic error, chat history
71fdd29f | 2026-07-21..07-23 | ~/work | 23 | N | MDIO bring-up vs cco_mdio.c, cco_gbl_init, trap on lw at 0xac7004, mcause printer
619dd6ab | 2026-07-23 | ~/work | 4 | N | regmap/hw_config includes for test_Eth_SS_reg_read.c
fb417e5e | 2026-07-24 | ~/work | 3 | N | UNITY_SUPPORT_64 via CMake
5eff0fc0 | 2026-07-24..07-28 | ~/work | 39 | N | SRAM execution; test_sdma.c register tests; test_switch_core.c
09b4c234 | 2026-07-28 | ~/work | 7 | N | README for fix/copilot-pr-review; API error
c40fb15f | 2026-07-28..07-29 | ~/work | 21 | N | SDMA WO values, expected-value headers, frame parser tests
d2ab097a | 2026-07-29..09-02 | ~/work | 161 | N | main register-test session: lookup engines, TPU/FC, gate, classification, CMU, statistics, ports, ETS, ToD, test_common macros, mdio_gbl
6e95f29d | 2026-07-29 | ~/work | 2 | N | branch change summaries
3b407a27 | 2026-07-30 | ~/work_temp | 13 | N | unrelated Excel Python filter/pivot script
b50cb2e7 | 2026-08-04 | ~/work | 1 | N | MDIO lanes question
962ea58d | 2026-08-04 | ~/work | 2 | N | mcause 0xB0000FFE
d92a0cbf | 2026-08-18 | ~/work | 1 | N | trivial
2b919150 | 2026-08-18 | ~/work | 4 | N | functional test plans from fmdb/frer/qci driver
823c2cda | 2026-08-19 | ~/work | 2 | N | test_phy.c build break
baf4e9d1 | 2026-08-19 | ~/work | 7 | N | UART printing, _write stub
ff3000db | 2026-08-21 | ~/work | 9 | N | test_phy_baremetal.c timeouts, status/advert/reset tests
6901bec8 | 2026-08-25..08-26 | ~/work | 2 | N | SDMA memory test options
5c973401 | 2026-08-26 | ~/work | 12 | N | trace switch<->SDMA path, loopback helper
90cc4254 | 2026-08-26..08-28 | ~/work | 16 | N | looptest_send_recv, cco_shell, SDMA test plan
898b58f4 | 2026-08-31 | ~/work | 11 | N | test_ingress_queue_initialization HAL sequence
b1d843f1 | 2026-09-01..09-02 | ~/work | 26 | N | FreeRTOS test_sdma trap debug (ILA, CSR print, portASM.S)
4834ff86 | 2026-09-02..09-16 | ~/work | 5 | N | SDMA not general DMA; loopback sketch
c575b52c | 2026-09-03 | ~/work | 2 | N | loopback tests preset 1g_switch_freertos
65cfe01a | 2026-09-03 | ~/work | 20 | N | lb_test_fdb_multicast analysis, loopback test plan descriptions
69f4a74d | 2026-09-04 | ~/work | 6 | N | helloworld_mram ELF; _write in tests_baremetal
76608eea | 2026-09-07 | ~/work | 16 | N | tests_mannual PHY tests; CPU port index from port count (Jira)
3a448cf6 | 2026-09-08 | ~/work | 4 | N | os_printf in cco_phy_set_config, ret -95
82a77c08 | 2026-09-08..09-09 | ~/work | 26 | N | loopback test names/criteria; VLAN basics; pktgen_net_send_raw walk-through
810c606c | 2026-09-10..09-20 | ~/work | 66 | N | VLAN/AFT, SDMA overflow bug, Comcores Jira (halt/overflow), manuals, learning FIFO, KB articles
b69368e0 | 2026-09-11..09-14 | ~/work | 18 | N | SDMA halt/in-flight regs, IRQ, FDB table model, cuckoo
a68c6b26 | 2026-09-11 | ~/work | 1 | N | PR description
71787d03, 3b6d578f, e37ca07c, 7001499e, 4016a016, c5c62cc2 | 09-15..09-18 | ~/work | 1 each | N | trivial ("hi")
29e912b0, e0744e83, 5f8f8f83 | 2026-09-16 | ~/work | 1 each | N | malformed .claude/settings.json fix
9a3bfdbe | 2026-09-17..09-18 | ~/work | 39 | N | cco_shell commands, raw frame send command, MAC RX debug, stats addresses
a9146547 | 2026-09-21 | ~/work | 2 | N | Confluence organisation of docs
94931042 | 2026-09-21 | ~/work | 31 | N | hash rj65, trap VLAN, stream ID hash, PCP, QinQ, bank A/B, rate_sel Jira drafts
4a94c3f1 | 2026-09-22 | ~/new_release/swp-comcores-rtos | 19 | N | looptest_detect_cpu_port, 2 SDMA, CPU port processing (723_0_004)
f8492446, 00827bfb, c43c314e | 2026-09-22..25 | ~/new_release/... | 1-2 | N | trivial
d7409a3d | 2026-09-22..09-29 | ~/new_release/swp-comcores-rtos | 105 | N | RTL-based frame flow, VLAN, CTF/PORT_STATE, test descriptions, queue->port/TC mapping
d3ca27cd | 2026-09-22 | ~/new_release/swp-comcores-rtos | 11 | N | old-release register discrepancies vs 004 RTL
cc98a898 | 2026-09-24..09-25 | ~/new_release/swp-comcores-rtos | 28 | N | rehash, AFT/vlan_en RTL tables, 2-PHY port changes
d61a5d0b | 2026-09-25 | ~/new_release/... | 2 | N | P_N_ETH_PORTS=2 changes
dd88e6b3 | 2026-09-25 | ~/documents | 7 | N | internal tech-talk presentation (switch + SDMA)
10589514, 0575d021, 0c624c91 | 2026-09-26 | ~/documents, ~/Notes | 1 | N | trivial
68c0ab0a | 2026-09-26..10-03 | ~/Notes | 69 | N | Claude_ref_files YAML; SDMA.md/FDB.md; CTF/FMR doc; RTL checks
4097f3c8 | 2026-09-26..09-27 | ~/Notes | 49 | N | SDMA pointer simulation, FDB/aging/frame parser docs
8d731e9a | 2026-09-27..09-28 | ~/work | 30 | N | 2-PHY FPGA code adaptation, P_N_USED_* macros, PR
3b31d7c5 | 2026-09-28 | ~/work | 4 | N | prototypes, release vs debug
2a400d47 | 2026-09-29..09-30 | ~/work | 34 | N | middleware/diag_test command framework
bd9c286b | 2026-09-29 | ~/work | 1 | N | diag_test_exec not recognised
bcf2acdd | 2026-10-02 | ~/work | 3 | N | HALT egress recovery search
39b884c6 | 2026-10-02 | ~/work | 2 | N | diag phy.c static error; PHY config check
f000330c | 2026-10-03 | ~/work | 1 | N | diag_handle_bringup (restarted as 6a5de865)
6a5de865 | 2026-10-03..10-05 | ~/work | 12 | N | bringup command, PR, Jira draft, flood vector
7961ccf5 | 2026-10-03 | ~/work | 7 | N | where to place AVV SDMA tests
03f06ac3 | 2026-10-04 | ~/new_release/... | 8 | N | cfg_pcp/cfg_cpu_port doc; 802.1Q stream terms
d4ac3f73 | 2026-10-05 | ~/new_release/... | 3 | N | weekly-syncup PDF register list vs 004 HTML
36fae34b | 2026-10-05 | ~/old_release/... | 4 | N | flooding to CPU in old release
815a71dc | 2026-10-05 | ~/Releases/old_release | 4 | N | absolute addresses (HW write ptr, rx counters)
648812c1 | 2026-10-06 | ~/work | 38 | N | FreeRTOS basics (freertos.md), AVV design decisions, tests/avv_tests skeleton
a42e383d | 2026-10-06 | ~/work | 7 | N | /tui usage (trivial)
a5c5391c | 2026-10-07..10-08 | ~/work | 79 | N | avv_init, first SDMA egress test, PHY/GBL init, queue/TC interleave, subport Jira
47b9a802 | 2026-10-07 | ~/work | 4 | N | PTP/clock init in AVV
84dfe602 | 2026-10-07 | ~/Releases/old_release | 3 | N | tx_pkt_byte_count address
bf455b91 | 2026-10-08 | ~/Releases/new_release | 6 | N | PCP remap, PCP2TC, iov
181deb68 | 2026-10-08 | ~/Notes | 3 | N | (paste only)
fbf464d5 | 2026-10-08 | ~/work | 1 | N | egress halt recovery steps
bafc58f5 | 2026-10-09 | ~/Notes | 5 | N | HTML frame-flow slide
8fd51ec0 | 2026-10-09 | ~/Releases/old_release | 2 | N | rehashing
f50a0d62 | 2026-10-09 | ~/work | 8 | N | trap at lhu, queue 5, SDMA self loop
b63fae4b | 2026-10-09 | ~/work | 5 | N | 60-byte frames, reasons
df2e962d | 2026-10-09..10-10 | ~/work | 34 | N | interrupts vs buffer macros, egress wraparound test, L2 test frame
4a4a7286 | 2026-10-10 | ~/work | 7 | N | TEST_ASSERT, btc804 UART setup, automation plan
b03eab92 | 2026-10-12..10-13 | ~/work | 41 | N | 100M/MII limits, ingress tests, recv SW_READ_PTR bug, own avv_sdma_recv_frame
c85e9176 | 2026-10-12 | ~/work | 1 | N | VNC to btc805
fb6e9314 | 2026-10-12..10-14 | ~/work | 35 | N | commit msgs, AFT/TPID macros, disabled-queue/descriptor tests, RX ctx
5d6908c6 | 2026-10-13 | ~/work | 1 | N | 32-bit print
206c622d | 2026-10-13 | ~/Notes | 33 | N | AVV cleanup, egress test review one by one
91c5c263 | 2026-10-13 | ~/work | 1 | N | trivial
f24c6727 | 2026-10-13 | ~/Notes | 2 | N | switch clock
9cd804c4 | 2026-10-14..10-15 | ~/work | 71 | N | ingress tests, print standards, disabled queue RTL, addresses old vs new
2a2b6d09 | 2026-10-15 | ~/work | 11 | N | %02x workaround with UnityPrintNumberHex
a08bc3f3 | 2026-10-16 | ~/work | 66 | N | print skill, per-TC ingress, automation scripts, 16 KB queues, zeros RCA start
40a7fd90 | 2026-10-16 | ~/work | 4 | N | FDB bank tests logic
cbf7ccbf | 2026-10-16..10-17 | ~/work | 43 | N | reset_queue, pointer prediction, recv batching
49537e8a | 2026-10-16..10-17 | ~/work | 15 | N | first-frame-zeros RCA (aligner), SDMA.md issues
ba78192b | 2026-10-17 | ~/test_plans | 6 | N | SDMA sheet in Excel test plan
8083aaaf | 2026-10-18 | ~/work | 32 | N | FDB insert/capacity/remove tests
64777f15 | 2026-10-18..11-13 | ~/work | 101 | N | IRQ/recv behaviour, FDB automation, bank B bug, learning tests, statistics asserts; tshark trick (renamed "wireshark trick for T-shark")
36a1ef5d | 2026-10-19 | ~/work | 2 | N | IRQ doc text fix
7a12723f | 2026-10-19..11-23 | ~/work | 143 | Y | test plan sheets, trap tests, learning, gateway Jira (transcript survives; digest 000)
a984b600 | 2026-10-21..10-22 | ~/work | 38 | N | trap by VLAN, LLC rule 2 bug, untagged trap tests
4815de81 | 2026-10-22 | ~/work | 4 | N | RCA paste vs old RTL
56e2ad90 | 2026-10-23..11-06 | ~/work | 182 | N | BB_AVV_NW, LLC Jira, trap_debugging.md, FDB/VLAN common helpers, dual-port automation, btc805 runs, mentor task list
5d28df63 | 2026-10-23..10-25 | ~/work | 139 | N | known issues doc, trap ctx, avv_vlan.c tests, commit amend
f7d43e6e | 2026-10-24 | ~/work | 17 | N | btc804/btc805 scripts, Python versions
9266b159 | 2026-10-24 | ~/work | 1 | N | trivial
d82d6768 | 2026-10-25 | ~/work | 10 | N | ethertype-remove Jira, egress VLAN table
2ce2457b | 2026-10-26 | ~/work | 3 | N | branch strategy, release_005 loopback test
76c8d6d8 | 2026-10-26 | ~/work | 45 | N | 723_0_005 bitfile; Claude runs FPGA via btc804; tests_baremetal porting; FPGA rules skill
16a63dee | 2026-10-26 | ~/work | 4 | N | command failure
71d797bf | 2026-10-26 | ~/work | 2 | N | trivial
3c5f1883 | 2026-10-26..10-27 | ~/work | 43 | N | macro consolidation, rebase, SDMA PR
038afa82 | 2026-10-27 | ~/work | 3 | N | trivial
502b845b | 2026-10-27 | ~/work | 15 | N | egress fails (UART), long-duration RX
bf22a2c6 | 2026-10-27..10-28 | ~/work | 42 | N | register re-audit on 723_0_005, SDMA_AVV_022 doc, avv_ioread32
ee4c2560 | 2026-10-27 | ~/work | 8 | N | Jira 874_3_007 zeroed IDs and regmap base mismatch
7336d175 | 2026-10-27..10-28 | ~/work | 12 | N | RGMII 100M AVV branch, no frames
5e13c3ac | 2026-10-27 | ~/work | 1 | N | commit msg
df5f2fdc | 2026-10-29..11-01 | ~/work | 101 | N | "Code intergation for new rtl": PHY ID, preemption TC->FT, RGMII/MII 100M clocking, corruption
283afe56 | 2026-10-30..11-01 | ~/work | 9 | N | FPGA project location; knowledge base ~/claude
af5a6e45 | 2026-10-30 | ~/claude | 4 | N | FPGA run skill vs fpga_run.md
37fa0708 | 2026-10-30..11-01 | ~/work | 9 | N | /srv/nfs venv; btc804 script on btc805
f4cc56d2 | 2026-11-02 | ~/work | 15 | N | Excel update from FRQ runs 5724/5712; IDs
e0b6e0cc | 2026-11-02..11-04 | ~/work | 81 | N | Confluence skill, AVV findings page, bug table, Jiras, replies to Comcores
6a195b71 | 2026-11-02 | ~/work | 3 | N | rebase feat-avv/integrate-rel-874_0_007
47b066f4 | 2026-11-02 | ~/work | 3 | N | link at 10M
1ffdbcc7 | 2026-11-02..11-17 | ~/work | 132 | N | queue-reset corruption repro (997), bug IDs 999..997, Bumblebee/R-SoC bring-up, halt recovery, IRQ test 996
ea73af22 | 2026-11-02 | ~/work | 8 | N | run 3 bug tests without FRQ
aec996ef | 2026-11-05..11-11 | ~/work | 16 | N | diag.h include, rebase, IRQ Jira, reply to Christopher
68e86b87 | 2026-11-11 | ~/work | 3 | N | find learning chat
42991a6a | 2026-11-11..11-23 | ~/work | 229 | Y | multiport FDB/flood/aging/FMR tests, CPU override bug, benchmarks (digest 001)
80c0fe9c | 2026-11-13 | ~/work | 5 | N | force S&F test idea; SDMA0 bugs Jira
fb207a31 | 2026-11-16 | ~/work | 22 | N | FLOOD_CONTROL and PORT_STATE Jiras, ZeBu branch merge
4dbcbd3e | 2026-11-16 | ~/work | 1 | N | trivial
fd0d9ba4 | 2026-11-16 | ~/work | 1 | N | find 997 session
8972242a | 2026-11-17 | ~/work | 7 | Y | DP83848 driver, coverage readme
621eb77e | 2026-11-17 | ~/work | 28 | Y | DP83865 regs, regression YAML, update-test-plan skill, Jira list
81abe79c | 2026-11-17..11-18 | ~/work | 12 | Y | LLC tagged Jira; two-SDMA Jira; PDF skill
41f19216 | 2026-11-17 | ~/work | 1 | N | trivial
854803da | 2026-11-17..11-19 | ~/work | 26 | Y | continues 1ffdbcc7: aligner block model, 997_eg_2, 006 check
(All remaining sessions from 82684f90 on 2026-11-18 to f476f156 on 2026-12-30 have surviving transcripts, except the trivial 1-prompt ones listed here: afaf8f28, 39a87e67 (11-23), df14060a (12-05), 87ad9c29 (12-11), 5c9a32dd (12-14), 30dc436d (12-17), 4767d2fe (12-20) = N, all /resume only.)
Surviving (Y) later sessions: 82684f90, b3521e40, a93c1454, 58aa1132, 32545721, 0ce774a4, 31342f03, 597f4964, bb76c97c, 5c21a78a, 0b20415d, 3e39c827, 35810add, 8359bddf, 0b68ee4a, 887190fd, 2c0792e6, 846d40ca, 597de286, be0a8bd0, 537797c9, ad0f5015, 0596d391, 4f1f4408, 8fbde882, 95dc7d36, 242d1ae1, 5c9c9412, 8c0da149, 404818df, 845d97e4, 13205f4a, 5141513f, 87ea9e92, 3e095106, 79a470a6, b7143a78, 3037f299, 47a8fb3b, 7a8536a7, a7927af6, 9d7f55db, a1055e42, 207ad18d, 5f53c067, e85fc081, 0054ba76, f0b6eb97, fedcb659, 0af7d8a6, c99540b7, 9fdbe39d, a393efbf, 5e6a71a7, 4aef02f1, 030e2d32, 315c4246, b0911252, 66b51e63, 153f30e8, 5b60b7a2, d75ee96f, 82b94e63, ed329670, 5ac967d6, affdc2e6, f476f156 (topics in section 1 weeks 11-23..12-28).

## THEMES

1. Bare-metal PHY/MDIO bring-up (Jul–Sep): own register-level MDIO code (test_phy_reg.c, test_phy_baremetal.c), discovered cco_gbl_init()/MDC need, trap debugging with mcause/mtval, PHY status/advertisement/reset tests, tests_mannual (phy_loopback, phy_linkdown), later DP83865 config straps and PHY ID issues on 723_0_005. KT 12-16 says "PHY ---> Work is complete".
2. Register access test suites (late Jul–Aug, re-audit late Oct): tests_baremetal test_sdma.c, test_switch_core.c, tests_switch_fp_le_wrapper.c, test_switch_tpu_fc_wrapper.c, congestion management, egress traffic scheduler, statistics, ToD, test_mdio_gbl.c; RO/WO/RW/strobe/RAM macro framework in test_config.h/test_common.h; many HTML regmap errors found (RW that are WO, etc.) -> list reported to Comcores weekly sync (12-08-2026 PDF); re-checked against 723_0_005 (10-27) and new Jira on zeroed ID regs and regmap base mismatch.
3. Learning the IP (Aug–Oct): driver tracing (loopback tests, lwIP path, cco_shell), then RTL reading from 723_0_004 onwards; knowledge docs (document*.md, ~/Notes SDMA.md, FDB.md, frame parser, FMR, freertos.md), Claude_ref_files YAML, internal tech talk, Confluence pages.
4. Test planning: loopback test plan (Sep), SDMA HW-perspective plan, Excel RD_NW_SDK_AVV_Plan ("sample") -> BB_AVV_NW / BB_SDK_AVV ("main") with IDs AVV_SDMA_xxx / SDMA_AVV_xxx / SWITCH_AVV_xxx; descriptions "name — Verify ..." one line; later PSFP and benchmark rows; update-test-plan skill from FRQ runs.
5. AVV framework (from 10-06): tests/avv_tests (later tests/tests_avv), bare-metal + cco-api, Unity, single ELF, separate preset; avv_init/avv_eth_common; SDMA egress/ingress, FDB, learning, trap, VLAN, FMR, statistics, PSFP, benchmark groups; PC-side Python automation over UART (test_automation.py/.sh, scapy, tshark, pktgen), later dual-port capture and port numbers in protocol; btc804 then btc805, R-SoC/Bumblebee (9600 baud, 10 MHz, 512K SRAM), ZeBu.
6. Bugs/RCAs found (from prompts): SDMA recv sets SW_READ_PTR to start of descriptor so ingress IRQ never clears; disabled ingress queue still stores frame (722, fixed 723_004); 8 KB free-space ingress threshold; first frame after sdma_hal_reset_queue corrupted (aligner duplicate block) -> deterministic repro SDMA_AVV_997; 722 FDB lookup ignores BANK_B; FLUSH does not clear CAM; LLC trap rule 2 dead; ethertype/VLAN trap masks ORed (priority); tagged LLC frames not trapped; *_TO_CPU and PORT_STATE CPU exemption only for SDMA instance 1; gateway echoes multicast; 723 TC->frame-type preemptable default blocks TX with Qbu verify off; MII 100M TX corruption (FPGA wrapper clock); CTF 100->100 corruption; CPU-port mcast/bcast statistics not counted; driver CPU-port index derived from port count; LOOPTEST_CPU_PORT_NUM=4 bug.
7. Comcores interaction: Jira on HALT_Q_EGRESS/ingress overflow (Sep), frame parser/QinQ, bank A/B, trap by VLAN, rate_sel, subport, PORT_STATE disable_forwarding, LLC rules, ethertype-remove FDB, IRQ clear, queue reset corruption, FLOOD_CONTROL, two SDMA instances, CTF validation, VLAN priority tag (CS-3705), many PSFP to-dos; style rule: short, no RTL mentions; Confluence "Comcores Jira Responses Clarifications".
8. Platforms and tools: proFPGA btc804 (Vivado TCL preload, fpga_lock, minicom, FRQ at :8000), btc805 FRQ, R-SoC BB (bb_soc_init), ZeBu kit v0758 (emu_run.sh, btc803:3198 FRQ), Claude skills (fpga-run, FRQ, Confluence, PDF, update-test-plan, ASD-STE100).
9. Late work (Nov–Dec, transcripts exist): statistics suite, interrupts via APLIC, throughput benchmarks (SDMA RX ~97-98 Mbps earlier, 72-85 later), TCM queues, ZeBu campaign, PSFP tests, KT, presentations, report, export ~/claude_adarsh.

## PEOPLE

- Mentor (unnamed in prompts): reviews code (asked to print written/readback values, print queue index, think about Python regmap generator), gives instructions for Jira format, test plan additions, asks for KT plan (2026-12-15), review comments on PR (preset Release, unity.c change). Possibly the person writing the 11-05 task list.
- Swapnil: asked whether diag_test bringup prints RX statistics and to create a Jira (11-03); posted a comment on Confluence (12-16); "repo created by swapnil" holds Jira responses (12-16 KT flow). Likely senior/lead.
- Prasad: "my manager" (11-18 mail about tagged-LLC trap requirement); manager did not like "validation" in final presentation title (12-22, "my manager").
- Pandit, Ganesh Govind: teammate; added Ethernet init routine test for R-SoC; assigned tasks 3 and 5 (11-05 task list).
- S, Madhan Kumar: teammate on 10Base-T1S (11-05 task list).
- Christopher: Comcores contact replying on Jira (read-only registers, frame corruption) (11-04, 11-11).
- nalex: owner of btc804 /home/nalex/work_share (bitfiles, profpgascripts).
- vedant / vkadam1: FPGA team; FPGA project in /home/vkadam1/revan_projects; generated bitfile revan_10base_t1s_baseline_20261119; held minicom lock (11-01).
- Charan (cgogulamudi): made ZeBu test scripts; ZeBu kit at /home/cgogulamudi/work/emu_ws/ep1/bb_emu_kit_v0758_20261126.
- "my friend" / "teammate": did 874_3_007 integration; ran 1g_freertos with same bitfile (10-29); "fpga guy" for parameters_pkg.h question (07-30); "very senior" person who gave the SDMA0->SDMA1 DV test (10-13, 10-28).
- sasaha: FRQ tool ("sasaha tool, frq (fpga run queue)") (10-26).
- Gaurav: friend/intern at same company (Sloop project); report/presentation used as samples. Aditi (Aditi Suman, 2023UME1936): friend; presentations/reports made for her (personal).

## USER WORKING STYLE

- Wants drafts first: "first tell me what will you write, then if i accept the edit then only write it" (08-05); "give me draft, don't edit"; from 09-29 a period of "don't make changes in any code files... I will only edit it"; later often "apply draft/apply edit". Iterates test by test ("do for first test only", "next two").
- Correctness demands: "no guesses", "come with final answer", "check from the rtl", "do not make mistakes"; challenges wrong answers bluntly (occasional harsh language, e.g. 10-22, 12-15). Tests Claude with rhetorical questions (10-13 UART ctrl).
- Code style rules stated: single-line TEST_PRINTF/statements; "%d" (later reversed to "%u" after review on 12-14) and "%x" only, no "0x%x"/"%02x"; comments short, one-line /* */, human-like not AI; constants in headers; use existing macros/APIs (P_N_USED_*, AVV_* macros) instead of literals; named locals like `const uint8_t mac1[] = ...` (readable); minimal changes, no unnecessary helpers, no unrequested includes (questions <string.h>, <inttypes.h>).
- Test descriptions: "name — Verify ..." one line, objective/scope only, specific (no vague "operates correctly"), no how-to.
- Commit messages: short, direct, sometimes bullet list "test: Add test case for ..."; PR descriptions short using repo template; later ASD-STE100 language for docs/PRs.
- Jira to Comcores: short, observations + direct questions, never reveal RTL access, no workarounds.
- Documentation: crisp text, keep diagrams, no extra sections; Confluence via skill; md files in ~/work or ~/Notes.
- Self-description: "new to embedded", "software guy, not RTL guy", asks for line-by-line explanations, diagrams and examples; asks to explain in simple terms before details.
- Hardware safety: btc804 secure server, read-only unless allowed; ask before programming bitfile; always lock, release after; close only own sessions; run only needed tests while debugging; time limits given to Claude (3 min, 5 min, 2 h).
- Uses /compact, /context, /usage, /effort, /model often; renames sessions; asks to find earlier chats; uses agents/workflows for audits and ZeBu campaign.
