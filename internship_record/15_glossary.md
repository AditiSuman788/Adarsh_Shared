# Glossary of acronyms and project terms
scope: acronyms, IP block names, registers, platform/host names, tools, release names and project jargon used in the internship record, each with its project-specific meaning (Comcores 1G TSN switch on BumbleBee, MIPS/GF 2026).
see_also: 00_INDEX.md, 01_profile_and_context.md, 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 07_ws_infra_automation_runs.md, 08_findings_rtl_bugs_catalog.md, 13_achievements_metrics_skills.md

Register offsets are offsets inside the switch subsystem window (CPU base `0x00ac0000` on the FPGA builds) as used by the in-tree regmap headers for 723_0_005, unless stated otherwise. The 723_0_006 HTML register map uses a different base for some blocks (e.g. cfg_cpu_port 0x16a0, cfg_null_stream 0x17bc, qs_stat_control 0x2248).

## A. Organisations, products, people roles

| Term | Meaning in this project |
|---|---|
| MIPS | MIPS, a GlobalFoundries company (acquired by GF Aug 2025); employer. RISC-V processor IP (Atlas P8700, S8200, M8500, I8500). |
| GF | GlobalFoundries. Internship letter / payroll entity; deck template "GF Confidential - Need to know". |
| Comcores | Third-party IP vendor of the 1G TSN Switch Subsystem and the cco874 driver. Tickets in Comcores Jira project "CS" (e.g. CS-3647). Contacts: Christopher (support), Carlo Meroni, Javier. |
| BumbleBee / BB | MIPS automotive MCU SoC that integrates the TSN switch ("Eth. Switch w/ DMA, 3x RGMII"). BB1.0 = 723_0_005 RTL (known bugs); BB2.0 = later RTL (723_0_006/007). |
| RavenDrive / RD | MIPS SDK and earlier platform; repo `swp-sdk-ravendrive-nw`; `CONFIG_PLATFORM=ravendrive` selects the RavenDrive (P-SoC) build. |
| R-SoC | "Real" BumbleBee SoC image on proFPGA (bitfile `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx`, Bumblebee v0.75.7.0, 10 MHz SoC clock). Column D of the test plan. |
| P-SoC | "Pseudo-SoC" FPGA platform (RavenDrive-based, 25 MHz CPU; bitfiles `rd_1c_4vc_cc_..._tsn_005_release`, `CL5133103_rd_1c_4vc_cc_tsn_723_0_006_10base_t1s_022_20261119`). Column C. |
| ZeBu | Synopsys ZeBu EP1 emulator running BumbleBee v0.75.8.0 (kit `bb_emu_kit_v0758_20261126`, hosts mipseph801/802/803/804). Column E. |
| zfsoc | ZeBu FPGA-SoC release naming (zfsoc_v0.4 -> zfsoc_v0.5 = Bumblebee v0.75.8.0 emulator). |
| HAPS | Synopsys FPGA prototyping platform listed as a column on the bitfile-releases Confluence page (not used by Adarsh). |
| Networking team | MIPS team owning the Ethernet switch IP integration; Adarsh was an intern in it. |
| Mentor / Manager | Mentor Swapnil Agarwal/Agrawal (`sagrawal-mips`); Reporting Manager Prasad Jondhale. |
| MNIT | Malaviya National Institute of Technology Jaipur; Adarsh's college (B.Tech EE, roll 2023UEE1046). |

## B. IP blocks and module prefixes

