# 01 Profile and Context
scope: who the intern is, organisation, dates, people and their roles, company/product context, the IP and hardware under test (blocks, SDMA, PHYs, port map, boards, emulator), RTL and SW releases, environment/toolchain, repositories and key directories.
see_also: 00_INDEX.md, 02_timeline.md, 03_ws_early_phy_register_tests.md, 04_ws_avv_sdma.md, 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 11_code_inventory_git_tests.md, 12_ai_tooling_and_working_style.md, 14_open_items_handover.md, 15_glossary.md, 16_sessions_catalog.md

Evidence tags: [s:xxxxxxxx] session id prefix (see 16_sessions_catalog.md), [c:hash] git commit in ~/work, [run:host/N] FRQ run, [m:name] Claude memory file, [hist:YYYY-MM-DD] typed-prompt history, [static] static sources (git/KB/docs/workbook, see /tmp/irec/notes/static_sources.md at build time).

## 1. Person

| Field | Value | Evidence |
|---|---|---|
| Name | Adarsh Kumar Malviya | [static] resume, reports |
| College | Malaviya National Institute of Technology (MNIT) Jaipur, B.Tech Electrical Engineering (minor CSE), Aug 2023 - present, roll 2023UEE1046, CGPA 8.45 | [static] resume; [hist:2026-12-05] |
| College supervisor | Dr. Anil Swarnkar, Department of Electrical Engineering, MNIT (named "Submitted To" in mid-term and end-term reports) | [s:ad0f5015] [s:affdc2e6] |
| Internship title | Embedded Systems Intern, networking team | [static] end-term report abstract, final deck slide 1 |
| Employer | MIPS, a GlobalFoundries company (MIPS acquired by GF Aug 2025 per text the intern pasted for the report) | [s:ad0f5015] [s:47a8fb3b] |
| Internship dates | 2026-06-08 .. 2026-12-31 (described as continuation of Summer + Semester internship) | [hist:2026-11-24] [s:ad0f5015] |
| Activity span in evidence | git commits 2026-06-29 .. 2026-12-30; Claude Code prompts 2026-07-17 .. 2026-12-30; surviving chat transcripts 2026-10-19 .. 2026-12-30 | [static] [hist] |
| Self-description | "new to embedded world" (2026-07-24), "software guy, not RTL guy"; asks for layered/simple explanations and diagrams | [hist:2026-07-24] [s:32545721] |
| Other resume items (non-internship) | LeetCode 2000+ (Knight), Codeforces 1400+ (Specialist), IICPC rank 947/13000+, projects "Secure E-commerce Platform with JWT and RBAC", "Travel Recommendation System"; mentor at C2C club MNIT | [static] resume |
| Accounts | Work email/Atlassian login adarshkumar.malviya@globalfoundries.com since 2026-12-05 (old amalviya@mips.com dead: 401/403); GitHub user amalviya-mips (merged PR #23) | [m:atlassian-account-email] [static] |
| Machine | WSL2 Ubuntu-24.04 on Windows laptop host BLRHAW11-YhRjqC (Bangalore office naming inferred, unclear); repo ~/work | [hist] |

Contact details exist in the resume PDF; not copied (privacy).

## 2. Organisation and team

- Company: MIPS (a GlobalFoundries company). RISC-V CPU IP (Atlas portfolio P8700, S8200, M8500, I8500 per pasted company text), software CoEs Bangalore and Pune [s:ad0f5015].
- Team: networking team (Ethernet switch IP: integration into MCU, driver, validation) [static] end-term report §2.2.
- Product under development: BumbleBee (BB) automotive MCU SoC; the 1G TSN Ethernet switch subsystem is one IP inside it ("Eth. Switch w/ DMA, 3x RGMII" block in the BumbleBee SoC PRD diagram, Confluence page 3389128847) [s:47a8fb3b].
- IP vendor: Comcores (external IP vendor) supplies the "1G TSN Switch Subsystem" RTL and the "cco874" driver; issues go to the Comcores Jira portal project CS (keys CS-35xx..CS-37xx) [static] [s:621eb77e].
- Internal tracker: MCUSDK Jira project at wavecomp.atlassian.net (e.g. MCUSDK-383, 464, 511, 542, 546, 547) [s:9d7f55db] [s:0054ba76] [s:5e6a71a7].
- Wiki: Confluence at wavecomp.atlassian.net, spaces MSP and MHE [s:597de286] [s:13205f4a].

### 2.1 People (roles as stated; they/them used where pronouns not stated)

| Person | Handle/alias | Role / relation | Interactions with intern | Evidence |
|---|---|---|---|---|
| Swapnil Agrawal (also spelled Agarwal; "Sah Swapnil Agrawal" in Jira/Confluence) | sagrawal-mips, "Swapnil Agrawal (MIPS)" | Mentor; merges almost all PRs; lands dev rebases (52 commits 2026-11-30); authored comcores-upstream-integration skill; owns repo swp-comcores-jira-export with Comcores Jira responses | code/PR review (print written/readback values, queue index in prints, Python regmap generator idea 07-31), Jira format instructions, asked diag_test bringup RX stats Jira (11-03), inline Confluence comment on ZeBu page (12-15), requested KT plan (12-15), feedback on final deck (12-22) | [static] [hist:2026-11-03] [s:845d97e4] [s:13205f4a] [s:2c0792e6] |
| Prasad Jondhale | - | Reporting Manager | mail on whether tagged-LLC trapping is required (11-18); disliked word "Validation" in final deck title (12-22) | [s:81abe79c] [s:b3521e40] [s:47a8fb3b] |
| Dr. Anil Swarnkar | - | College supervisor, MNIT EE | reports submitted to them | [s:ad0f5015] [s:affdc2e6] |
| Ganesh Govind Pandit | gpandit, "Ganesh Pandit" | Teammate (networking); dev commits (test_reg_rd ee06dfe9, TEST_LOG 2a8082dd, bb_soc->soc rename), Ethernet init test for R-SoC; owns processes on mipsbtc805 rig and proFPGA cfg | tagged in MCUSDK-511; assigned tasks in 11-05 mentor list | [s:2c0792e6] [s:845d97e4] [hist:2026-11-05] |
| Madhan Kumar S | madhank, madhank-mips | Teammate; 10BASE-T1S work; ZeBu clock/UART commits on dev (e635fe22, 42aec7fb); FRQ btc805 user | reprogrammed board (runs 1254+ old image, 11-19); tagged in MCUSDK-511 | [s:82684f90] [s:597de286] [s:845d97e4] |
| Abishek SS | - | Team member in git | none recorded | [static] |
| sasaha | - | Author/owner of FRQ (FPGA Run Queue) service; files under /home/sasaha/.fpga_web, /home/sasaha/zebu_proto | intern drafted a request to add ZeBu host-script support to FRQ | [s:846d40ca] [hist:2026-10-26] |
| Vedant / vkadam1 | vkadam1 | FPGA team; Vivado projects (/home/vkadam1/revan_projects/...), RTL drop dirs on btc804, generated bitfile revan_10base_t1s_baseline_20261119 | owner of the 100M clocking fix (FPGA top); held minicom lock 11-01 | [s:df5f2fdc] [s:5c9c9412] [static] |
| nalex | - | Owner of btc804 share /home/nalex/work_share (bitfiles, swp-profpgascripts, fpga_lock) | source of bitfiles | [s:854803da] [s:0b20415d] |
| Charan | cgogulamudi | Author/owner of the ZeBu EP1 kit bb_emu_kit_v0758_20261126 and its design doc; earlier ZeBu scripts | questioned GMII vs RGMII straps (11-02) | [s:7a12723f] [s:846d40ca] [s:95dc7d36] |
| Christopher | - | Comcores support engineer | answered statistics drop_count, CTF configuration (7 settings), CS-3705 priority-tag; read-only register questions | [s:bb76c97c] [s:8fbde882] [s:597de286] [s:3e095106] |
| Carlo Meroni | "Carlo" | Comcores engineer; also git author in repo (2d52b83d "Updated register maps to match RTL delivery 723_0_005") | CS-3647: could not reproduce on ZCU102 (11-18), later reproduced on 005 and confirmed fixed in 006 | [s:854803da] [s:13205f4a] [s:597de286] |
| Javier | - | Comcores contact | answered GBL rate_sel / RX FIFO clear questions (~/Notes/RX_PORT_LAYER.md) | [static] |
| nvohra, wjames, kfernandes, vaibhav | - | Other ZeBu/FRQ users holding emulator modules | blocked mipseph802 runs 12-14/12-15 | [s:404818df] [s:846d40ca] |
| "very senior" engineer (unnamed) | - | Gave DV test "SDMA0 -> switch -> SDMA1" | intern wrote md doc comparing SDMA_AVV_022 vs that DV test | [hist:2026-10-13] [hist:2026-10-28] |
| Gerald "Jerry" Zuraski Jr., Arun Iyengar, Ankush Burhmi | - | Authors of team Claude tooling repo ~/MIPS_ClaudeSseum | shared skills copied 2026-11-02 | [static] |
| Yuvaraj | - | Co-presenter at final intern presentation 2026-12-23; other interns Prajith, Aryan, Abhishek, Vikas, Rashmi, Omkesh presented 12-18..12-22 | - | [s:47a8fb3b] |

Personal contacts appearing only in non-internship side tasks (friends Gaurav Singh, Aditi Suman, Suhaani Agrawal; seniors Tilak Sharma, Arin Tanwer) are listed in 10_deliverables_docs_presentations.md only.

## 3. Company and product context

| Item | Meaning in this project | Evidence |
|---|---|---|
| RavenDrive (RD) SDK | The repo ~/work = swp-sdk-ravendrive-nw, networking SDK for RavenDrive/RISC-V platforms; submodule external/swp-sdk-ravendrive; CONFIG_PLATFORM values ravendrive (25 MHz), bumblebee, zebu | [static] [s:597de286] |
| BumbleBee (BB) | Automotive MCU SoC (BB1.0 uses TSN 723_0_005; BB2.0 TBD, potentially 723_0_007); CORVI RISC-V core (CL5121007 1 core 4 VC on P-SoC; CL5139119 1 core/4 harts on R-SoC) | [s:3e095106] [s:597de286] [static] |
| R-SoC FPGA | BumbleBee RTL SoC on proFPGA (CONFIG_PLATFORM=bumblebee); bitfile release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx (Bumblebee v0.75.7.0, tag la-corvi-vpx-v0.1.0, 10 MHz SoC clock, TSN 723_0_005+2); test plan column D "R-SoC FPGA Result" | [s:597de286] [static] |
| P-SoC FPGA | "Pseudo-SoC": RavenDrive core + switch subsystem on proFPGA (ravendrive platform), e.g. bitfile rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release (RTL 723_0_005); later CL5133103_rd_1c_4vc_cc_tsn_723_0_006_10base_t1s_022_20261119 (723_0_006, RGMII); column C | [m:fpga-run-flow] [s:5c9c9412] [s:0054ba76] |
| ZeBu | Synopsys ZeBu EP1 emulator running BumbleBee v0.75.8.0 (kit bb_emu_kit_v0758_20261126, ZeBu release "zfsoc_v0.5"); column E | [s:95dc7d36] [s:5c9c9412] |
| Silicon | Column F "Silicon Result" (never executed; 0) | [static] |
| AVV | Architecture Validation & Verification: hardware tests of the IP on pre-silicon platforms (tests/tests_avv) | [static] |
| cco874 | Comcores driver for the switch ("1GTSNSWITCH_SW_SRC_874_3_00X_MIPS" drops), at third_party/drivers/cco874 | [static] |

## 4. IP and hardware overview

### 4.1 1G TSN Switch Subsystem (Comcores "c23")
- Contents: switch core d74 (1G TSN switch), Stream DMA d89 (SDMA_0/SDMA_1), MDIO c22 (x3), GBL c2x (global/xMII config), PCS d21, xMII converters (GMII2xMII, GMII2SGMII), CAN/1722 gateway p8 (with 1722 media clock recovery), MACsec, AXI4-Lite interconnect + AXI2IP bridge (d74_axi2ip, timeout P_TIMEOUT_VALUE 128 mgmt clocks) [static] [s:47a8fb3b] [s:bb76c97c].
- Subsystem parameters (723_0_005 c2x_subsystem_parameter.h): P_N_ETH_PORTS 3, P_N_CPU_PORTS 3, P_N_PORTS 6, P_N_SDMAS 2, P_N_QS 64, P_N_TCS 8, P_QCI_EN 1, P_CB_EN 1, P_CBS_EN 1, P_TAS_EN 1, P_QBU_EN 1, P_MACSEC_EN 1, P_N_MACSEC_PORTS 3, P_FRAME_LENGTH_WIDTH 14, P_N_SFI 256, P_N_SGI 4, P_N_FMI 16, P_IGR_PTR_WIDTH 11, P_TIMEOUT_SW_READ_PTR 50, P_IGR_DROP_THRESHOLD 1024 words [s:bb76c97c] [static].
- Older 722 board build (driver d74_parameters_pkg.h): P_N_ETH_PORTS 4, P_N_CPU_PORTS 1, P_N_PORTS 5, P_N_CHANNELS 8 [s:7a12723f]. User manual 874-00028 says P_N_CPU_PORTS "Only 1 supported" vs delivered 3 (contradiction raised in two-SDMA Jira) [s:81abe79c].
- Clocks: switch core + MAC TX 125 MHz (gtx_clk / sw_core_clk, HW_CLOCK_PERIOD_NS 8 on Bumblebee); registers/MDIO 25 MHz (per_clk) on P-SoC; KB noted hw_config.h HW_CLOCK_PERIOD_NS 40 stale on P-SoC [static] [s:597f4964] [s:3037f299].

### 4.2 Switch frame path and register blocks
Frame flow (FrameFlow.html, RTL): RX MAC -> (MACsec) -> Frame Buffer System (FBS) -> Frame Parser -> Lookup (FDB / CB / QCI) -> TPU/Frame Classification -> Congestion Management (WRED) -> REU/FMR -> Egress Traffic Scheduler (ETS: TAS/CBS/ETS) -> FBS TX -> Frame Modification -> TX MAC [static] [hist:2026-09-22].

Register block offsets inside the switch window (723_0_005, CPU base 0x00ac0000 on P-SoC) [s:bb76c97c]:

| Offset | Block | Workstream file |
|---|---|---|
| 0x0000 (x2, stride 0x938) | d89_stream_dma_core (SDMA 0/1) | 04 |
| 0x1270 | d74_switch_core (CORE clr at 0x1280) | 05/06 |
| 0x12a0 | d74_frame_parser (CFG_PCP 0x12d0, CFG_HASH 0x12e8, CFG_HASH_SID 0x12ec, MASK_BITS 0x12f0, MASK_BYTES 0x1300, CFG_CPU_PORT 0x1310, CFG_TRAP_LLC_1 0x1378) | 05/06 |
| 0x13a8 | d74_fdb_lookup_engine (PORT_MASK 0x13ac, BANK_SWITCH 0x13c4, FLOOD_CONTROL 0x13c8, AGING_ADDR 0x13e4) | 05 |
| 0x13f4 | d74_cb_lookup_engine (CONFIGURATION 0x13f4, BANK_SWITCH 0x13f8 .. EXECUTE 0x1408) | 06 |
| 0x140c | d74_qci_lookup_engine (cfg_sti_table) | 06 |
| 0x1410 | d74_traffic_policing_core (cfg_tpu 0x1410, cfg_null_stream 0x1414..0x1420) | 06 |
| 0x1424 | d74_stream_instance_tables (SP 0x1424-0x142c, SFI 0x1430/34, SGI 0x1438, FMI 0x143c-0x1448) | 06 |
| 0x144c | d74_stream_filter_statistics | 06 |
| 0x1468 | d74_gate_processing (GCL_OP_CTRL 0x1468 ..) | 06 |
| 0x14c8 | d74_frame_classification (CFG_FC_PCP2TC 0x14c8, TC2FT 0x14e0) | 06 |
| 0x14f8 | d74_congestion_management | 06 |
| 0x16f8 / 0x1700 / 0x1720 | REU core / instance tables / stream statistics (FRER) | 06 |
| 0x1758 | d74_forward_mode_resolution (CONTROL 0x175c, CTF_RECEPTION 0x1760, PORT_STATE 0x1764, PORT_SPEEDS 0x1768, MIRROR_PORT 0x1780, MIRROR_RX 0x1784) | 06 |
| 0x1790 | d74_ets | 06 |
| 0x17d8 | d74_cbs | 06 |
| 0x1868 | d74_tas | 06 |
| 0x1ad8 | d74_frame_buffer_system | 05 |
| 0x1b08 | d74_rx_ports_layer (MAC_CONF MFS) | 03 |
| 0x1b44 / 0x1e44 / 0x2444 | ingress / queue / egress statistics control | 06 |
| 0x2504 / 0x253c | d74_tss_main / tod_main | 06 |
| 0x2740 / 0x2748 | MACsec (out of scope) | - |
| 0x3420 / 0x342c / 0x344c | d74_tx_mac / c22_mdio x3 / c2x_gbl (moved from 0x2b90-0x2bbc in 874_3_007 headers) | 03 |

Note: regmap HTML of 723_0_006 places some blocks at other absolute addresses (e.g. qs_stat_control 0x2248; cfg_null_stream 0x17bc; cfg_cpu_port 0x16a0) than the in-tree headers; layout same, base differs (unclear) [s:5c21a78a] [s:ed329670].

### 4.3 SDMA (Stream DMA, d89)
- Not a general DMA: moves frames between CPU memory ring queues and switch CPU ports [hist:2026-09-02].
- 2 instances (SDMA 0 = switch port 4, SDMA 1 = port 5), 64 queues each; queue index = port + tc * 8 (AVV_SDMA_Q_INDEX(port,tc)); per-instance MSIX_IRQ_ENABLE_EGRESS 0x918 / INGRESS 0x920; HW_WRITE_PTR base 0x100, SW_READ_PTR base 0x0 (write-only), INGRESS_BASE_ADDR 0x200, SW_WRITE_PTR 0x400 (write-only); pointers in 8-byte units; descriptors 8 B {frame_len_1, res, frame_len_2, res}, 8-byte aligned; queue base 128-byte aligned; internal 128-byte aligner blocks [s:42991a6a] [s:597de286] [s:81abe79c].
- Ingress drop threshold P_IGR_DROP_THRESHOLD = 1024 words (8 KiB); queues must be > 8 KB + one frame (16 KB used) [m:sdma-ingress-queue-must-exceed-8k].
- Ingress interrupt is a 1-clock pulse per HW_WRITE_PTR write (APLIC sources 600/601, logical 609/610); needs EDGE_RISING [m:sdma-ingress-irq-is-pulse].
- Details: 04_ws_avv_sdma.md; bugs in 08_findings_rtl_bugs_catalog.md.

### 4.4 Port map

| Switch port | Function | On boards | Evidence |
|---|---|---|---|
| 0 | Ethernet MAC 0 | PHY wired; AVV_TEST_PORT_2 (forwarding sink / second PC port) | [s:42991a6a] |
| 1 | Ethernet MAC 1 | PHY wired; AVV_TEST_PORT_1 (PC-facing ingress) | [s:42991a6a] |
| 2 | Ethernet MAC 2 | no PHY on proFPGA board; ZeBu has a 3rd PHY model | [static] |
| 3 | CPU slot 0 = p8 CAN/1722 gateway | echoes multicast by default | [m:can-gateway-echoes-multicast] |
| 4 | SDMA 0 (CPU port; CFG_CPU_PORT 0x10) | default board CPU port | [m:flood-to-cpu-override-port5] |
| 5 | SDMA 1 (= P_N_PORTS-1) | hard-wired target of to-CPU override and PORT_STATE exemption | [m:flood-to-cpu-override-port5] |

- P_N_USED_ETH_PORTS = 2 (P_N_BOARD_ETH_PORTS) unless CCO_CFG_LIMIT_USED_ETH_PORTS=0 [s:5e6a71a7].
- AVV CPU port history: SDMA instance 0 -> 1 on 2026-11-18 [c:d4058ec2] -> back to 0 on 2026-12-04 [c:dfdbb4d8] -> derived from CCO_CFG_SDMA_MGMT_INSTANCE_IDX (CCO_MGMT_CPU_PORT) 2026-12-09 [c:7804af84].
- PHY wiring: proFPGA daughter card EB-PDS-GBITETHERNET-R1 with two TI DP83865DVH PHYs; MDIO address 1 per port in KB 2026-10-30 (HW_PHY_ADDRS {1,1,1}, bus {0,1,2}); later hw_config.h {1,3,1} on buses {0,0,2} (port 1 PHY at addr 3); straps RGMII_SEL=1,1 (changed from 0,0 on 2026-10-22), .prj vs .cfg strap mismatch noted on btc804 [static] [s:95dc7d36] [s:854803da].
- PHY ID DP83865 0x20005c7a mask 0xfffffff0 (ZeBu model 0x2000_5C70) [s:621eb77e] [s:95dc7d36].

### 4.5 Platforms, boards, hosts

| Name | What | Access / notes | Evidence |
|---|---|---|---|
| mipsbtc804 (btc804) | proFPGA MB-4M-R3 + FM-XCVU19P-R1 (xcvu19p-fsva3824-2-e), MMI64 TCP 10.191.76.151; Vivado Lab 2022.2; lock tool fpga_lock/fpga_ctl; FRQ at :8000 (runs 5663-6161 range Oct-Nov); Python 3.6; PC NIC enp0s20f0u13 | ssh amalviya@mipsbtc804.mipstec.com; rules: ask before programming, always lock, never force-release, close only own UART | [static] [m:fpga-board-run-rules] |
| mipsbtc805 (btc805) | proFPGA board used for R-SoC runs from early Nov; FRQ http://mipsbtc805.mipstec.com:8000 (runs 690.. 2659); partner PC NICs enp44s0 (84:47:09:38:d7:2d, port 1), enp45s0, USB enx7cc2c63f17c3 / enx7cc2c63f088d; UART1 /dev/ttyUSB1 9600; automation copy /srv/nfs/avv_automation; Python 3.10 | ssh from Claude often denied (publickey) | [s:bb76c97c] [s:8359bddf] |
| mipsbtc803 | FRQ for ZeBu at http://mipsbtc803.mipstec.com:3198 (pipelines bb_zebu_mram0, rsoc_sram0, rsoc_mram0) | cannot drive host automation | [s:846d40ca] [s:95dc7d36] |
| mipseph801..804 | ZeBu EP1 hosts; 801 modules U0.M0/M1, 802 U0.M2/M3, 803 U0.M4/M5, 804 U0.M6/M7; one emulation per host | campaign used mipseph802 U0.M2; csh login shell | [s:846d40ca] [s:404818df] |
| ZCU102 | Comcores reference platform (Cortex-A53) | Comcores repro attempts | [s:854803da] |

FRQ pipelines (btc805): rsoc_nw_0.4.1_sram (id 3), rsoc_mram (9), rsoc_nw_0.4.1_rom (5), rsoc_nw_0.4.1_tcm (8), ravendrive_mram (2), rsoc_v0.4.1_mram0 [s:95dc7d36] [s:ed329670].

### 4.6 Memory map (Bumblebee unless stated)
- SRAM_0 0x10000000 512 KB, SRAM_1 0x10080000 512 KB (SRAM_1 must be powered: PWR12 0x00800130, IP23 0x008005b8); tests_avv links to SRAM (corvi_sram.ld), SRAM_0 uncached for AVV (SOC_SRAM0_CACHEABLE=0, pmacfg0=0x202) [s:597de286] [s:95dc7d36].
- MRAM_0 0x40000000 (corvi_mram.ld default __nvm_origin 0x60000000 needs defsym) [s:ed329670].
- DTCM 0x02100000, UTCM 0x02200000 (SOC_CORVI_BASE 0x02000000 + 0x100000/0x200000), 256 KiB each [s:82684f90] [s:a393efbf].
- UART1 0x00A81000; LLP BIU enable 0x0238D928 (=2, done by Unity test_framework_init) [s:82684f90] [s:7a12723f].
- P-SoC: SRAM 1 MB at 0x10000000 (earlier 0x04000000 per fpga-run-flow vectable notes), vectable = ORIGIN>>2 (SRAM 04000000, MRAM 18000000, ROM 06000000) [m:fpga-run-flow].
- R-SoC Ethernet subsystem base 0x00BC0000 per eth_100m KB (P-SoC 0x00ac0000) (medium confidence) [static].

## 5. RTL releases (Comcores 1G_TSN_SWITCH_SUBSYSTEM_SRC_*)

| Release | Date / rev | Where | Notes | Evidence |
|---|---|---|---|---|
| 722_0_003 | (KB lists "723_0_003" 2026-07-16 rev 0x7860b118 as the "722" bitfiles; naming unclear) | ~/Releases/old_release/1G_TSN_SWITCH_SUBSYSTEM_SRC_722_0_003 | board RTL until 2026-10-26; FDB BANK_B lookup bug, disabled-queue park, no not-ready drop | [m:fdb-722-lookup-ignores-bank-b] [static] |
| 723_0_004 | 2026-09-11, 966c6210 | ~/Releases/new_release/swp-comcores-rtos/1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_004 | first RTL read by intern (from 2026-09-22); fixes CS-3577/3550/3569/3566/3553/3578/3559 | [static] [hist:2026-09-22] |
| 723_0_005 | 2026-09-25, d6c06efa | ~/Releases/1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005 | board RTL from 2026-10-26 (bitfile "..._tsn_005_release"); BB1.0 release; basis of most findings | [m:fpga-run-flow] [s:3e095106] |
| 723_0_006 | manual rev 1.11 2026-11-05 | ~/Releases/1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_006 | fixes queue-reset corruption (rebase flag), LLC rule 2 (CS-3611), trap docs; register 0x940 drop threshold | [s:854803da] [s:5c21a78a] |
| 723_0_007 | not delivered to intern's board | (dev PR #67 "10baset1s021-integrate-tsn007") | expected fixes CS-3671, CS-3672, CS-3705; candidate BB2.0 | [s:3e095106] [s:5141513f] |

## 6. Software (driver) releases

| Release | Use | Evidence |
|---|---|---|
| 1GTSNSWITCH_SW_SRC_874_3_006_MIPS | integrated via PR #49 (2026-11-11); intern commit c8736c95 | [static] |
| 874_3_007 | integration branch feat/integrate-rel-874_3_007 (~2026-10-26); register test fix 423a9295; regmap base mismatch Jira | [static] [hist:2026-10-27] |
| 874_0_007 | AVV ported in feat-avv/integrate-rel-874_0_007 (8f88013d, 2026-11-02) | [static] |
| 874_3_008 | Comcores asked to retest with it; git tag 1GTSNSWITCH_SW_SRC_874_3_008_MIPS; P-SoC 006 retest Jira | [s:854803da] [s:5c9c9412] |

## 7. Environment and toolchain

- Toolchain: ~/tools/riscv-elf/v3.12 (riscv32-mti-elf-gcc 15.2.0), march rv32imafd_zba_zbb_zbs_zicond, ABI ilp32d (uint32_t = long unsigned; %lu on uint64_t wrong) [hist] [s:32545721].
- Build: CMake presets tests_baremetal, tests_avv (Release), tests_avv-debug (Debug), 1g_switch_freertos; e.g. `cmake --preset tests_avv -DTOOLCHAIN_DIR=~/tools/riscv-elf/v3.12/ -DCONFIG_PLATFORM=bumblebee`; later 3 ELFs tests_avv_all / tests_avv_bench_sram / tests_avv_bench_tcm [c:aa1c589a] [m:check-cmake-platform-before-frq].
- Test framework: Unity fixture (built with UNITY_EXCLUDE_SETJMP_H, so TEST_FAIL+TEST_ABORT, failed asserts do not abort), UNITY_SUPPORT_64; logs TEST_LOG_ERROR/INFO/DEBUG (Release strips INFO/DEBUG; 128-byte buffer) [m:avv-prints-test-log-info] [s:95dc7d36].
- PC side: Python + scapy 2.5.0 (raw sockets), tshark (4.6.6 on btc805), Linux pktgen (/proc/net/pktgen), nmcli/ip/sysctl NIC quieting [s:0054ba76] [s:a93c1454].
- FPGA: Vivado Lab 2022.2 Tcl (JTAG-AXI fast SRAM load via ~/automation_scripts/elf_to_axi_tcl.py, ~8 s), minicom, FRQ REST API (/api/runs, /api/runs/<id>/uart/0.log, /api/uploads, X-FPGA-User header) [m:fpga-run-flow] [s:ed329670].
- ZeBu: emu_run.sh, bb_tb, kit venv (Python 3.12 + scapy 2.5.0), `-u 156` UART divisor (1.5 MHz / 9600) [s:95dc7d36].
- No network for pip/npm (PEP 668 + corporate SSL inspection); stdlib-only xlsx/pptx/docx/pdf handling; Windows PowerPoint/Word COM via powershell.exe for rendering [m:pptx-generator-no-deps] [m:pdf-read-nodeps-skill].
- AI tooling: Claude Code (models switched often via /model; Fable/Opus/Haiku; Copilot used before Claude, from at least July) — see 12_ai_tooling_and_working_style.md [s:31342f03].

## 8. Repositories and key directories

| Path | Content | Evidence |
|---|---|---|
| ~/work | git repo swp-sdk-ravendrive-nw (remote git@github.com:MIPS/swp-sdk-ravendrive-nw.git; remote comcores = MIPS/swp-comcores-rtos); integration branch dev (origin/main stale 2026-06-02); intern branch feat/avv_switch HEAD 7275199e | [static] |
| ~/work/tests/tests_avv/{src,inc,scripts,docs} | AVV suite (avv_main.c, avv_eth_common.c, avv_automation.c, avv_sdma_egress/ingress.c, avv_fdb.c, avv_learning.c, avv_trap.c, avv_vlan.c, avv_fmr.c, avv_statistics.c, avv_psfp.c, switch_benchmark.c; scripts/test_automation.py + .sh; docs/avv_known_issues_722.md, trap_debugging.md); ~12.3 k lines | [static] |
| ~/work/tests/tests_baremetal, tests/tests_manual | PHY, SRAM, misc, register R/W suites; manual PHY loopback/link-down | [static] |
| ~/work/middleware/diag_test | diag_test shell commands (bringup.c, diag.c, phy.c) | [static] |
| ~/work/third_party/drivers/cco874 | Comcores driver (cco_*.c, tsn/qci.c, tsn/fmdb.c, phys/ti_dp83865.c, config/cco_config.h, regmaps) | [static] |
| ~/work/bsp/product/soc/bumblebee, bsp/profpga_18gb/inc/hw_config.h, bsp/product/m8500/config/corvi_*.ld | SoC/board config, linker scripts | [s:ed329670] |
| ~/Releases/ (old_release, new_release, 723_0_005, 723_0_006, release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx1) | RTL drops, manuals, bitfile docs | [static] |
| ~/bitfiles | local bitfiles + ZeBu kit copy bb_emu_kit_v0758_20261126 | [static] |
| ~/test_plans/BB_SDK_AVV.xlsx (+ .bak-*), BB_AVV_NW.xlsx, RD_NW_SDK_AVV_Plan.xlsx; ~/BB_SDK_AVV/ (older copy) | test plans | [static] |
| ~/Notes (git) | switch design notes FDB.md, SDMA.md, FrameParser.md, FMR.md, RX_PORT_LAYER.md, Claude_ref_files/*.yaml | [static] |
| ~/claude | knowledge base (README, 01..05, eth_100m_knowledge_base.md, 100m_test_matrix.md, fpga_run.md, zebu_avv_run.md) + work-repo/.claude/skills | [static] |
| ~/claude_adarsh | handover bundle (memory, transcripts, skills, KB, zebu, tools, templates) | [s:315c4246] |
| ~/some_imp_files (formerly ~/work/files_to_remove) | kt.md, jira.md, pr.md, psfp_design.md, psfp_test_case.md, statistics.md, zebu_auto/, logs | [s:5e6a71a7] [static] |
| ~/docs | TSN_AVV_FEATURES.md, queue_drop_count_reasons.md, SDMA_RX_THROUGHPUT.md, cmd.md, Internship_Work_Summary.md, PPT_Outline.md, bb_ep1_design.html | [static] |
| ~/automation_scripts (git) | elf_to_axi_tcl.py, UART logs | [static] |
| ~/zebu_logs/2026-12-1{4,5,6} | ZeBu campaign records | [static] |
| ~/presentations, ~/Adarsh_Shared | decks/reports (company final deck, college decks/reports, side tasks) | [static] |
| ~/.claude/projects/-home-amalviya-work/memory | Claude memory (54 topic files + MEMORY.md) | [static] |
| ~/.claude/history.jsonl | 4,614 typed prompts 2026-07-17..12-30 | [hist] |
