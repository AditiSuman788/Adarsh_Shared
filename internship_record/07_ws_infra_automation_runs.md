# 07 Workstream: test infrastructure, PC automation, FRQ runs, platforms (R-SoC / ZeBu), builds, benchmarks, upstream integration
scope: Everything that is not a test of an IP feature itself: the PC-side automation partner and its UART protocol, board control on btc804/btc805, the FPGA Run Queue (FRQ) and the run history, the Bumblebee R-SoC port (clock, baud, SRAM/MRAM/TCM, caching), CMake presets/ELFs/log levels, regression YAML, throughput benchmarks, ZeBu EP1 bring-up and the agent-driven ZeBu campaign, Comcores upstream release integration and the related git work. Dates 2026-07..2026-12-30.
see_also: 01_profile_and_context.md (boards, people, releases), 04_ws_avv_sdma.md (SDMA tests that drove many infra fixes), 05_ws_avv_switch_l2.md, 06_ws_avv_fmr_stats_psfp.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md (Confluence pages ZeBu/test logs/benchmarks), 11_code_inventory_git_tests.md (branches, commits), 12_ai_tooling_and_working_style.md (skills, agents, board rules), 14_open_items_handover.md, 15_glossary.md

---

## 1. Summary

- Adarsh built and owned the PC-side automation that lets the AVV firmware on the FPGA ask a Linux "partner PC" (over UART1) to send frames with scapy, capture frames, count them and drive pktgen/tshark for benchmarks. It went from a stub (2026-10-13) to a 1405-line `tests/tests_avv/scripts/test_automation.py` + 76-line `test_automation.sh` [c:5d1fdd92] [c:0121f106] [s:42991a6a] [hist:2026-10-10].
- Board access moved from manual Vivado/minicom on btc804 (Oct) to the FRQ web service on mipsbtc805 (Nov-Dec); several hundred FRQ runs were analysed (run numbers 690..2659 on btc805; 5663..6161 on btc804 FRQ) [s:42991a6a] [s:621eb77e] [s:ed329670] [hist:2026-10-26].
- Platform ports: proFPGA P-SoC (RavenDrive, 25 MHz, 115200) -> Bumblebee R-SoC (bb_soc, 8 MHz then 10 MHz, 9600 baud UART1, 512K uncached SRAM_0, RGMII 100M) -> ZeBu EP1 (1.5 MHz, MDIO addresses 0..2) [c:d47834d7] [c:caa8a436] [c:16317905].
- Build system: `tests_avv` preset, Debug/Release/INFO variants, later 3 ELFs (`tests_avv_all`, `tests_avv_bench_sram`, `tests_avv_bench_tcm`), MRAM linker fix, TCM placement of SDMA queues [c:aa1c589a] [c:70300058] [s:5e6a71a7] [s:ed329670].
- Benchmarks: SDMA RX/TX throughput sweeps with Linux pktgen and tshark (bench_001, bench_002), published on Confluence page 3678602812; RX is CPU-bound on the 10 MHz core (about 6.8 kfps), TX about 1.1-1.2 kfps; DTCM queues + cached SRAM raise 64 B RX from 3.49 to 36.29 Mbit/s [s:0054ba76] [s:a393efbf].
- ZeBu: brought tests_avv up on ZeBu EP1 kit bb_emu_kit_v0758 (mipseph802), wrote zrun/zsel/zparse/zsummary/zxlsx tooling, ran a Haiku/Opus agent-driven campaign: 2026-12-14 82/94 switch tests pass, follow-ups SDMA 17/17 pass; overall ZeBu coverage reported as 68% [s:95dc7d36] [s:404818df] [s:845d97e4].
- Upstream: AVV ported to Comcores driver 874_0_007 / 874_3_007 and 723_0_005 register maps; rebases onto `dev` after team integrations of 874_3_006/874_3_007; the repo skill `comcores-upstream-integration` was authored by sagrawal-mips, not Adarsh [c:8f88013d] [c:4ec2f132] [s:2c0792e6] [s:5141513f].

---

## 2. Hosts, boards and services

| Item | Facts | Evidence |
|---|---|---|
| mipsbtc804.mipstec.com | Shared secure server with the proFPGA MB-4M-R3 + FM-XCVU19P-R1 board (xcvu19p-fsva3824-2-e), PHY card EB-PDS-GBITETHERNET-R1 with 2x DP83865DVH; Vivado Lab 2022.2; profpgascripts under /home/nalex/work_share; lock tool `fpga_lock/fpga_ctl` (later `/home/nalex/work_share/swp-profpgascripts/fpga_lock/fpga_ctl`); FRQ on btc804:8000 earlier | [s:0b20415d] [m:fpga-run-flow] static §4.1 |
| mipsbtc805.mipstec.com | R-SoC board used for almost all Nov-Dec runs; FRQ at http://mipsbtc805.mipstec.com:8000 (UI /ui/runs/<id>); partner PC NICs enp44s0 (84:47:09:38:d7:2d), enp45s0, USB adapters enx7cc2c63f17c3 and enx7cc2c63f088d; PC automation copy in /srv/nfs/avv_automation (venv, test_automation.py/.sh) | [s:bb76c97c] [s:8359bddf] |
| mipsbtc803.mipstec.com:3198 | FRQ instance for ZeBu jobs (/api/jobs, /api/zebu/jobs, /api/zebu/targets); pipelines bb_zebu_mram0 (id 5), rsoc_sram0 (7), rsoc_mram0 (8) | [s:846d40ca] [s:95dc7d36] |
| mipseph801/802/803/804 | ZeBu EP1 hosts; kit host_modules.conf: 801 U0.M0/M1, 802 U0.M2/M3, 803 U0.M4/M5, 804 U0.M6/M7; one emulation per host at a time | [s:846d40ca] [s:404818df] |
| FRQ owner | sasaha (paths /home/sasaha/.fpga_web, /home/sasaha/zebu_proto) | [s:621eb77e] [hist:2026-10-26] |
| Bitfile share | btc804 /home/nalex/work_share/SDK_proFPGA-KingV/bitfile/ (e.g. `rd_1c_4vc_cc_722_0_003_timing_clean_amostrap0_mram_fix_tsn_005_release` = RTL 723_0_005; `release_20261023_RSoC_NWK`; `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx`) | [m:fpga-run-flow] [s:854803da] |
| R-SoC bitfile in use Nov-Dec | `release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx` (Bumblebee v0.75.7.0, tag la-corvi-vpx-v0.1.0, CORVI CL5139119 1 core/4 harts, 10 MHz SoC clock, built from Comcores 723_0_005+2; "Ethernet: 100 Mb/s only (RGMII receive timed for 100 Mb/s)") | [s:597de286] [s:8359bddf] |
| Toolchain | ~/tools/riscv-elf/v3.12 (riscv32-mti-elf-gcc 15.2.0, march rv32imafd_zba_zbb_zbs_zicond..., ilp32d) | [hist:2026-07-17] [s:32545721] |

---

## 3. PC-side automation framework (UART1 partner)

### 3.1 History