| Term | Meaning |
|---|---|
| c23 / 1G_TSN_SWITCH_SUBSYSTEM | Comcores 1G TSN Switch Subsystem top (`c23_1g_tsn_switch_subsystem.sv`): switch core d74, Stream DMA d89 x2, MDIO c22 x3, GBL c2x, xMII converters, PCS, CAN gateway p8, MACsec. |
| d74 | Prefix of the 1G TSN switch core modules (`d74_frame_parser`, `d74_fdb_lookup_engine`, ...). |
| d89 / SDMA | Stream DMA engine (`d00089_stream_dma`) moving frames between memory queues and switch CPU ports. Two instances (SDMA 0 = switch port 4, SDMA 1 = port 5), register stride 0x938. Not a general-purpose DMA. |
| c22 / MDIO | MDIO master block (`c22_mdio_top.sv`), at 0x342c (moved from 0x2b9c in 723_0_005). MDC 200 kHz on R-SoC. |
| c2x_gbl / GBL | Global config block (0x344c): cfg_eth_ports mode_sel (GMII/RGMII/MII/RMII) and rate_sel per port. |
| p8 / CAN gateway | p8 CAN/IEEE 1722 gateway attached as switch port 3 (a CPU-type port); by default accepts every multicast/broadcast and echoes it back (CS-3678). |
| xMII converter | `i7_xmii_converter.sv`: converts internal GMII to RGMII/MII/RMII per GBL. |
| cco874 | Comcores software driver for the switch (`third_party/drivers/cco874`); releases `1GTSNSWITCH_SW_SRC_874_3_00X_MIPS` (874_3_006, 874_3_007, 874_3_008; also 874_0_007). Library target `cco874_baremetal`. |
| cco_api | Driver public API layer (`cco_api_fdb_insert`, `cco_api_match_rule_add`, `cco_api_filter_set_enable`, `cco_api_dma_reset_queue`). |
| sdma_hal | Driver HAL for SDMA queues (`sdma_hal_init_queue`, `sdma_hal_send_frame`, `sdma_hal_recv_frames`, `sdma_hal_reset_queue`). |
| Frame parser | `d74_frame_parser` (0x12a0): VLAN/AFT/PVID (CFG_VLAN), QinQ TPID (CFG_QINQ), PCP regeneration (CFG_PCP 0x12d0), FDB hash config (CFG_HASH), stream-ID hash (CFG_HASH_SID 0x12ec, MASK_BITS 0x12f0, MASK_BYTES 0x1300), trap rules, CFG_CPU_PORT (0x1310), VID2FID. |
| Lookup engine | `d74_switch_lookup_engine` + `d74_fdb_lookup_engine` (0x13a8): FDB lookup, learning, flooding (PORT_MASK 0x13ac, FLOOD_CONTROL 0x13c8), BANK_SWITCH 0x13c4, aging (AGING_ADDR 0x13e4). |
| FMR | Forward Mode Resolution (`d74_forward_mode_resolution`, 0x1758): chooses cut-through vs store-and-forward, applies PORT_STATE disable_forwarding, mirroring. Registers ID 0x1758, CONTROL 0x175c (ctf_enable[7:0], config_mode[8], ctf_start_words), CTF_RECEPTION 0x1760, PORT_STATE 0x1764, PORT_SPEEDS 0x1768, MIRROR_PORT 0x1780, MIRROR_RX 0x1784. |
| FBS | Frame Buffer System (0x1ad8): 1024 cells x 64 B = 64 KB frame buffer. |
| ETS | Egress Traffic Scheduler (0x1790; TAS 0x1868, CBS 0x17d8 inside). Also used loosely for "egress traffic scheduler" in queue-statistics semantics. |
| Frame classification | `d74_frame_classification` (0x14c8): CFG_FC_PCP2TC (PCP -> traffic class), CFG_FC_TC2FT 0x14e0 (TC -> frame type; AVV sets 0x22222222 = Express). |
| CMU / Congestion management | `d74_congestion_management` (0x14f8): WRED tables; not initialised by AVV. |
| REU | Replication/Elimination Unit for FRER (`d74_reu_core` 0x16f8, instance tables 0x1700, stream statistics 0x1720). |
| RX ports layer / RX MAC | `d74_rx_ports_layer` (0x1b08, MAC_CONF with MFS, MAC_STATUS); RX MAC checks FCS, undersize/oversize. |
| TX MAC | `d74_tx_mac` (0x3420; TX_CTRL with TX_UNDERFLOW bit 8). Always appends FCS. |
| TSS | Timestamp Sub-System (`d74_tss_main`, 0x2504; TS_FIFO_OP 0x2524): per-port PTP event timestamping. |
| ToD / tod_main | Time-of-day block (put RAM 0x253C, get 0x25BC, inc 0x263C): 8 x 96-bit clocks (48 s + 32 ns + 16 frac). |
| IS / ES / QS statistics | Ingress statistics 0x1b44 (16 counters/port, mem 0x1cc4), egress statistics 0x2444 (4 counters/port), queue statistics 0x1e44 (48 rows = 6 ports x 8 TCs: enqueued, drop, dequeued). STAT_CONTROL bit0 err_clear, bit1 clear_all; STAT_STATUS stat_err, stat_full. |
| SWITCH_CORE | `d74_switch_core` (0x1270): CORE.clr at 0x1280 (no internal effect; drives unconnected aclr_o), GMII_RX/GMII_TX/AXI clr bits. |
| AXI2IP | `d74_axi2ip` register bridge; times out after 128 mgmt clocks. |
| CPU port | Switch port that connects to software (ports 3-5; board CPU = SDMA port 4 or 5 depending on CCO_CFG_SDMA_MGMT_INSTANCE_IDX). Frames from a CPU port skip FDB lookup. |
| Port map (723_0_005) | Ports 0-2 Ethernet MACs (0 and 1 have PHYs on the proFPGA board), 3 CAN gateway, 4 SDMA 0, 5 SDMA 1. P_N_ETH_PORTS 3, P_N_CPU_PORTS 3, P_N_PORTS 6, P_N_TCS 8, P_N_QS 64. |

## C. TSN / Ethernet standards and terms

| Term | Meaning |
|---|---|
| TSN | Time-Sensitive Networking (IEEE 802.1 suite). |
| AVV | Architecture Validation & Verification: the pre-silicon test campaign of SoC IPs; also the name of the test suite `tests/tests_avv` and test IDs `SDMA_AVV_NNN` / `SWITCH_AVV_NNN`. |
| L2 | Layer-2 (Ethernet) switching: forwarding by MAC/VLAN. |
| FDB | Filtering/Forwarding DataBase: MAC+FID -> port mask. Comcores FDB = 2 banks (A/B) x 2 hash tables x 256 buckets + 4-entry CAM = 516 entries per bank set. |
| Bank A / Bank B | Two FDB copies; SW writes the inactive bank (BANK_WR) while HW reads the active one (BANK_RD); switch with BANK_SWITCH. 722 ignored BANK_B on lookup (bug). |
| CAM | Content Addressable Memory cache of 4 entries; bank-independent; FLUSH does not clear it. |
| Cuckoo hashing | Two-table insert with up to 10 relocations (driver), CAM fallback. |
| rj65 / rj66 / rj69 / rj70 | Comcores LFSR-matrix hash functions: rj65/rj66 for FDB table 0/1 (65/66-bit keys), rj69/rj70 for CB/FMDB stream-ID tables. "Simple" hash = XOR fold / bit slice (debug mode). |
| htype | 4-bit hash salt XORed into the key (16 variants), not an algorithm selector. |
| FID / VID2FID | Filtering ID; VID -> FID mapping table (CFG_VID2FID); with simple hash the FID does not affect the bucket but is part of the match key. |
| Learning FIFO | 16-deep FIFO of learned SA events (LEARN_FIFO, LEARN_OUT0/OUT1); CPU-port ingress never learns. |
| Aging / seen bit | Bitmap (17 x 32-bit words) set on SA hit; two aging banks (age_bank). |
| Flooding | Sending unknown-unicast/multicast/broadcast to the flood vector = ~PORT_MASK minus ingress; master gate FLOODING_EN also gates broadcast. |
| I/G bit | Individual/Group bit of the MAC (bit 40 of key): 1 = multicast/broadcast. |
| PVID | Port VLAN ID assigned to untagged (and, per 802.1Q, priority-tagged) frames. Comcores 005 keeps VID 0 for priority-tagged frames (CS-3705, fixed in 007). |
| AFT | Acceptable Frame Types per port: untagged-only, tagged-only, admit-all (0x3). |
| Priority tag | 802.1Q tag with VID 0 (carries PCP only). |
| PCP / DEI | Priority Code Point (3 bits) / Drop Eligible Indicator (1 bit) of the VLAN tag. |
| TPID | Tag Protocol Identifier (0x8100; 0x88A8 for S-tag); set by CFG_QINQ. |
| QinQ | Double VLAN tagging (802.1ad). |
| V_TAGGED / TAG_PRI | Egress port modes in CFG_VLAN_TXP: tagged port (removes tag when VID == P_VID), priority-tag port (sends VID 0), untagged. |
| Trap | Frame-parser rule that redirects matching frames to a destination (usually CPU): EtherType (4 slots), MAC (2), LLC (2, only slot 1 works), VLAN (per port), TRAP_ALL. |
| LLC / DSAP / SSAP | IEEE 802.2 Logical Link Control header in 802.3 length frames; Destination/Source Service Access Points (0xAA SNAP, 0x42 STP, 0xF0 NetBIOS). |
| CTF | Cut-Through Forwarding: frame transmission starts after CTF_START_WORDS (min 3 x 8 B) instead of after full reception. Allowed only if ingress speed >= egress speed. |
| S&F / SAF | Store-and-Forward: frame fully received and FCS-checked before transmission (Comcores default when CONFIG_MODE=0). |
| Mirroring | FMR copies RX (by ingress port) or TX (by destination port) traffic to MIRROR_PORT; one copy per frame even if RX and TX both match. |
| FCS / CRC | Frame Check Sequence (4-byte CRC-32). Ethernet byte counters include it; SDMA/CPU counters do not. |
| MFS / MTU | Maximum Frame Size in MAC_CONF (MTU + 22 by driver; default 1522); Linux MTU (1500, USB NICs cannot exceed). |
| Runt / undersize | Frame < 64 B including FCS. |
| RMON | Remote Monitoring statistics style used by the ingress counters. |
| PSFP | Per-Stream Filtering and Policing (IEEE 802.1Qci): stream identification -> stream filter -> stream gate -> flow meter. |
| Qci | IEEE 802.1Qci = PSFP; Comcores "QCI lookup engine" (0x140c) holds the STI table. |
| CB / FMDB | 802.1CB stream identification; Comcores `d74_cb_lookup_engine` (0x13f4-0x1408) = FMDB ("Filter/Flow Match Database", stream handle database): 2 tables x 256 buckets + 4 CAM = 516 rules, entries {valid, handle 8, sub-hash 32}, no banking, key itself not stored. |
| Stream handle | 8-bit ID returned by CB lookup (256 handles). |
| Sub-hash | 32-bit fold of the masked key stored in each CB entry; RTL always uses the table-0 (69) fold for all tables and CAM. |
| Match mask | Global mask over the first 144 frame bytes selecting key bits (mask_bits bytes 0-15 bit-level, mask_bytes 16-143 byte-level); max rule 48 B in the API. |
| STI | Stream Identification table in the QCI engine: {PCP, handle} -> {SFI_ID_VLD, SFI_ID}; 2048 rows, write-only, no wildcard. |
| SFI | Stream Filter Instance (256): SGI_ID, FMI_ID, MAX_SDU_SIZE (14 bits), SBDTOFE, FM_EN. Tables at 0x1430/0x1434. |
| SGI | Stream Gate Instance (4): static state SGS, IPV, GCDTIRE/GCDTOEE; CFG_SGI_TABLE 0x1438. |
| FMI | Flow Meter Instance (16): CIR/EIR (only bits 31:15 used, ~0.93 x bytes/s per unit at 125 MHz), CBS/EBS (14-bit bytes), CF, CM, DOY, MAFRE; tables 0x143c-0x1448. |
| TPU | Traffic Policing Unit (`d74_traffic_policing_core` 0x1410); CFG_TPU.EN globally enables PSFP drops, metering and SFI counters. |
| SP table | Stream Parameter table (cfg_sp_table_1..3, 0x1424-0x142c, RO): 0x00040100 (256 SFI, 4 SGI), 0x00200010 (16 FMI, list max 32), 0x00200060 (cycle_max 96, interval_max 32). |
| GCL | Gate Control List: per-gate schedule entries (interval in 8 ns ticks, gate state, IPV, IOM); admin vs oper lists; GCL_OP_CTRL 0x1468 opcodes 0 GCL_WR, 1 CFG_SW, 2 GCL_RD; CFG_CH_ERR bit 30 only for invalid base time. |
| IPV | Internal Priority Value; IPV[3]=1 overrides PCP for queue selection. |
| IOM | IntervalOctetMax: per-GCL-entry byte budget. |
| SBDTOFE / GCDTIRE / GCDTOEE / MAFRE | Sticky-block flags: stream blocked due to oversize frame enable; gate closed due to invalid rx enable; gate closed due to octets exceeded enable; mark all frames red enable. |
| CF / CM / DOY | Coupling Flag (works only with CM=1 in RTL); Color Mode (color-aware); Drop On Yellow. |
| Null stream | Comcores-specific cfg_null_stream (0x1414) and cfg_null_stream_en (0x1418+): demotes PCP of unmatched frames; its "exempt" text (trapped/CPU) applies only to demotion. |
| Filter statistics | `d74_stream_filter_statistics` 0x144c-0x1464: filter_match, max_sdu_pass/drop, gate_pass/drop, fmi_drop; pass counters are equal in RTL (bug). |
| FRER | Frame Replication and Elimination for Reliability (IEEE 802.1CB); REU blocks; out of AVV scope except CB lookup. |
| MQPRIO | Multi-queue priority (PCP -> TC -> queue mapping) feature group in the TSN roadmap. |
| CBS / Qav | Credit-Based Shaper (IEEE 802.1Qav). |
| TAS / Qbv | Time-Aware Shaper (IEEE 802.1Qbv) gate schedule on egress. |
| Qbu / 802.3br | Frame preemption; 723 TC2FT reset 0 = preemptable, which never transmits while verify is disabled. |
| WRED | Weighted Random Early Detection congestion drop. |
| MACsec | IEEE 802.1AE link security (block 0x2740; out of scope). |
| PTP / gPTP / 802.1AS | Precision Time Protocol (IEEE 1588) / generalized PTP; switch stamps L2 PTP event frames (EtherType 0x88F7) only. |
| RFC 2544 | Benchmarking methodology used for throughput/latency plans. |
| ASD-STE100 | Simplified Technical English; requested style for PRs, Jira and Confluence pages. |