| Date | Step | Evidence |
|---|---|---|
| 2026-10-10 | Plan: board runs a shell-like listener; Linux PC receives the test name over UART, captures frames and returns the count | [hist:2026-10-10] |
| 2026-10-13 | Stub `avv_uart_ctrl` API (send_test_id / get_rx_count / send_done) added to egress tests; removed 2026-10-15 as no-op stubs | [c:099ab57f] [c:32fd51ba] |
| 2026-10-16 | Python scripts in ~/automation_scripts; `avv_auto_ingress_send_frames(count,size,tc)` pulled from a colleague; test IDs on the wire | [hist:2026-10-16] |
| 2026-10-19 | "feat: add SDMA AVV automation scripts and PHY driver fixes" | [c:5d1fdd92] |
| 2026-10-24 | Separate btc804 copy because btc804 runs Python 3.6 and btc805 Python 3.10 | [c:205f4087] [hist:2026-10-24] |
| 2026-10-25 | Frame requests gain optional 4th field `vid` (VLAN group) | [c:15aba88b] |
| 2026-10-27 | "Update test_automation.py file with latest protocol changes" | [c:8d016470] |
| 2026-11-02 | One shared script replaces per-host copies | [c:0121f106] |
| 2026-11-05 | Dual-port: frame requests and `return count` carry the FPGA port; one capture thread per NIC; env AVV_ETH_IFACE_0 / AVV_ETH_IFACE_1 | [c:001693ee] [hist:2026-11-05] |
| 2026-11-14 | `AVV_AUTO_PORT_ALL = 255`, PC `PORT_ALL=255`, `send_frames_all_ports` (thread per NIC), own-SA capture filter | [s:42991a6a] |
| 2026-11-19 | Own-SA filter replaced by kernel BPF direction filter (`AsyncSniffer(filter="inbound")`) after the CAN gateway echo kept the same SA | [c:4dae9517] [s:a93c1454] |
| 2026-11-22..23 | Benchmark commands (pktgen) and `TEST_ID_RE` accepts `bench_`; PROGRAM_LIFETIME 300 -> 900 s | [s:42991a6a] |
| 2026-11-24..25 | `send_frames_all_queues` (16 threads = NIC x TC); capture socket `conf.L2listen(iface, filter="inbound")` with SO_RCVBUFFORCE 16 MB; `SO_RCVBUFFORCE = getattr(socket, "SO_RCVBUFFORCE", 33)` for Python 3.12 | [s:32545721] |
| 2026-11-25 | tshark capture for bench_002 (`NIC_CAPTURE_RE`, `TSHARK_IOSTAT_RE`, reply `nic captured, <bytes>, <kbit/s>, <frames>`) | [s:0ce774a4] |
| 2026-12-09 | tshark started 1 s into the bench_002 stream (`nic capturing`, sleep 1) | [c:e3b8651c] [s:95dc7d36] |
| 2026-12-10 | ZeBu: SO_RCVBUFFORCE PermissionError fallback to SO_RCVBUF; ZeBu lifetimes | [s:95dc7d36] |
| 2026-12-15 | `ZEBU = bool(os.environ.get("ZEBU_ETH_DIR"))`; PROGRAM_LIFETIME 18000 if ZEBU else 900; TEST_LIFETIME 1800 if ZEBU else 120 | [s:845d97e4] [c:16317905] |
| 2026-12-28 | Countdown reset on board restart (`program = Countdown(PROGRAM_LIFETIME)` on Msg.START); `TSHARK_IOSTAT_RE` accepts `0(?:\.0+)?` (tshark 4.6.6 prints `0.000 <> 4.994`) | [s:0054ba76] [c:3ed2b407] |
| 2026-12-30 | PSFP handlers restored from stash; stale `switch_145` stats entry removed (ID clash) | [s:ed329670] [c:7275199e] |

### 3.2 Protocol (board `tests/tests_avv/inc/avv_automation.h`, PC `test_automation.py`)

- Setup: board sends `start automation` on UART1; the one-shot listener `test_automation.sh` releases the tty and starts `test_automation.py`, which replies `started`. End of suite: `all tests finished`, after which the Python process hands UART1 back to the listener [s:7a12723f] [s:47a8fb3b].
- Egress test: board sends test ID (e.g. `004`, `switch_027`) -> PC `capture started` -> frames go SDMA -> port -> NIC -> board sends `return count, <port>` -> PC replies frames captured on that port -> `end test` -> `<id> done` [s:47a8fb3b].
- Ingress test: board sends test ID -> PC `ready` -> board sends frame request `<port>, <frames>, <size>, <tc>, <vid>` (FRAMES_CMD_RE, no reply) -> PC sends -> board sends `return count` (frames the PC sent; also signals sending is done) or `return count, <port>` (frames captured on the other port) -> `end test`. Accounting identity used in tests: PC sent = arrived at CPU + left other port + dropped. One request in flight (`g_avv_auto_count_pending`) [s:47a8fb3b] [m:avv-per-port-sent-count-deferred].
- Benchmark: `nic setup, <size>, <mbps>, <dmac>, <count>` -> `nic ready, <pps>`; `nic start` -> `nic running`; `nic stop` -> `nic stopped, <sent>`; TX: `nic capture, <port>, <s>` -> `nic capturing` -> `nic captured, <bytes>, <kbit/s>, <frames>` [s:42991a6a] [s:0ce774a4] [s:95dc7d36].
- Test-ID regex: `TEST_ID_RE = (?:switch_|bench_)?\d{3}`; a non-numeric wire ID never matches and hangs the board, so bug reproducers use numeric 99x IDs [s:7a12723f] [s:887190fd]. Unknown IDs get a "no frames" reply (no hang) [s:bb76c97c].
- Deferred design (not built): `return sent, <port>` with per-port pending flags, for the first test that needs ingress on both ports in one step [m:avv-per-port-sent-count-deferred].
- Board side: `avv_auto_uart_recv_line()` (avv_automation.c:99) loops on UART_read with no timeout, so a missing PC partner hangs the board in `avv_auto_start()`; one-shot guard `g_avv_auto_py_started` [s:7a12723f] [s:0ce774a4]. Constants: AVV_AUTO_UART_TX_TIMEOUT_MS 1000, LISTENER_RESTART_MS 2000, TEST_ID_MAX 16, AVV_AUTO_RX_LINE_MAX 64, frame size 64..1522 [s:47a8fb3b] (code check 2026-12-30).

### 3.3 Frame and PC constants

- Board-sent frames: SA 00:11:11:11:44:55, EtherType 0x88B5; PC-ingress DA 00:11:22:33:44:55 (`INGRESS_DST_MAC` = AVV_TEST_MAC); TPID 0x8100; PC pads with incrementing bytes `i & 0xFF` and a 2-byte sequence number [s:7a12723f] [m:sdma-722-queue-reset-static-block-alias].
- PC constants: FDB_BASE_MAC 0x020000000000, MCAST_BASE_MAC 0x030000000000, BCAST_MAC 0xFFFFFFFFFFFF, FDB_SAME_HASH_STRIDE 0x100, LEARN_BASE_MAC 0x021122334455, VLAN_VID 1, PRIO_TAG_PCP 3, TC_TO_PCP identity, AVV_TX_RX_FRAMES 15, CAPTURE_SOCKET_BUFFER 16 MB, PROGRAM_LIFETIME 900 s, TEST_LIFETIME 120 s, default tty /dev/ttyUSB3 in .py (listener default /dev/ttyUSB1), AVV_UART_BAUD default 9600 (code check 2026-12-30).
- Linux MTU 1504 needed for 1522-byte tagged frames; scapy needs root/CAP_NET_RAW; scapy `Ether()` without type defaults to 0x9000, LLC frames need `Dot3` [s:7a12723f].

### 3.4 Launch commands and NIC hygiene

- btc805 launch (Dec): `sudo -b env AVV_ETH_IFACE_0=enx7cc2c63f088d AVV_ETH_IFACE_1=enx7cc2c63f17c3 AVV_UART_BAUD=9600 setsid bash ./test_automation.sh /dev/ttyUSB1 </dev/null >/dev/null 2>&1` from /srv/nfs/avv_automation; earlier variants with enp44s0 and enp0s20f0u5/u6 (btc804, /dev/ttyUSB3) [s:bb76c97c] [s:8359bddf] [hist:2026-11-05].
- The launcher discards Python output (`>/dev/null`); advice to log to `>>"$DIR/automation.txt" 2>&1` [s:bb76c97c]. /srv/nfs/avv_automation/automation.txt was created as a directory by mistake [s:bb76c97c].
- After every upload restart the PC process: `sudo pkill -INT -f test_automation.py` (INT runs the exit handler); a stale process from a killed run kept old code and desynchronised runs 1783 ("unknown test switch_139", "Expected 'ready' Was '9'") and 2562 [s:bb76c97c] [s:0054ba76].
- Quiet the PC NIC (stray ARP/mDNS/IPv6/UDP 1534 "TCF2" broadcast from 192.168.1.x contaminated CPU-queue counts): `nmcli dev set enp44s0 managed no`, `ip addr flush dev enp44s0`, `ip link set enp44s0 arp off`, `sysctl -w net.ipv6.conf.enp44s0.disable_ipv6=1`, `ip link set enp44s0 multicast off`, stop avahi-daemon, or a dedicated netns; saved in ~/work/command.md / ~/docs/cmd.md [s:7a12723f] [s:a93c1454] [hist:2026-11-05].
- USB NICs cap MTU at 1500 ("mtu greater than device maximum"), so the SWITCH oversize test switched to switch-side MTUs {1000,1200,1400} and dropped the PC MTU change; a `check=True` crash left the board blocked forever (run 1770) [s:bb76c97c].
- Two readers on one tty garble output; two `test_automation.sh` instances 6 min apart hung the board (2026-10-19); duplicate pty readers hung the ZeBu run on 2026-12-16 [s:7a12723f] [s:404818df] [m:fpga-run-flow].
- An FRQ run that also captures /dev/ttyUSB1 steals the listener's port (run 1762) [s:0b68ee4a].

### 3.5 Capture and send details