## D. SDMA terms

| Term | Meaning |
|---|---|
| Ingress / egress queue | Ingress = switch -> memory (RX); egress = memory -> switch (TX). 64 queues per instance, index = port + tc*8 (`AVV_SDMA_Q_INDEX`). |
| SW_WRITE_PTR / HW_READ_PTR | Egress producer (SW) / consumer (HW) pointers in 8-byte units. |
| HW_WRITE_PTR / SW_READ_PTR | Ingress producer (HW) / consumer (SW) pointers; SW_READ_PTR and SW_WRITE_PTR are write-only (reading jams/hangs the register port). |
| IN_FLIGHT_HW_READ_PTR | Egress pointer of data requested but not yet sent. |
| Descriptor | 8-byte header {frame_len_1, res, frame_len_2, res}; both lengths must match; frames 8-byte aligned; zero descriptor = end marker. |
| Q_READY | Per-queue enable (Q_READY_INGRESS/EGRESS). |
| HALT_Q_EGRESS | Halt vector set when SDMA rejects an egress descriptor; recovery procedure from Comcores (stop, wait in_flight == sw_write, reset). |
| MSIX_IRQ_INGRESS | Latched per-queue pending bit; clears only when SW_READ_PTR == HW_WRITE_PTR. Separate from the 1-clock interrupt pulse output. |
| Drop threshold | P_IGR_DROP_THRESHOLD = 1024 words (8 KB): ingress frame dropped silently if free space < 8 KB; AVV queues must be 16 KB. |
| Aligner / free pool | `d89_128byte_aligner`: 128-byte blocks; static start blocks 0..63 per queue plus free pool 66..126 (61 entries); single-queue reset duplicated a static block (CS-3647). |
| TCM / DTCM / UTCM | Tightly-coupled memories of the CORVI core (SOC_DTCM_BASE = 0x02100000, SOC_UTCM_BASE = 0x02200000, 256 KiB each); AVV_SDMA_BUF_IN_TCM=1 puts queues there. |
| SRAM_0 / SRAM_1 | Two 512 KB SRAM banks at 0x10000000 / 0x10080000; SRAM_1 needs power-up (CPRSS); ZeBu powers it only if the ELF has file bytes there. |

## E. Platforms, hosts, tools

| Term | Meaning |
|---|---|
| btc804 / mipsbtc804.mipstec.com | proFPGA VU19P host (bitfile share /home/nalex/work_share, fpga_lock/fpga_ctl, Vivado Lab, P-SoC runs, early FRQ at :8000). |
| btc805 / mipsbtc805.mipstec.com | R-SoC proFPGA board host; FRQ server http://mipsbtc805.mipstec.com:8000; partner PC NICs enp44s0 / enx7cc2c63f17c3 / enx7cc2c63f088d; PC automation at /srv/nfs/avv_automation. |
| btc803 / mipsbtc803:3198 | FRQ instance for ZeBu jobs (no host-script support). |
| mipseph801-804 | ZeBu hosts (modules U0.M0..M7; one emulation per host). |
| FRQ | FPGA Run Queue: web/REST service (author sasaha) that uploads ELFs, programs, runs pipelines and captures UART (`/api/runs/<id>/uart/0.log`, X-FPGA-User header). Runs end on timeout after the Unity summary. |
| Pipeline | FRQ boot recipe, e.g. `rsoc_nw_0.4.1_sram`, `rsoc_v0.4.1_mram0`, `bb_zebu_mram0`. |
| proFPGA | ProDesign FPGA prototyping system (MB-4M-R3 + FM-XCVU19P-R1, Ethernet card EB-PDS-GBITETHERNET-R1 with two DP83865 PHYs; straps in proFPGAbtc804_SingleVu19_config .cfg/.prj). |
| DP83865 | TI Gigabit Ethernet PHY (ID 0x20005c7a on board, 0x20005c70 ZeBu model); driver `phys/ti_dp83865.c`. |
| GMII / RGMII / MII | MAC-PHY interfaces; board ports work loss-free at 100M RGMII on R-SoC (10M RX not timed, 1G RX only), GMII 1G on P-SoC tsn_005. |
| CORVI | MIPS RISC-V core cluster in BumbleBee (la-corvi-vpx); CPU base 0x02000000. |
| CPRSS | BumbleBee power/reset subsystem controlling SRAM_1 power (PWR12, IP23). |
| APLIC / CLIC | RISC-V Advanced Platform-Level Interrupt Controller / Core-Local Interrupt Controller; SDMA ingress sources 600/601 (logical 609/610) must be EDGE_RISING. |
| STB | System timer block backing the RISC-V `time` CSR (TIME_COUNTER_FREQ_HZ); slow to read on rv32. |
| Unity | C unit-test framework (TEST_GROUP, RUN_TEST_CASE); built with UNITY_EXCLUDE_SETJMP_H so TEST_FAIL needs TEST_ABORT. |
| TEST_LOG_ERROR/INFO/DEBUG | SDK log macros replacing TEST_PRINTF (2026-12-02); Release build keeps ERROR only; LOG_BUFFER_SIZE 128. |
| Presets | CMake presets `tests_avv` (Release), `tests_avv-debug`; variants `tests_avv_all`, `tests_avv_bench_sram`, `tests_avv_bench_tcm`; `CONFIG_PLATFORM` = bumblebee / ravendrive / zebu. |
| test_automation.py / .sh | PC-side partner over UART1 (9600 baud on R-SoC): scapy sends/captures frames, pktgen/tshark benchmarks. |
| UART1 protocol | Board-PC handshake: `start automation`/`started`, `<test id>`, `ready`/`capture started`, frame request `<port>, <n>, <size>, <tc>, <vid>`, `return count[, <port>]`, `end test`, `nic setup/start/stop/capture`, `all tests finished`. |
| pktgen | Linux kernel packet generator (/proc/net/pktgen) for line-rate ingress. |
| tshark / capinfos | Wireshark CLI used to measure egress (-z io,stat,0). |
| emu_run.sh / bb_tb | ZeBu kit runner (options `--eth`, `--uart1-pty`, `--eth-host`, `-u 156`, `-c`, `-t U0.M2`, `--no-done`) and its testbench process; log bb_tb.log. |
| FW DONE | End marker `FW DONE <tests> <failures>` printed by tests_avv for ZeBu run termination. |
| ILA / VIO | Xilinx Integrated Logic Analyzer / Virtual I/O cores in the FPGA build. |
| Claude skills | update-test-plan, pdf-read-nodeps, avv-test-style, fpga-run, confluence-reader/writer, file-jira-ticket-proto, asd-ste100 (see 12_ai_tooling_and_working_style.md). |