- scapy AsyncSniffer tops at about 20-50 kfps vs 148 kfps 64 B line rate; for millions of frames scapy is unreliable and each `send_frames` call spawns a thread and raw socket (ms each); user refused Python for throughput measurement [s:82684f90] [s:0ce774a4].
- Default AF_PACKET buffer (~208 KB, ~100 frames) dropped bursts; 16 MB SO_RCVBUFFORCE fixed SDMA_AVV_026 counts standalone (runs 1510-1512 720/720) [s:32545721].
- On ZeBu (no root) SO_RCVBUFFORCE raises PermissionError -> fallback SO_RCVBUF; rmem_max 212992 B is enough; reverting would break TX capture tests [s:95dc7d36] [s:79a470a6].
- Bad FCS cannot be put on the wire from scapy (NIC appends FCS; `ethtool tx-fcs` often `off [fixed]`), and the switch TX MAC always appends CRC; bad-FCS tests need a special NIC, an FPGA-top VIO-gated corruption, or an external generator [s:42991a6a].

---

## 4. Direct board control on btc804 (October)

- 2026-10-26 Claude was given SSH to amalviya@mipsbtc804.mipstec.com under strict read-only rules; rules saved as memory: ask before programming a bitfile, always `fpga_ctl status` + `acquire`, never force-release, check the lock before every run, close only own UART capture, release at the end, write only under ~/claude/ on btc804 [m:fpga-board-run-rules] [hist:2026-10-26].
- Fast SRAM load: `~/automation_scripts/elf_to_axi_tcl.py <elf> /tmp/run_tests.tcl [vectable]` emits <=1 KB `create_hw_axi_txn` writes on `hw_axi_1` that never cross a 4 KB boundary (a crossing burst corrupted .text in the first MRAM run), wrapped in the VIO sequence PI_HART_ENABLE/PI_GRST_N/PI_PORST_N/PI_VECTABLE_BADDR; vectable = ORIGIN>>2 (SRAM 04000000, MRAM 18000000, ROM 06000000); 7.8 s load+run vs ~5 min with the shared preload script [m:fpga-run-flow].
- UART on btc804: UART2 /dev/ttyUSB2 (TEST_PRINTF), UART3 /dev/ttyUSB3 (printf), 115200 8N1; capture with `stty ... raw -echo; timeout N cat /dev/ttyUSB2` [m:fpga-run-flow].
- User complaints during Claude-run sessions: time spent, own vivado sessions to kill, "why didn't you ask me for programming?" [hist:2026-10-27]. Claude was later allowed 2 h with the FRQ skill [hist:2026-10-29]; another run of 3 bug tests took 3 min without FRQ [hist:2026-11-02].
- Manual R-SoC run flow for release_20261115 on btc804 (from Confluence page 3598352498 + release folder): build with `-DCONFIG_PLATFORM=bumblebee -DCONFIG_FPGA_SOC_CLK_HZ=10000000U`; JTAG 3 MHz; UART_0 9600 via minicom; one bbcli session `./bbcli.sh --vivado <vivado_lab> rom restore + bringup 0 1 + load 0 my.elf + corvi boot 0x10000000` (bringup 0 1 powers SRAM_0 and SRAM_1); `load_elf.sh` powers SRAM_1 only if segments pass 0x10080000, so SDMA rings in SRAM_1 get SLVERR; cleanup rom restore, close minicom, `fpga_ctl release`; PHY straps must be set before programming. The Confluence page described the older 8 MHz release_20261023 (out of date) [s:0b20415d].
- proFPGA straps: `.cfg` eth_phy1 RGMII_SEL0/1=1, PHY_ADDR1=0 (addr 1); eth_phy2 RGMII_SEL=1,1, PHY_ADDR1=1 (addr 3); `.prj` still all 0 (mismatch); straps latched only by profpga_run/program_fpga_profpga.sh, not by FRQ JTAG programming [s:854803da].

---

## 5. FPGA Run Queue (FRQ)

### 5.1 Service and API

- REST API discovered via /openapi.json: `/api/runs`, `/api/runs/{id}`, `/rerun`, `/kill`, `/uart/{idx}.log`, `trace.csv`, `ila.csv`, `ila_annotated`, `ila.vcd`, `commands.log`, `command-events`, `/api/uploads`, `/api/pipelines`; KB guide also lists `/healthz`, `/api/fpgas`, `/api/fpga`, `/api/queue`, `/api/bitstreams`, `/api/uart/ports`, `/api/fpga/program` [s:621eb77e] [s:ed329670] static §4.1 (fpga_run.md).
- Upload/submit requires header `X-FPGA-User` (user "Adarsh"); Claude's helper /tmp/frq_submit.py clones a reference run's pipeline, uploads the ELF and POSTs a run [s:854803da] [s:0054ba76] [s:ed329670].
- Pipelines on btc805: rsoc_nw_0.4.1_sram (id 3), rsoc_mram (9), rsoc_nw_0.4.1_rom (5), rsoc_nw_0.4.1_tcm (8), ravendrive_mram (2), rsoc_v0.4.1_mram0; btc805 SRAM pipeline powers SRAM_1 but lacks the ECC_CNFG write that the ZeBu pipeline does (PWR11 0x0080012c, IP22 0x008005b0, wait 0x00900018, ECC_CNFG 0x00900020; SRAM_1 PWR12 0x00800130, IP23 0x008005b8, 0x00901018, 0x00901020) [s:95dc7d36] [s:ed329670].
- The firmware does not end the run; FRQ keeps reading UART until timeout_s, so a finished run shows "killed"/"timeout" status after the Unity summary [s:621eb77e] [s:597de286] [s:ed329670]. Timeout analysis 2026-11-17: 1054 ended on its 2000 s timeout; recommended 1800 s; user set 1000 s in the regression YAML [s:621eb77e].
- Claude used FRQ read-only by default ("don't run anything from frq, just read uart") and submitted runs only on request [s:82684f90] [s:854803da] [s:0054ba76].

### 5.2 Run catalogue (btc805 unless stated)