## F. Release and artefact names

| Term | Meaning |
|---|---|
| 722_0_003 / "722" | Old RTL release folder `1G_TSN_SWITCH_SUBSYSTEM_SRC_722_0_003` (~/Releases/old_release; KB 01_rtl_releases.md calls the drop 723_0_003, 2026-07-16, naming unclear); board RTL until 2026-10-26. Note the bitfile name `rd_1c_4vc_cc_722_0_003_..._tsn_005_release` actually carries 723_0_005. |
| 723_0_004 | RTL drop 2026-09-11 (~/Releases/new_release); start of RTL-based answers. |
| 723_0_005 | RTL drop 2026-09-25; board RTL from 2026-10-26 (bitfile `..._tsn_005_release`) and in R-SoC/ZeBu; = BB1.0. |
| 723_0_006 | Later RTL (fixes CS-3647 etc.; documented trap priority CPU > TRAP_ALL > MAC > VLAN > EtherType > LLC). |
| 723_0_007 | Later RTL with fixes for CS-3671, CS-3672, CS-3705. |
| 874_3_006 / 874_3_007 / 874_3_008 / 874_0_007 | Comcores driver (software) drops integrated into the SDK. |
| release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx | R-SoC bitfile used Nov-Dec (10 MHz). |
| BB_SDK_AVV.xlsx | BumbleBee SoC AVV test-plan workbook (~/test_plans; SharePoint master). |
| AVV Findings page | Confluence 3571122483 "BB1.0 TSN Switch Subsystem IPs AVV Findings". |