| Run(s) | Date | What / result | Evidence |
|---|---|---|---|
| btc804 FRQ 5663, 5664 | 2026-11-01 | 100M MII matrix: V1 004 16/16 pass, 005 23/24 fail, 020 lossy; V2 005 21/24, 020 4412/4800 (8.1% lost) -> ~57 ppm clock slip, FPGA-top issue | static §4.1 (100m_test_matrix.md) |
| btc804 FRQ 5712, 5724 | 2026-11-02 | Used to update BB_SDK_AVV | [hist:2026-11-02] |
| btc804 FRQ 5937, 5951, 6044, 6045, 6055, 6130, 6161 | 2026-11-02..05 | Bumblebee bring-up, port 0 vs port 1, queue 8 vs 16 halt behaviour | [hist:2026-11-02] [hist:2026-11-05] |
| 690, 694, 699, 708-727 | 2026-11-05..06 | first btc805 runs; ARP from PC; 710 = first sheet update (69 tests 0 fail; 18 SDMA + 49 switch Not Run->Pass) | [hist:2026-11-06] [s:621eb77e] |
| 712 | 2026-11-11 | only CPU macro changed to SDMA instance 1 -> every egress test 0 frames (fix: change both macros) | [s:42991a6a] |
| 953, 954 | 2026-11-12 | killed | [s:42991a6a] |
| 968 | 2026-11-12 | 004 pass; 030/031/032 "expected 1 was 2" on port 0 = CAN gateway echo | [s:42991a6a] [m:can-gateway-echoes-multicast] |
| 981 | 2026-11-12 | halt in 032 on bad egress-stats address 0x2574 (test helper bug) | [s:42991a6a] |
| 982 | 2026-11-12 | 8/10 pass; 032/033 fail only on port-5 counter assert; confirmed to-CPU override goes to port 5 | [s:42991a6a] |
| 999, 1000 | 2026-11-1x | 75 tests ~990 s; 83 tests | [s:621eb77e] |
| 1054 | 2026-11-13 | 92 tests 0 failures (18 SDMA + 72 switch + 998/999); used for sheet update | [s:42991a6a] [s:621eb77e] |
| 1059 | 2026-11-13 | 093 PASS, 094 FAIL "Expected 10 Was 0" (PORT_STATE CPU exemption) | [s:42991a6a] |
| 1061 | 2026-11-17 | 94 tests 2 failures (032/033 after user moved CPU to SDMA 1) | [s:42991a6a] [s:621eb77e] |
| 1063-1089 | 2026-11-13..16 | none finished | [s:621eb77e] |
| 1067 | 2026-11-14 | 098 step 2 "mirrored frames expected 10 was 0" (RX mirror mask = ingress port) | [s:42991a6a] |
| 1085-1087 | 2026-11-16 05:06-05:09 | fine; after FRQ reprogram 2026-11-16 08:31 every run fails `cco_phy_probe failed: -5` (MDIO TAERR): 1089, 1090, 1094, 1102, 1103 | [s:854803da] [m:check-cmake-platform-before-frq] |
| 1091, 1092 | 2026-11-16 | "no AXI port available after refresh"; "VIO probes not found: sys_warm_rstn_1, sys_por_z_1" | [s:854803da] |
| 1093-1105 | 2026-11-17 | silent UART: CMakeCache CONFIG_PLATFORM=ravendrive (no bb_soc_init); 1104/1105 Claude bisect builds; 1106 boots (733120 B) but PHY probe -5 | [s:854803da] |
| 1110, 1111, 1124, 1125, 1135, 1142 | 2026-11-17..18 | eg_2 reproducer: PC sent 60, board received 0 (only port 1 cabled; RX dead, suspected straps) | [s:854803da] |
| 1201 | 2026-11-19 | 996 "Expected 1 Was 0 frames echoed back on port 1": own-SA capture filter dropped the echo | [s:a93c1454] |
| 1212 | 2026-11-19 | SWITCH_AVV_005 "sequence number 31355 out of range": SDMA aligner corruption leaking from earlier reset tests | [s:42991a6a] |
| 1213 | 2026-11-19 | hang in 014: `continue` skips timeout increment in avv_learn_rx_frames | [s:42991a6a] |
| 1218, 1220, 1222/1223, 1225 | 2026-11-19 | 070 vid mismatch (PC copy); 099 stray frames = leftovers of 016 on port-0 queue; 1225 0 failures through sdma/fdb/learning/trap/vlan | [s:42991a6a] |
| 1237, 1248 | 2026-11-19..23 | tests_baremetal: 84 tests 3 fail (test_mdio_gbl.c:39, test_phy.c:182 GBSR 0x6800, test_irq_sweep 610/619); 78 tests 2 fail | [s:42991a6a] |
| 1241 | 2026-11-19 15:14 UTC | last good AVV run on bitstream release_20261115 before runs 1254-1304 used old test/ProFpga_top.bit (uploaded 2026-11-05) -> "PHY was not able to establish link" (1298/1301/1304) | [s:82684f90] |
| 1306 | 2026-11-20 | user's switch_throughput test "Expected 0 Was 200" (missing avv_auto_test_end, 200 frames only ~25 ms) | [s:82684f90] |
| 1325-1329 | 2026-11-20 | SRAM-cacheable build hangs before "UART1 RX: started"; 1329 uncached handshakes fine | [s:82684f90] |
| 1371, 1380 | 2026-11-22 | rx_throughput hung: mcycle reads 0 on this RV32 core; 1380 used a stale ELF | [s:42991a6a] |
| 1397 | 2026-11-23 | benchmark hang: pgctrl start blocks when count 0 -> background Popen writer | [s:42991a6a] |
| 1408 | 2026-11-23 | bench_001 RX sweep -> SDMA_RX_THROUGHPUT.md (1518 B 97.53 Mbit/s at 100) | [s:42991a6a] static §6 |
| 1449, 1450, 1459, 1461 | 2026-11-24 | SDMA_AVV_011 ISR never fired (APLIC LEVEL_RISING vs 1-clock pulse) -> EDGE_RISING works; 1461 PC handler TC fix | [s:32545721] [m:sdma-ingress-irq-is-pulse] |
| 1468 | 2026-11-24 | SDMA_AVV_026 "Expected 720 Was 240" (HAL shadow advance commented out) | [s:0ce774a4] |
| 1484, 1485 | 2026-11-24 | bench_002 burst path ~4.03 Mbit/s for 1512 B; PC captured 0 | [s:32545721] |
| 1502, 1503, 1508, 1510-1512 | 2026-11-24..25 | 026 PC capture loss; 1508 hang (Python 3.12 lacks SO_RCVBUFFORCE); 1510-1512 720/720 | [s:32545721] |
| 1514 | 2026-11-25 | bench_002 every point "nic captured, 0, 0, 0"; board ~6160 frames/5 s | [s:0ce774a4] |
| 1523, 1527, 1533-1539, 1542, 1548 | 2026-11-25 | 998 header-mismatch = PC background traffic; 1533-1539 hang (PC listener not running); 026 halt diagnostics | [s:32545721] |
| 1640-1709, 1713 | 2026-11-30..12-01 | 10 Mb/s RX dead on btc805 (TX OK) | [s:8359bddf] |
| 1762, 1763 | 2026-12-01 | hang in avv_auto_start: run's own UART capture included /dev/ttyUSB1; listener not running | [s:0b68ee4a] |
| 1766, 1770, 1774-1776, 1783, 1784, 1787/1788 | 2026-12-01 | statistics runs (core clear not wired; MTU hang; stale PC process; lookup drops not counted) | [s:bb76c97c] |
| 1823-1828 | 2026-12-02 | stats 121 loopback speed regression; 127 leftover frames | [s:2c0792e6] |
| 1845, 1955 | 2026-12-02/03 | full runs 135 tests 11 failures | [s:597de286] |
| 1889-1934 | 2026-12-03 | SDMA_AVV_026 multi-queue egress debug; deterministic partial frames on second-released queue | [s:597de286] |
| 1948, 1950 | 2026-12-03 | same code: 85.40 vs 98.71 Mbit/s at 1518 B (98.71 not reproducible) | [s:0054ba76] |
| 2045 | 2026-12-03 | full run 137 tests 10 failures | [s:597de286] |
| 2048-2051, 2090-2097 | 2026-12-04 | FMR CTF+mirroring 098/099 fail; 2097 14 tests 3 failures | [s:597de286] |
| 2101, 2102 | 2026-12-04 | 143 tests 16 failures; 143 tests 17 failures (080 made to expect trapping) | [s:be0a8bd0] |
| 2557-2584 | 2026-12-28 | benchmark regression debug; 2584 2 tests 0 failures (published) | [s:0054ba76] |
| 2610 | 2026-12-28/29 | bench with SDMA queues in DTCM, SRAM cached (published as third row) | [s:a393efbf] |
| 2637, 2638, 2639 | 2026-12-30 | SRAM-linked AVV 116 tests 18 failures; MRAM-linked AVV silent (entry 0x60000000); FreeRTOS boots | [s:ed329670] |
| 2643, 2644, 2648-2657 | 2026-12-30 | PSFP bring-up: 2648 138 fail (Table-1 sub-hash), 2650 pass, 2652 14 tests 5 failures, 2653/2656/2657 | [s:ed329670] |
| 2658, 2659 | 2026-12-30 | full suite 157 tests 17 failures, exactly as predicted from the test plan; all 14 PSFP pass | [s:5ac967d6] |
| btc803 ZeBu jobs 1063, 1066 | 2026-11-16 | ZeBu FRQ jobs | [hist:2026-11-16] |

### 5.3 Lessons (stated in sessions)