## G. Project jargon and conventions

| Term | Meaning |
|---|---|
| Wire ID | Numeric/`switch_NNN`/`bench_NNN` string the board sends over UART1 to select the PC handler (regex `(?:switch_|bench_)?\d{3}`). |
| 99x reproducer | Bug-reproducer tests numbered downward from 999 (SWITCH_AVV_999/998/996/995, SDMA_AVV_997) that assert observed buggy behaviour and pass. |
| AVV_TEST_PORT_1 / _2 | PC-facing ingress port (1) / forwarding sink port (0). |
| AVV_CPU_PORT_IDX | Switch port of the board CPU = CCO_MGMT_CPU_PORT (SDMA instance per CCO_CFG_SDMA_MGMT_INSTANCE_IDX). |
| P_N_USED_ETH_PORTS | Number of Ethernet ports wired to PHYs on the board (2), vs P_N_ETH_PORTS (3) in the IP. |
| Column D / E | R-SoC FPGA result / ZeBu result columns of the test plan. |
| KT | Knowledge Transfer (handover) — kt.md, mentor's 10 must-cover points. |
| Temp commit | Squashed work-in-progress commit (9623b97f) later split into 13 commits. |
| Superseded belief | A finding later corrected (e.g. FMI CIR unit, PSFP exemption); final truth is in 08_findings_rtl_bugs_catalog.md. |