- Before any FRQ submit check `grep CONFIG_PLATFORM: build/tests_avv/CMakeCache.txt` and `nm tests_avv.elf | grep bb_soc_init`; the preset default is bumblebee but a stale cache can hold ravendrive and the ELF still links [m:check-cmake-platform-before-frq].
- A board that prints nothing after "UART1 RX: started" or before the first test is usually the PC partner (not running, two readers, stale process), not the firmware [s:7a12723f] [s:32545721] [s:0b68ee4a].
- Board-side changes (FRQ reprogram, another user's bitstream) silently change results; check run metadata (bitstream, pipeline, submitter) before debugging code [s:82684f90] [s:854803da].
- Debug ELFs should run only the test with the prints; restore the full runner before committing [m:debug-run-only-needed-tests].

---

## 6. Bumblebee R-SoC port (clock, UART, memory, caching)

### 6.1 Port to Bumblebee (2026-11-03)

- Commit "fix: port tests_avv to Bumblebee: bb_soc bring-up, RGMII 100M, 512K uncached SRAM, 9600 UART1 automation" [c:d47834d7]; needs `bb_soc_init`, UART 9600 in .sh/.py, only RGMII 100M works, `-Wl,--defsym=__sram_length=512K`, BB_SOC_SRAM0_CACHEABLE=0 [hist:2026-11-02].
- PHY advertisement 10/100 only on R-SoC; FMR speed ps_100g [s:621eb77e].
- 2026-11-16 the soc layer was renamed upstream (bb_soc.* -> soc.*, target soc, soc_*()) and tests_avv was switched over [c:9315621e]; later rebase leftovers resurrected bb_soc files, fixed in aa53c650 "fix: Fix unwanted changes done during rebase" [s:2c0792e6].

### 6.2 Clock 8 MHz -> 10 MHz

| Date | Change | Evidence |
|---|---|---|
| 2026-11-19 | 11 files 8e6 -> 10e6: cmake/top.cmake TIME_COUNTER_FREQ_HZ / OS_BAREMETAL_CPU_HZ, soc.h SOC_CLK_HZ, hal_nw/inc/hal_config.h UART SCLK/PCLK, configCPU_CLOCK_HZ in 5 FreeRTOSConfig.h (1g_switch_freertos, freertos_exception, freertos_helloworld, freertos_pmp, tests_freertos), test_mtimecmp.h MTIME_FREQ_HZ, test_uart.h; commit for `bb_release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx` | [c:caa8a436] [c:32f4f19a] [s:42991a6a] |
| 2026-11-23 | reverted to 8 MHz in the working tree because the programmed bitfile was 8 MHz | [s:42991a6a] |
| 2026-12-01 | re-applied 10 MHz via sed (15 lines in 11 files); left 125 MHz switch-core/MDIO divider values | [s:0b68ee4a] |
| 2026-12-03 | merge of dev (ZeBu changes by madhank: CONFIG_PLATFORM zebu -> CONFIG_SOC_CLK_HZ 1500000; bumblebee 8000000) plus the branch's hard-coded line 65 gave double -D defines (84 "redefined" warnings), effective 8 MHz; fixed by user re-merge ed58082c with CONFIG_SOC_CLK_HZ 10000000 | [s:597de286] |
| 2026-12-09 | PR review: delete top.cmake line 65 so ZeBu uses CONFIG_SOC_CLK_HZ (ravendrive 25 MHz, bumblebee 10 MHz, zebu 1.5 MHz) | [c:2bf58a15] [s:95dc7d36] |
| 2026-12-15 | rebase onto dev: `git checkout --ours` on 10 files then 8000000 -> 10000000 again; a plain merge would have silently kept 8 MHz in 9 files | [s:5141513f] |

- At 8 vs 10 MHz the AVV tests still pass (no elapsed-time asserts; waits shrink 0.8x; PHY link wait 5 s -> 4 s), but benchmark windows shrink and throughput reads ~25% high [s:597de286].
- `switch_benchmark.c` made portable: `soc.h` include removed and SOC_CLK_HZ replaced by OS_BAREMETAL_CPU_HZ (10 MHz Bumblebee, 25 MHz PSoC fallback) [c:13416695] [c:635aeec8] [s:597de286].

### 6.3 Memory layout, linker, caching, TCM

- SRAM: SRAM_0.MEM 0x10000000 512 KB, SRAM_1.MEM 0x10080000 512 KB; corvi_sram.ld region 1 MB via `__sram_length`; the bumblebee defsym `__sram_length=512K` affects FPGA builds too [s:597de286] [s:b7143a78].
- Dual-port SDMA init (2026-11-18) doubled queue memory: `avv_sdma_init` loops P_N_USED_ETH_PORTS x P_N_TCS; DMA buffer 128 KB -> 256 KB, later sdma_dma_buf 512 KB; build 726464 B / 1 MB [c:af944c58] [s:42991a6a] [s:854803da].
- SRAM budget 2026-12-30: full suite 958,584 B / 1 MB (91%): sdma_dma_buf 512 KB, g_avv_ccod (struct cco_data) 150,296 B (fdb 15,376, fdb_tmp_rehash 15,376, fmdb 15,600, vlan 8,844, macsec 17.4 KB, frer 23.5 KB, qci 27 KB, ptp_info 5.9 KB), .text 139 KB, .rodata 70 KB, loopback_q_buf 32 KB, g_platformIrqMap 22 KB, gw_rxq_buf 16 KB, error strings 9 KB; with PSFP 967,480 B (92.3%) [s:ed329670].
- Cacheability: SRAM_0 cacheable by default in soc.c, but tests_avv builds SOC_SRAM0_CACHEABLE=0 (pmacfg0 = 0x202 uncached); a cacheable build hung at the UART1 handshake (runs 1325-1328, open at the time); board_hal_cache_flush is an empty TODO in hal.c [s:82684f90] [s:32545721] [s:597de286].
- 2026-11-20 first TCM move (on "apply edit"): bb_soc.h SOC_CORVI_BASE 0x02000000, SOC_DTCM_BASE +0x00100000, SOC_UTCM_BASE +0x00200000; ingress areas in DTCM, egress in UTCM (2 ports x 8 TCs x 16 KiB = 256 KiB each) [s:82684f90].
- 2026-12-29 final TCM support: `#if AVV_SDMA_BUF_IN_TCM == 1` (user style, not #ifdef), buffer at SOC_DTCM_BASE following the dev app `apps/sdma_tcm_queues`, 1 TC per port (AVV_SDMA_TCM_N_TCS) because DTCM/UTCM are 256 KiB each (SOC_TCM_SIZE 0x40000); Claude found an egress offset overflow during review [c:70300058] [s:a393efbf].
- 3 ELFs from one preset (AVV_VARIANTS foreach in tests/tests_avv/CMakeLists.txt): `tests_avv_all` (TCM 0, cacheable 0, all groups), `tests_avv_bench_sram` (0/0, TEST_GROUP_SEL benchmark), `tests_avv_bench_tcm` (1/1, benchmark); a `soc_cacheable` clone of soc.c because the shared STATIC `soc` lib cannot vary per consumer; a leaked `-DTEST_GROUP=benchmark` fallback removed; sizes all 855,100 B (81.55%), bench_tcm 330,700 B; TEST_GROUP_SEL is a runtime filter and does not shrink the image [c:aa1c589a] [s:5e6a71a7].
- MRAM: Bumblebee MRAM_0 is at 0x40000000 but `bsp/product/m8500/config/corvi_mram.ld` defaults `__nvm_origin` to 0x60000000; 1g_switch_freertos overrides it, tests_avv did not (run 2638 silent, entry 0x60000000); fix `target_link_options(... -Wl,--defsym=__nvm_origin=0x40000000)` for bumblebee, built (entry 0x40000000, .data LMA 0x4000fd08), not board-run in that session [s:ed329670].
- SRAM_1 power-up options explored for >512 KB images: ZeBu marker section (§9), load_elf.sh/bbcli on R-SoC, CPRSS `soc_sram1_init()` runs too late (after .bss clear), NOLOAD `.sram1_noinit` section, `prestart.S` draft (`_prestart` in `.prestart`, LLP_BIU 0x0238D928, CPRSS_PWR12 0x00800130, SRAM1 ctrl 0x008005B8 / stat 0x008005BC, `--entry=_prestart`; not built). User kept SRAM_0-only as a documented limitation [s:845d97e4] [s:b7143a78].
- LLP BIU enable (`*0x0238d928 = 2`) is already done by Unity UNITY_OUTPUT_START -> test_framework_init [s:7a12723f].

---

## 7. Builds, presets, log levels, regression YAML

- Release: `cmake --preset tests_avv -DTOOLCHAIN_DIR=~/tools/riscv-elf/v3.12/ -DCONFIG_PLATFORM=bumblebee && cmake --build build/tests_avv --target tests_avv --parallel`; ELF build/tests_avv/tests/tests_avv/tests_avv.elf (entry 0x10000000) [s:854803da] [s:621eb77e].
- Debug: `cmake --preset tests_avv-debug ... && cmake --build build/tests_avv-debug --target tests_avv --parallel` (-Og, all levels, ~142 -Wformat warnings); the user repeatedly used the preset name as the target by mistake [s:08eb877a] [s:597de286].
- Release-with-info: `cmake --preset tests_avv -B build/tests_avv-info ... -DCONFIG_RELEASE=OFF`; CMakeLists changed to `elseif(CONFIG_RELEASE)` because log.h checks `defined(CONFIG_RELEASE)`; log.h: CONFIG_DEBUG -> DEBUG, CONFIG_RELEASE -> ERROR only, neither -> INFO [s:597de286].
- Log policy (2026-12-02): 248 TEST_PRINTF -> TEST_LOG_INFO("...\r\n"); ERROR for failure paths, INFO for steps/results, DEBUG for loops/dumps; LOG_BUFFER_SIZE 128 truncates long lines; TEST_LOG (unfiltered) used for ZeBu `FW DONE` and benchmark results so they print in Release [c:f4c06fc5] [c:8b6cbd60] [s:2c0792e6] [s:a393efbf] [m:avv-prints-test-log-info].
- Single test selection: `cmake -DTEST_GROUP=<group> -DTEST_CASE=<name>` (UNITY_FIXTURE_ARGV -G/-N), reset with `-UTEST_GROUP -UTEST_CASE` [s:42991a6a].
- Unity is built with UNITY_EXCLUDE_SETJMP_H: TEST_FAIL does not stop a test (TEST_ABORT is `return`), failed asserts continue, and a TEST_FAIL outside a test does not count; ETH_SS init failure now does `Unity.TestFailures++` [c:f49e737e] [s:95dc7d36] [s:32545721].
- Regression YAML (branch feat/regression-testing-rsoc, never merged): `tests/tests_avv/tests_avv-nw.test.yaml` mirroring tests_baremetal-nw.test.yaml (test tests_avv_release_fpga, groups [ravendrive-nw, avv, sram, release, fpga], entry PC 0x10000000, uart0 9600 8N1, Unity completion pattern); baud 115200 -> 9600 in tests_baremetal-nw (4) and tests_freertos-nw (2) YAMLs; timeout 1000 s [c:978d75ba] [c:b8a4bdde] (also seen as cfa85d4a/70268f20) [s:621eb77e]. Rebase advice: `git rebase --onto dev 9315621e` (only 2 own commits instead of 109) [s:621eb77e].
- Pre-existing unrelated build breaks seen: tests_baremetal `test_phy_bringup.c` (HW_FPGA_MDIO_BASE_ADDR undeclared), `tests_baremetal_rom` ROM overflow by ~1 KB [s:32545721] [s:5e6a71a7].

---

## 8. Throughput benchmarks

### 8.1 Method and design discussions

- 2026-11-18..20 design: throughput = bytes/(t_last - t_first); wire overhead +24 B/frame; ceilings at 100M: 1518 B ~98.7 Mb/s, 64 B ~76 Mb/s; RFC 2544 definitions; proposal (not applied) of a C++ AF_PACKET receiver `scripts/avv_rx_count.cpp` and a `SWITCH_AVV_040_switch_l2_throughput`; user chose SDMA egress + tshark instead [s:82684f90].
- 2026-11-20..23 PC->switch->PC forwarding via kernel pktgen + tshark 60 s io,stat; Claude flagged pktgen on the capture NIC and `dst` (IPv4) vs `dst_mac`; USB 2.0 adapters cap ~300 Mbps [s:58aa1132].
- pktgen notes: /proc/net/pktgen, kpktgend_0, pgctrl, pkt_size = size-4, pps = mbps*1e6/((size+20)*8) (code later found using `frame_size*8` without +20 B), `sudo tee` writes; Wireshark on the sender cannot see pktgen frames [s:42991a6a] [s:0054ba76].

### 8.2 Tests

- bench_001_rx_throughput_sweep (switch_benchmark.c, group benchmark): sizes {64,128,256,512,1024,1518} x offered 1..100 Mbit/s (11 rates), 5 s per point; PC pktgen floods AVV_TEST_PORT_1; board drains one queue; output "64 B frames at 70 Mbit/s: rx N frames, B bytes in ms = X.Y Mbit/s, sent S" [s:42991a6a] [s:0ce774a4].
- bench_002_tx_throughput_sweep: board streams header-only frames (descriptor + DA/SA/EtherType, SW_WRITE_PTR jumped to frame end, free-space check vs HW_READ_PTR) for AVV_BENCH_TX_SECONDS; PC tshark measures; later asserts PC captured within ±2% of board-sent [s:0ce774a4] [s:0054ba76] [c:3ed2b407].
- Timer history: csr_read_mcycle (reads 0 on this core) -> __os_riscv_time -> csr_read_time -> TIME_getTicks (64-bit, 3 CSR reads per call; capped RX at ~59 Mbit/s) -> back to single csr_read_time + uint32 math [s:42991a6a] [s:95dc7d36] [s:0054ba76].
- Print bugs: `%lu` with uint64_t vararg prints 0 on RV32; `%u.%u` printed 5.07 as 5.7 -> `%u.%02u` [s:42991a6a] [s:95dc7d36] [s:0054ba76].

### 8.3 Results over time

| Source | Config | RX Mbit/s by frame size (64/128/256/512/1024/1518) | TX | Evidence |
|---|---|---|---|---|
| rx_throughput run (1500 B) | 8 MHz | 62.5 Mbit/s (76035 frames in 10 s; avg length anomaly 1028 B unresolved) | - | [s:42991a6a] |
| run 1408 (2026-11-23) | 8 MHz, SRAM | 5.35 / 10.70 / 21.40 / 42.81 / 85.62 / 97.53 at 100 offered; ceiling ~10.45 kfps (52,263 frames/5 s) | - | [s:42991a6a] static §6 |
| bench_002 first runs (11-24..25) | 8 MHz | - | ~1230 fps regardless of size (64 B 0.63 .. 1518 B 14.60 Mbit/s), ~810 us per frame CPU loop | [s:32545721] [s:0ce774a4] |
| run 1950 (12-03) | - | 1518 B 98.71; 64 B plateau 6.25 (~12.2 kfps); not reproducible (run 1948 same code 85.40) | - | [s:0054ba76] |
| run 2577 / latest_throughput.md (12-28) | 10 MHz, SRAM uncached | 3.49 / 6.98 / 13.96 / 27.87 / 55.58 / 82.21; ceiling ~6,800 fps | - | [s:0054ba76] |
| run 2584 (12-28, published v4) | 10 MHz, SRAM uncached, PHY 100 Mbps FD | refreshed RX tables | Port 1: 0.57 / 1.14 / 2.27 / 4.55 / 9.08 / 13.44; Port 0: 0.57 / 1.13 / 2.26 / 4.50 / 8.91 / 13.08 (~1,118 fps) | [s:0054ba76] |
| run 2610 (published v5) | 10 MHz, queues in DTCM, SRAM cached | 64 B caps at 36.29 (vs 3.49) | ~8-14x the SRAM baseline | [s:a393efbf] |

- RCAs on 2026-12-28: commit e3b8651c replaced a 1 s settle by a first-frame wait with AVV_SDMA_RX_TIMEOUT_US 1 ms, but sudo/PAM + tee takes 30-50 ms -> "No frames received" (fix: 1 s, then AVV_SDMA_INGRESS_RX_WAIT_US 2 s); TIME_getTicks per iteration; 64-bit math (~19 us/frame of a ~1,230-cycle budget); reading the SDMA RX interrupt vector per frame (~300 us) dropped to 27 Mbit/s; tshark bytes on this NIC include FCS, so `+captured*4` double counts (suggested fix, not confirmed applied). User accepted ~82-85 Mbit/s ("let it be") [s:0054ba76].
- Published on Confluence "Comcores TSN Switch Performance Benchmarks" (page 3678602812, space MSP): v3 baremetal section (TSN 723_0_005, bitfile release_20261115, 10 MHz), v4 RX+TX tables (run 2584), v5 third row "SDMA Queues in DTCM, SRAM Cached" (run 2610); Confluence v2 API used directly because the repo publish_page.py hit a removed endpoint (HTTP 410) [s:0054ba76] [s:a393efbf].
- Jira MCUSDK-546 "[ETH-SS] Run performance benchmark applications and document throughput numbers for TSN Switch", sub-task MCUSDK-547 "Baremetal L2 Throughput": comment drafted; run guide ~/work/steps.md (build with `-DTEST_GROUP=benchmark`, silence partner NIC, FRQ pipeline rsoc_nw_0.4.1_sram) [s:0054ba76] [s:a393efbf].
- Workbook rows SWITCH_BENCH_001..006 (L2/L3/L4 throughput/latency eth0<->eth1) are planned but not implemented; code bench_001/002 measure SDMA throughput, not port-to-port forwarding [s:0ce774a4] [s:242d1ae1].

---

## 9. ZeBu EP1 bring-up and campaign

### 9.1 Kit and commands

- Kit `bb_emu_kit_v0758_20261126` (Bumblebee v0.75.8.0 ZeBu EP1, made 2026-11-23 by cgogulamudi = Charan; ZeBu SW ZEBU2024.12.1.B4.260915); remote KIT=/home/cgogulamudi/work/emu_ws/ep1/bb_emu_kit_v0758_20261126; local copy ~/bitfiles; doc `doc/bb_ep1_design.html` (§10 host programs, `--uart1-pty`, `--eth-host`) [s:846d40ca] [s:95dc7d36] [s:845d97e4].
- ZeBu release mail (zfsoc_v0.5): DP83865 register models on MDIO (PHY ID 0x2000_5C70 rev 0), 10BASE-T1S TC14 PMD model on port 3, UART_1 pty and per-port Ethernet sockets, NW team scripts run unchanged; emulator ~1000x slower than the board; 100 Mb/s = 40 SoC clocks/byte (1518 B ~60 ms wall clock); bench delivers frames in 20000-clock slices [s:5c9c9412] [s:845d97e4] [s:95dc7d36].
- Build `cmake --preset tests_avv -DCONFIG_PLATFORM=zebu` (rewritten to bumblebee, CONFIG_SOC_CLK_HZ 1500000); venv `$KIT/tools/zebu_host/mk_venv.sh ~/zebu_venv` (Python 3.12, scapy 2.5.0 offline; not idempotent: running it twice breaks python3.bin "Argument list too long") [s:95dc7d36].
- Final run command: `$KIT/emu_run.sh -e ~/tests_avv.elf --eth 0:rgmii100,1:rgmii100,2:rgmii100 --uart1-pty --eth-host -u 156 -c 15000 -t U0.M2 -o ~/emu_runs/avv` (`-u 156` = 1.5 MHz/9600; `-c` in million SoC clocks, ~1 M clocks/s; first attempts used `-u 1042`, `--no-done`, `-t U0.M4` from the wrong host) [s:95dc7d36] [s:845d97e4] [s:846d40ca].
- Listener options: Way A persistent `test_automation.sh` on `$HOME/emu_runs/avv/uart1.pty`; Way B start Python directly: `ZEBU_ETH_DIR=$HOME/emu_runs/avv AVV_ETH_IFACE_0=zebu0 AVV_ETH_IFACE_1=zebu1 setsid ~/zebu_auto/venv/bin/python3 ~/zebu_auto/test_automation.py $HOME/emu_runs/avv/uart1.pty 9600` [s:95dc7d36].
- Host shell is csh (`VAR=val cmd` invalid, `2>&1` "Ambiguous output redirect"); `kill_emulation.sh` only for abnormal close [s:95dc7d36].
- FRQ ZeBu jobs (btc803) cannot drive host scripts (no eth sockets, no uart1 pty); request drafted to sasaha for `--eth/--eth-host/--uart1-pty` job options [s:846d40ca].

### 9.2 Bring-up fixes

| Problem | Fix | Evidence |
|---|---|---|
| No UART output for 328M clocks | Trace `--wave corvi`: avv_init byte-wise memset of g_avv_ccod (0x24b18 B) at ~42 clocks/instr uncached = ~32M clocks; slow, not hung | [s:95dc7d36] |
| `cco_phy_probe failed: -5` | ZeBu PHY models at MDIO addresses 0,1,2 on bus 0 (board uses {1,3,1} on buses {0,0,2}); CONFIG_PLATFORM_ZEBU branch in bsp/profpga_18gb/inc/hw_config.h and soc.h ETH_PHY_ADDR_CARD0/1 | [s:95dc7d36] [c:16317905] |
| No end marker | `TEST_LOG("FW DONE %u %u\r\n", Unity.NumberOfTests, Unity.TestFailures)` in avv_main.c before soc_deinit | [s:95dc7d36] [c:16317905] |
| SO_RCVBUFFORCE PermissionError | fallback to SO_RCVBUF | [s:95dc7d36] |
| Lifetimes | 18000 s / 1800 s when ZEBU_ETH_DIR set | [s:845d97e4] |
| Short counts (e.g. 106 "Expected 5160 Was 4128") | 10 ms / 100 us waits too short; AVV_STATS_WAIT_US 1 s on CONFIG_PLATFORM_ZEBU | [s:95dc7d36] [s:845d97e4] |
| Burst loss (fdb 010/011, learning 014/015) | Root cause: working-tree AVV_HW_SDMA_RX_Q_LEN 1<<13 = 8 KB = RTL P_IGR_DROP_THRESHOLD 1024 words; 16 KB queues need a 1 MB image | [s:404818df] [m:sdma-ingress-queue-must-exceed-8k] |
| SRAM_1 not powered (bench powers only SRAMs with file bytes) | 4-byte `.zebu_sram1` marker `g_zebu_sram1_mark = 0x5A454255` at 0x100F0000 via `-Wl,--section-start` + `--undefined` (first attempt removed by --gc-sections) | [s:404818df] |
| Debug print hang ("Interrupt occurred!") | reading write-only SW_READ_PTR | [s:404818df] |
| Stale frames between tests | `avv_sdma_drain_rx()` in TEST_SETUP of fdb/learning/trap/vlan, later as `TEST_ASSERT_EQUAL_UINT32_MESSAGE(0, avv_sdma_drain_rx(), "stale frames in ingress queues")` | [s:404818df] [s:845d97e4] |
| "Static sections collide with stack" at 512 KB | split batches; later 1 MB build | [s:95dc7d36] [s:404818df] |

- First ZeBu pass 2026-12-10 ~06:15: `2 Tests 0 Failures 0 Ignored OK` [s:95dc7d36].

### 9.3 Campaign tooling (agent-driven)

- Plan `~/.claude/plans/shimmering-roaming-biscuit.md` "ZeBu test campaign driven by a low-cost agent": Haiku executor agents run fixed remote commands, one Opus read-only analyst; ssh alias `mipseph802` (BatchMode) in ~/.ssh/config [s:95dc7d36] [s:404818df].
- Scripts in ~/work/zebu_auto (later ~/some_imp_files/zebu_auto, ~/claude_adarsh/zebu): `zrun.sh` (stop|clean|start [-c N] [--eth-pcap]|status|wait|pack; later ensures exactly one pty reader), `zsel.py` (enable listed RUN_TEST_GROUP/RUN_TEST_CASE), `zparse.py` (run folder -> results.tsv, failed_logs/<ID>_<name>.log), `zsummary.py` (summary.md), `zxlsx.py` (BB_SDK_AVV.xlsx column E "Zebu Result", match by name, daily backup `.bak-<date>-pre-zebu`) [s:404818df].
- Logs in ~/zebu_logs/<date>/ (runs/, failed_logs/, passed_logs/, STATUS.md, summary.md, selection_map.txt); a laptop crash at 14:58 on 2026-12-14 wiped /tmp and lost batch lists/ELFs (regenerated under ~/zebu_logs) [s:404818df].
- Earlier manual results: ~/zebu_logs/uart0*.log (2026-12-11) loaded into column E with the update-test-plan script and a local http.server faking the FRQ API: SDMA 5 Pass; switch 32 Pass / 35 Fail [s:5c9c9412].

### 9.4 Campaign results

| Date | Selection | Result | Evidence |
|---|---|---|---|
| 2026-12-14 | 94 ticked (fdb 19, learning 5, vlan 26, trap 18, fmr 4, statistics 22) | 82 Pass / 12 Fail; fails 027, 028 (to-CPU override port 5), 064 (TRAP_LLC_2), 062, 066, 071, 079 (trap, also FPGA), 111, 113, 125, 127 (SDMA mcast/bcast counted as unicast, also FPGA), 087 (PORT_STATE CPU exemption); all explained | [s:404818df] |
| 2026-12-14 run 12 | all 51 passing fdb/fmr/trap/statistics in one 1 MB ELF | 51/51 Pass (FW DONE 51 0, 1656M clocks) | [s:404818df] |
| 2026-12-14 run 13 | vlan + learning, 16 KB build | 31/31 Pass | [s:404818df] |
| 2026-12-15/16 | 9 new (fdb 007, 030, 031; vlan 043, 044, 045; trap 080; fmr 092, 094) | 4 Pass (043, 044, 092, 094); 007/030 339/512, 031 219/256, 045 1389/4095 (likely queue overflow past 8 KB threshold as ZeBu CPU is slower than PC sending; user left as Fail), 080 fails on FPGA too | [s:404818df] |
| 2026-12-16 | SDMA 17 tests with timing changes (TX/RX timeouts 1 ms -> 1 s, settles) | 17/17 Pass (268M clocks) | [s:404818df] |
| 2026-12-16 | 9 more switch | 8 Pass, 1 Fail (code 128 / plan 126 tx_flood_per_port) | [s:404818df] |
| Final tally (Confluence row 15) | switch 134 tests | 94 Pass, 18 Fail, 22 Not run; SDMA 31 tests: 17 Pass, 14 Not run | [s:79a470a6] |

- Other users blocked hosts (nvohra on 12-14, wjames zRci runs on 12-15); Claude refused to kill another user's process [s:404818df].
- ZeBu coverage reported as 68% in the MCUSDK-511 comment draft [s:845d97e4] static §4.5.

### 9.5 Documentation, commits, Jira

- Runbook `/home/amalviya/claude/zebu_avv_run.md` (Way A default, Way B documented) [s:95dc7d36].
- Confluence "ZeBu/BB Networking bring up, configs and issues" page 3660121252 (v2 publish, v3 SharePoint log links, v4 basic-test table, v5 heading "AVV test status on ZeBu" after Sah Swapnil Agrawal's inline comment) from ~/work/zebu_confluence_draft.md in ASD-STE100; the published command has `--eth-host 0:rgmii100,...` as the user wrote it (wrong: `--eth-host` takes no value) [s:845d97e4] [s:404818df].
- Commits: 3b964f8d / 16317905 "feat: ZeBu networking bring-up for AVV tests - ZeBu PHYs on MDIO bus 0 at 0..2 - FW DONE ends the ZeBu run"; 870612a0 / e2f772ec "test: Run only the 10 ZeBu basic tests with 8 KB SDMA queues" reverted by 35a3a06a / 2a0cac1f; remote branch `test/zebu-avv-runs` (pushed 2026-12-16); local `feat/zebu-networking-bringup-backup`; the KT doc names `feat/zebu-networking-bringup` [s:845d97e4] [s:9d7f55db] [c:16317905].
- 10 ZeBu basic tests: SDMA_AVV_004, 012, 018; SWITCH_AVV_004, 013, 021, 022, 026, 106, 120 (all Pass) [s:845d97e4] static §4.2.
- PR draft ~/work/zebu_pr.md "test: Run AVV tests on ZeBu with the automation scripts" (test/zebu-avv-runs -> dev); user rejected filler Testing/Impact text [s:b7143a78].
- Jira MCUSDK-511 "Selective AVV testing of TSN Switch on ZeBu release zfsoc_v0.5" (In Progress; first comment 2026-12-14); follow-up text corrected to branch test/zebu-avv-runs and "106 tests ran" (count unverified) [s:5c9c9412] [s:845d97e4] [s:9d7f55db].

---

## 10. Ethernet link-speed / platform issues (infra side)

- P-SoC tsn_005 bitfile (btc804): GMII 1G (GBL 0x000) loss-free; RGMII 100M (0x210) RX dead; MII 100M (0x220) TX long frames with bad CRC (tests 005 21/24, 006 67/80, 020 4421/4800); root cause FPGA top `rd_per1_subsys_top_c23.sv` drives gmii_p_gtx_clk at constant 125 MHz and ignores the PHY TX_CLK (nibble slips, ~57 ppm); fix owner FPGA team (vkadam1 project CL5121007_raven_rd_vu19p); not a Comcores bug [hist:2026-10-29] static §4.1 [s:0054ba76].
- 723 change found during 874_3_007 integration: ETS/FBS honour TC->frame type, reset 0 = preemptable, never transmit while Qbu verify is off; AVV sets TC2FT 0x22222222 (Express) [hist:2026-10-29] [s:597de286].
- `cco_hw_reset()` in 874_3_007 asserts GMII_RX.CLR on every port and only cco_link_status releases it, so the AVV init must release it [c:d76d15a0] (feat/avv_rgmii, unmerged).
- R-SoC bitfile: 10M RX fails (RGMII RX timed for 100M), TX at 10M works; KT summary "100M RX+TX OK, 1G only RX, 10M only TX"; experiments advertising 10M on port 0 broke ingress; reverted advice [s:8359bddf] [s:597de286] [s:13205f4a].
- AVV init uses PHY link status and resolved speed per port for GBL rate_sel and FMR PORT_SPEEDS; CPU/SDMA/gateway ports stay 1G [c:ffc304f9] [s:2c0792e6].
- Internal Jira draft (2026-12-29): retest eth1 egress corruption at 1G on the P-SoC RGMII bitfile CL5133103_rd_1c_4vc_cc_tsn_723_0_006_10base_t1s_022_20261119 with SDMA_AVV_021/022; GMII bitfile not found [s:a393efbf]. Jira (2026-12-11) "Test 1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005 bugs on 723_0_006 P-SoC (RGMII) with SW release 874_3_008" [s:5c9c9412].

---

## 11. Comcores upstream integration and git operations

- Driver/RTL drops followed: SW 874_3_006, 874_3_007, 874_0_007 (and 874_3_008 named for the P-SoC retest); RTL 722_0_003 -> 723_0_004 -> 723_0_005 -> 723_0_006 (723_0_007 expected for BB2.0) static §7 [s:5c9c9412].
- 2026-10-26..28 porting to 874_3_007: memory map changes, switch core reset for 4 vs 3 GMII ports, don't edit autogenerated P_CF_EN, register-test expected values [c:423a9295]; import of 723_0_005 GRM regmaps (6 MACsec instances, P_CF_EN=1) and re-registering ti_dp83865 [c:4ec2f132] [hist:2026-10-26].
- 2026-11-02 "fix: port AVV tests to the 874_0_007 driver and 723_0_005 register map" [c:8f88013d]; Jira on 874_3_007: ID/version registers zero and regmap base addresses differ from documentation (c22_mdio 0x2b9c vs 0x342c, c2x_gbl 0x2bbc vs 0x344c, d74_tx_mac 0x2b90 vs 0x3420) [hist:2026-10-27].
- Driver sources added to cco874_baremetal over time: cco_trap.c, cco_hash.c, cco_stats.c, cco_counter.c, cco_clock.c, tsn/qci.c, tsn/fmdb.c; `os_bf_shf` added to middleware/osa/cco_osa_baremetal.h (missing in baremetal OSA) [s:7a12723f] [s:42991a6a] [s:bb76c97c] [s:0054ba76] [s:ed329670].
- PHY driver table: duplicate `&ti_dp83865_driver` x3 from the 874_3_006 merge removed; default flags for Marvell 88E15XX / TI DP83867 / JLSemi JL2121 restored (review comment); Microchip LAN8742/LAN8830 must stay 0 (not compiled); commits b1dfc288 / 26c8b6d8 and 03ddabd4 "Group TI PHY drivers" [s:95dc7d36] [s:5141513f].
- Rebase/merge events: dev landing by Swapnil Agrawal on 2026-11-30 (52 rebased commits incl. 874_3_007); rebase of feat/avv_switch with `git checkout --ours -- middleware/` conflicts; test_reg_rd (Ganesh) vs avv_ioread32; merges c6c8dae2 / ed58082c of dev (ZeBu clock); 2026-12-15 rebase (66 linear commits vs 23 new dev commits incl. PR #67) verified with `git diff $(git merge-tree --write-tree feat/avv_switch_backup origin/dev) HEAD` [s:2c0792e6] [s:597de286] [s:5141513f].
- PR cleanup: regmap whitespace-only diffs restored from origin/dev, HARDWARE.md (deleted on dev by sagrawal) git rm, FreeRTOSConfig.h restored [s:597de286].
- History rewrite 2026-11-18: squashed "temp commit" 9623b97f split into 12-13 commits with a custom hunk-split tool (/tmp/split/tool.py), backups backup/pre-split, pre-reword, pre-reword2; user wanted one-line messages and no AI attribution [s:42991a6a].
- Repo skill `~/work/.claude/skills/comcores-upstream-integration` authored by sagrawal-mips (2026-10-22..12-04); Adarsh only merged it (see 12_ai_tooling_and_working_style.md) static §4.3.

---

## 12. diag_test bring-up command (infra for bring-up)

- 2026-10-03 merged commands (PR #50): PHY transmitter engine (BIST_CFG1 0x19 / BIST_CFG2 0x1A) and link check + raw SDMA packet [c:8fee56f6] (details in 03_ws_early_phy_register_tests.md).
- 2026-12-29 MCUSDK-383 rework on `feat/diag-bringup-recv`: `diag_bringup_recv_test_frame()` via pktgen_net_dump_open/recv/close (10 s timeout), print received DMAC/SMAC/VLAN/EtherType/first 42 bytes, send 5 x 60 B broadcast frames (EtherType 0x88B5), final plan filters broadcast DMAC with partner `sudo arping -I <if> -b -c 5 192.168.1.10`; loop over P_N_USED_ETH_PORTS; commit 8ff4af81 / 95cda0df; a cco_cli-style usage printer left in a stash [s:5e6a71a7].

---

## 13. Open items (infra)

- Board UART receive and PC partner have no handshake timeout; board hangs forever without a partner [s:0ce774a4] [s:32545721].
- `continue` bug in avv_learn_rx_frames / avv_fdb_rx_frames receive loops (timeout not advanced) suggested, not confirmed applied [s:42991a6a] [s:13205f4a].
- 16 KB vs 8 KB SDMA ingress queue decision for FPGA builds vs 512 KB SRAM_0; ZeBu 1 MB marker approach not on the main branch [s:845d97e4] [s:404818df].
- MRAM-linked tests_avv build not yet board-run; copy of latest test_automation.py to /srv/nfs/avv_automation on btc805 pending (no SSH from Claude) [s:ed329670].
- bench_002 FCS double count; sudo NOPASSWD for background tshark; 98 vs 85 Mbit/s cause unknown [s:0054ba76].
- Regression YAML branch, ZeBu branch, RGMII branch, reg-audit branch unmerged (see 11_code_inventory_git_tests.md and 14_open_items_handover.md) [s:13205f4a].
- ZeBu: FRQ host-script support request to sasaha; PC send gap for large bursts on ZeBu not applied; Confluence `--eth-host` command text wrong [s:846d40ca] [s:404818df] [s:845d97e4].
- btc805 PHY probe -5 (since 2026-11-16) and btc804 .prj/.cfg strap mismatch root causes never closed [s:854803da] [s:13205f4a].
