# 14 Open items and handover (state at 2026-12-30)
scope: Everything pending when the internship record was written (2026-12-30; internship ends 2026-12-31): unmerged branches and uncommitted work, known failing tests and why, unfinished/uncoded tests, Comcores questions awaiting answers, Jira tickets drafted but not filed, internal tickets, documentation fixes, infrastructure problems, and suggested next steps with a starting order for a successor.
see_also: 00_INDEX.md, 08_findings_rtl_bugs_catalog.md, 09_communications_jira_confluence.md, 10_deliverables_docs_presentations.md, 11_code_inventory_git_tests.md, 07_ws_infra_automation_runs.md, 06_ws_avv_fmr_stats_psfp.md

Sources: KT doc `~/some_imp_files/kt.md` (sections 3, 4, 6, 7), KT open-issue mining [s:13205f4a], memory TODO files, session notes, git state verified 2026-12-30 (`~/work`). Status words: OPEN = nothing done; PARTIAL = work started; WAITING = waiting for another party.

## 1. Where to start (successor quick path)

1. Read kt.md (`~/some_imp_files/kt.md`), Confluence AVV Findings page 3571122483 and the test plan `BB_SDK_AVV.xlsx` (columns D R-SoC, E ZeBu). [kt.md]
2. Check out `feat/avv_switch` (HEAD `7275199e`), configure `cmake --preset tests_avv -DTOOLCHAIN_DIR=~/tools/riscv-elf/v3.12/ -DCONFIG_PLATFORM=bumblebee`, confirm `CONFIG_PLATFORM:` in CMakeCache, build the 3 ELFs (`tests_avv_all`, `tests_avv_bench_sram`, `tests_avv_bench_tcm`). [11 §1] [m:check-cmake-platform-before-frq]
3. Start the PC partner on mipsbtc805 from `/srv/nfs/avv_automation` (copy the repo `test_automation.py` there first; it is out of date), e.g. `sudo -b env AVV_ETH_IFACE_0=<nic0> AVV_ETH_IFACE_1=<nic1> AVV_UART_BAUD=9600 setsid bash ./test_automation.sh /dev/ttyUSB1`; `sudo pkill -INT -f test_automation.py` after each upload; never add ttyUSB1 to the FRQ run's own UART list. [s:bb76c97c] [s:0b68ee4a] [s:ed329670]
4. Run the full suite on FRQ (http://mipsbtc805.mipstec.com:8000, pipeline `rsoc_nw_0.4.1_sram`, header X-FPGA-User); expected result is run 2659: 157 tests, 17 failures, listed in §3. Then `/update-test-plan 2659` to refresh column D. [s:5ac967d6]
5. Continue PSFP from SWITCH_AVV_152 (drafts in session 5f53c067), then the remaining TSN features in kt.md section 6 order: MQPRIO, CBS (Qav), TAS (Qbv), FRER, WRED, Qbu, PTP/ToD. [kt.md] [s:5f53c067]

## 2. Branches, commits and uncommitted work

| Item | State | Action needed | Evidence |
|---|---|---|---|
| `feat/avv_switch` 4 commits after PR #66 (`3ed2b407` bench_002 fix, `70300058` SDMA queues in TCM, `aa1c589a` 3 ELFs, `7275199e` PSFP 138-151) | Pushed, not in dev | Open a PR to dev | [c:7275199e] [11 §1] |
| `test/zebu-avv-runs` (`16317905` ZeBu bring-up, `e2f772ec` + revert `2a0cac1f`) | Pushed 2026-12-16, PR text `~/some_imp_files/zebu_pr.md` written, PR not created; MCUSDK-xxx placeholder in PR text | Drop the commit+revert pair, fill Jira id, create PR; note its `__sram_length=512K` defsym is under bumblebee and affects FPGA builds | [s:b7143a78] [s:9d7f55db] |
| kt.md says open branch `feat/zebu-networking-bringup` | Name no longer exists (rewritten; content = `test/zebu-avv-runs`, backup `feat/zebu-networking-bringup-backup`) | Update kt.md branch name | [s:87ea9e92] [s:9d7f55db] |
| `feat/regression-testing-rsoc` (`978d75ba`, `b8a4bdde`: tests_avv-nw.test.yaml, 9600 baud, timeout 1000 s) | Pushed 2026-11-17, never merged; ELF name in YAML predates the 3-ELF split (`tests_avv.elf`) | Rebase, point YAML at `tests_avv_all`, PR | [s:621eb77e] [c:aa1c589a] |
| `feat/diag-bringup-recv` (`95cda0df` recv support, MCUSDK-383) | Pushed, no PR; usage printer `diag_print_cmd_usage()` and bringup.h text only in `stash@{1}`; final plan (broadcast DA filter, partner `sudo arping -I <if> -b -c 5 192.168.1.10`, send 5 x 60 B before recv) state uncertain | Pop stash@{1}, commit, PR; MCUSDK-383 text was never fetched (WebFetch blocked) | [s:5e6a71a7] |
| `test/reg-audit-723_0_005` (`b5e86ac5`, table RAMs RW not WO) | Local only, built, never board-run | Board run, then PR or drop | [m:reg-audit-723-branch] |
| `feat/psfp-avv` + `stash@{0}` | Redundant (content in `7275199e`) | Delete after confirming | [11 §2.3] |
| `stash@{2}` "unsaved changes of psfp" | Source of the PSFP PC handlers restored 12-30 | Delete after confirming | [s:ed329670] |
| MRAM link fix for tests_avv (`-Wl,--defsym=__nvm_origin=0x40000000` for bumblebee, as in apps/1g_switch_freertos) | Applied and built in session ed329670 (12-30) but NOT in HEAD and not in any stash (verified 2026-12-30); MRAM AVV run 2638 was silent | Re-apply, build, run on FRQ pipeline `rsoc_v0.4.1_mram0` | [s:ed329670] [git grep 2026-12-30] |
| ZeBu-only helpers `avv_sdma_drain_rx()` (stale-frame TEST_SETUP assert), `AVV_STATS_WAIT_US` (1 s on ZeBu), `.zebu_sram1` marker, `FW DONE` marker, ZeBu lifetimes in test_automation.py | Only on test/zebu-avv-runs; not on feat/avv_switch | Decide merge; drain-in-setup also helps FPGA (run 1828 leftover frames) | [s:845d97e4] [s:2c0792e6] |
| Local branches `feat/avv_rgmii`, `fix/rom-exec-build-break-and-sram-bug`, `temp/phy-test-cases`, `feat/avv_statistics`, `0-a`, `backup/*` | Superseded/abandoned | Delete or archive | [11 §2] |
| Debug prints added during PSFP debug (`DBG` lines, TEST_LOG_ERROR) | Reported removed before `7275199e` (not re-verified line by line) | Grep `DBG` before next PR | [s:ed329670] |

## 3. Known failing tests (FRQ run 2659, 2026-12-30, R-SoC btc805, 723_0_005 RTL, CPU = SDMA 0 / port 4)

| Code ID | Name | Why it fails | Fix expected | Evidence |
|---|---|---|---|---|
| SWITCH_AVV_027 | switch_broadcast_cpu_override | BROADCAST_TO_CPU hard-wired to port P_N_PORTS-1 (SDMA 1), CPU is port 4 | CS-3671, fix in 723_0_007 | [m:flood-to-cpu-override-port5] |
| SWITCH_AVV_028 | switch_multicast_cpu_override | Same for MULTICAST_TO_CPU | CS-3671, 723_0_007 | same |
| SWITCH_AVV_062, 066, 071 | trap ethertype rule_capacity / miss_forwarding / rule_remove | Ethertype trap on tagged frame also delivered to FDB destination | CS-3612, 723_0_006 | [static_sources §7] |
| SWITCH_AVV_064 | switch_trap_llc_rule_capacity | TRAP_LLC_2 never traps (parser reads only LLC_1) | CS-3611, 723_0_006 | [m:trap-llc-2-dead-in-rtl] |
| SWITCH_AVV_079 | switch_trap_multiple_rule_match | Priority behaviour vs documented order (VLAN beats EtherType) | Doc fix in 723_0_006; also sheet text order mismatch | [s:242d1ae1] |
| SWITCH_AVV_080 | switch_trap_llc_tagged | VLAN-tagged 802.3/LLC never trapped (test now expects trap) | CS-3673, 723_0_006 | [s:be0a8bd0] |
| SWITCH_AVV_087 | fmr_cpu_traffic_forwarding_bypass | PORT_STATE disable_forwarding exempts only channel P_N_PORTS-1 | CS-3672, 723_0_007 | [m:jira-filed-port-state-cpu-exemption] |
| SWITCH_AVV_098, 099, fmr_ctf_forwarding_all_tcs | CTF + mirroring, CTF all TCs | Cut-through 100M->100M frames counted as TX but never received by link partner (no TX underflow); 1G/100M->10M works | CS-3715 filed, WAITING | [s:597de286] [kt.md] |
| SWITCH_AVV_111, 113 | stats_rx_mcast_sdma / rx_bcast_sdma | CPU (SDMA) port ingress stats count mcast/bcast as unicast | Jira drafted 2026-11-26; filing status unknown | [s:bb76c97c] |
| SWITCH_AVV_125, 127 (sheet 123, 125) | stats_tx_mcast_sdma / tx_bcast_sdma | CPU port egress stats count every frame as unicast | same Jira | same |
| SWITCH_AVV_128 (sheet 126) | stats_tx_flood_per_port | CPU-member pass expects bcast count 10, reads 0 (same root cause) | same Jira | [s:bb76c97c] [s:404818df] |

- Tests passing only because they assert current (buggy) behaviour, to be inverted when the fixed RTL arrives: SWITCH_AVV_996 (CAN gateway echo; CS-3678 "SW configuration"), SWITCH_AVV_998 (ethertype vs VLAN priority, old documented order), SWITCH_AVV_042 and 041 (priority-tagged frames keep VID 0; CS-3705 confirmed bug, fixed in 723_0_007: expected PVID), SDMA_AVV_997 x2 (queue-reset corruption, CS-3647 fixed in 723_0_006: assertions fail there). [s:87ea9e92] [s:3e095106] [s:854803da]
- Tests commented out of the runner: SDMA_AVV_017 sdma_ingress_disabled_queue (resets ingress, poisons later tests; 722 behaviour, sheet Fail), SDMA_AVV_026 sdma_all_ports_simultaneous_tx (see §6), SDMA_AVV_997 x2. [c:da6ebc9e] [c:a1bcbf8b]
- ZeBu-only failures left as Fail by user decision: SWITCH_AVV_007, 030, 031, 045 (large bursts lose ~1/3 of frames, likely SDMA queue overflow because the emulated CPU drains slower than the PC sends; PC gap 5 ms -> 50 ms under ZEBU_ETH_DIR proposed, not applied), plus 080 and 128 (same as FPGA). [s:404818df]

## 4. Unimplemented or blocked tests

| Area | IDs (sheet) | Blocker / note | Evidence |
|---|---|---|---|
| Register tests in AVV | SWITCH_AVV_000-003, SDMA_AVV_000-003 | Covered only by tests_baremetal register suites; no AVV TEST(); sheet shows Pass | [s:242d1ae1] |
| FMR CTF mode | 081-085 | CTF not observable by software (no counter); needs latency measurement or ILA build | [s:42991a6a] |
| FMR speed / bad FCS | 088-090; stats 114 rx_drop_eth | Board/PC cannot generate bad FCS (NIC appends FCS; TX MAC always appends CRC); needs NIC tx-fcs, FPGA-top VIO error injector, or external generator | [s:42991a6a] |
| FMR mirror integrity | 097 | Draft written 2026-12-04 (expected-frame callback), not applied; draft dir /tmp/fmr097 lost | [s:597de286] |
| CTF with FRER | 103, 104 | Blocked (FRER not set up) | [s:242d1ae1] |
| Queue drop counter | 133 switch_stats_q_drop_cnt_tests | Comcores answered (only enqueue-FIFO almost-full copies count); test design 2026-12-09: close TAS gates on ports 0,1,2,5, multicast from SDMA port 4, ~300 x 128 B, expect drop_count > 0 (almost-full threshold 988 of 1024 frame IDs) | [s:8fbde882] |
| PSFP | 134-137, 152-188 (41 rows) | 152-157 drafted in chat (SFI capacity, remove, sgi/fmi select, fm_en, sbdtofe); FMI, stream gate and SFI-stat tests not started; several plan rows contradict RTL readings (switch_sgate_cfg_ch_err_cycle_time, switch_sgate_gcl_list_max, switch_fmi_dei_marking, switch_fmi_cf) and need rewording | [s:5f53c067] [s:207ad18d] |
| SDMA plan-only | SDMA_AVV_027 sdma_bidirectional_loopback; sheet 026 name differs from code | Not coded | [s:242d1ae1] |
| Benchmarks | SWITCH_BENCH_001-006 (L2/L3/L4 throughput and latency eth0<->eth1) | Code benchmarks measure SDMA RX/TX only; forwarding throughput (pktgen + tshark, 58aa1132) and latency (needs HW timestamps) not implemented | [s:82684f90] [s:58aa1132] |
| Statistics ideas | forwarding-disable enqueue anomaly test (enqueued +1 with no drop flag, RTL prediction), WRED 100 %-drop test, clear-all tests that also check counting resumes, 130 dequeue vs enqueue comparison | Not implemented | [s:bb76c97c] [s:242d1ae1] |
| PTP / ToD | none in plan | No AVV test exercises PTP timestamping; ToD stride (~128 clocks) and HW_CLOCK_PERIOD_NS correctness unverified | [s:597f4964] [s:35810add] |

## 5. Comcores (vendor, CS project) items

### 5.1 Filed, awaiting answer or retest

| Ticket | Question / issue | State | Evidence |
|---|---|---|---|
| CS-3715 | "CTF mode: packet corruption seen on 100M to 100M port combination" | WAITING | [kt.md] |
| (no CS id recorded) CB BANK_SWITCH | CONFIGURATION 0x13f4 bank_switch_en reads 0; purpose of BANK_SWITCH 0x13f8 bank_a/bank_b | Filed 2026-12-22, WAITING | [m:todo-jira-cb-bank-switch-utility] |
| (no CS id) Flow meter colour/DEI | How incoming colour is set in colour-aware mode; does metering rewrite DEI | Filed 2026-12-22, WAITING | [m:todo-jira-flow-meter-color] |
| (no CS id) PCP2TC source PCP | With IPV[3]=0 does PCP2TC use wire PCP or CFG_PCP (0x12d0) regenerated PCP; our RTL reading: regenerated | Filed 2026-12-22, WAITING | [m:todo-jira-pcp2tc-source-pcp] |
| (no CS id) fmi_drop | Does STAT_FMI_DROP (0x1464) count yellow frames dropped with DOY=1 | Filed 2026-12-22, WAITING | [m:todo-jira-fmi-drop-counter] |
| CS-3647 | SDMA ingress frame corruption after queue reset | Comcores (Carlo) could not reproduce on ZCU102 with SW 008, then reproduced on 005 and confirmed fixed in 723_0_006; action: retest on 006 with SW 874_3_008 using `cco_api_dma_reset_queue()`, invert 997 tests | [s:854803da] [s:13205f4a] |
| CS-3671, CS-3672 | to-CPU override and PORT_STATE CPU exemption hard-wired to SDMA 1 | Fix announced for 723_0_007; action: retest on 007 bitfile | [static_sources §7] |
| CS-3705 | Priority-tagged frame keeps VID 0 | Confirmed bug, fixed in 723_0_007; action: rework SWITCH_AVV_041/042 to expect PVID, retest | [s:3e095106] |
| CS-3611, CS-3612, CS-3673 | LLC slot 2, ethertype on tagged, LLC tagged | Fix in 723_0_006; action: retest on P-SoC 006 bitfile | [static_sources §7] |
| CS-3654 | Ingress MSI-X IRQ bit never clears with HAL SW_READ_PTR | In Progress on 2026-11-17; action: follow up | [s:621eb77e] |
| CS-3566, CS-3612 | Register subset mismatch; ethertype trap on tagged frame | "Waiting for customer" on 2026-11-17: reply owed by MIPS side (later CS-3612 listed as fixed in 006) | [s:621eb77e] |
| Christopher follow-ups | Which release has switch_drop_count / mfs_drop_count (not in 723_0_005 regmap); do rx_undersize/oversize also never increment on CPU ports | Asked or drafted 2026-12-01; answers not recorded | [s:bb76c97c] |

### 5.2 Drafted or identified but not filed (as far as the records show)

| Topic | Draft location / state | Evidence |
|---|---|---|
| QCI/STI: no hardware flush; `cco_api_match_rule_remove()` leaves the STI entry valid (stale for reused stream handle) | `~/work/jira_qci_sti_delete_flush_draft.md` (2026-12-29; file no longer on disk) | [s:a393efbf] [m:todo-match-rule-remove-sti-cleanup] |
| GCL cycle time vs sum of entry intervals (no error flag; longer cycle holds last entry, shorter truncates, 0 never starts) | TODO only | [m:todo-jira-gcl-cycle-time-mismatch] |
| Coupling flag works only with CM=1 (colour-aware) | TODO only | [m:todo-jira-coupling-flag-color-aware-only] |
| SFI statistics: max_sdu_pass and gate_pass always equal | RTL-read 2026-12-19, not board-verified, not filed | [m:psfp-sfi-pass-counters-bug] |
| CB lookup sub-hash is the Table-0 (69-fold) value for Table 0, Table 1 and CAM; driver `cco_fmdb_insert_match_rule()` writes 70-fold for Table 1 (driver bug, hidden because ties go to Table 0); manual gives no function | Board-confirmed 2026-12-30 (runs 2648/2650/2653), not filed | [m:cb-subhash-table0-only] |
| Frame parser `sid_hash_vld` not gated with `if_vld` (LENGTH=1 gives fake CB lookups; explains driver "temporary fix for HW bug" clamp in fmdb.c) | RTL-read 2026-12-24; board test suggested | [s:a7927af6] |
| FLOOD_CONTROL.flooding_en also stops broadcast and multicast flooding (cannot disable unknown-unicast flood alone; driver header says otherwise) | Draft 2026-12-16; kt.md lists it under "Jiras to raise" | [s:87ea9e92] |
| CPU (SDMA) port statistics count mcast/bcast as unicast (both directions) | Draft 2026-11-26 | [s:bb76c97c] |
| SWITCH_CORE.CORE.clr (0x1280) has no internal effect; should it reset counters | Draft 2026-11-26 (RTL wording removed) | [s:bb76c97c] |
| SDMA egress: releasing a second egress queue while another sends gives partial frames / halt (SDMA_AVV_026) | Not filed; one confirming run proposed first (wait q1 drain before q0 SW_WRITE_PTR; read IN_FLIGHT_HW_READ_PTR) | [s:597de286] |
| Two SDMA instances purpose; manual says P_N_CPU_PORTS "Only 1 supported" vs delivered 3 | Draft 2026-11-18 | [s:81abe79c] |
| CTF validation method on FPGA (references CS-3592) | Draft 2026-11-17 | [s:621eb77e] |
| Gateway multicast echo (SWITCH_AVV_996) | Became CS-3678 per final deck | [static_sources §7] |
| Driver issues found by code reading: `cco_work_statistics` loop skips port 5; possible divide-by-zero in `cco_qci_sgate_validate_and_normalize_config` (gate enabled, 0 entries, cycle 0, past base time); past base time loses phase offset; hash_cfg stored in one field and read from another; no rollback in `cco_fmdb_hw_apply_changes`; driver CCO_QCI_MAX_STI_ENTRIES uses P_N_SFI | Not reported | [s:bb76c97c] [s:7a8536a7] [s:a7927af6] |
| Do NOT file: FMI CIR/EIR "244 kbit/s per unit" (corrected 2026-12-23: CIR[31:15], ~0.93 x bytes/s at 125 MHz) | Withdrawn | [m:todo-jira-fmi-cir-eir-unit] |

## 6. Technical investigations left open

| Item | Last state | Evidence |
|---|---|---|
| SDMA_AVV_026 multi-queue egress | Second-released queue sends 5 garbled frames (1664 B) or halts (HALT_Q_EGRESS) while HW_READ_PTR advances; deterministic after SDMA_AVV_004 (start offset 0x90); suspected d89_desc_tracker 128 B block bookkeeping; test commented out | [s:597de286] [s:32545721] |
| R-SoC RGMII speed asymmetry | RX+TX only at 100M; 1G RX only; 10M TX only (RGMII RX timed for 100M per release notes) | [kt.md] [s:8359bddf] |
| eth1 egress frame corruption | Seen on P-SoC tsn_005 bitfile with MII 100M (FPGA-top clocking, gtx_clk fixed 125 MHz); user says it was at 1G; retest on `CL5133103_rd_1c_4vc_cc_tsn_723_0_006_10base_t1s_022_20261119` (RGMII) with SDMA_AVV_021/022 drafted as internal Jira; GMII bitfile not found | [s:0054ba76] [s:a393efbf] |
| P-SoC 006 retest | Jira task 2026-12-11 "Test 1G_TSN_SWITCH_SUBSYSTEM_SRC_723_0_005 bugs on 723_0_006 P-SoC (RGMII) with SW release 874_3_008" (integrate 874_3_008 in a new branch) not started | [s:5c9c9412] |
| 723_0_007 RTL | Test when bitfile is out; reply on Comcores tickets | [kt.md] |
| RX throughput 98 vs 85 Mbit/s | Run 1950 (98.71) not reproducible (run 1948 same code 85.40); current ceiling ~6,800 fps (82.21 Mbit/s at 1518 B, CPU-bound at 10 MHz); DTCM queues much faster (64 B 36.29 vs 3.49 Mbit/s) | [s:0054ba76] [s:a393efbf] |
| bench_002 TX | ~1,118-1,230 fps regardless of size (~810 us per frame fixed cost, CPU loop bound); tshark byte count includes FCS on this NIC, so verify `3ed2b407` FCS accounting does not double count | [s:0054ba76] |
| mcycle CSR reads 0 on the RV32 core | Unexplained; use `csr_read_time()` | [s:42991a6a] |
| Interrupt wiring | EDGE_RISING set only inside SDMA_AVV_011; platform `irq_map.h` sources 600/601 still LEVEL_RISING, lwip_glue interrupt path has same problem; HAL ISR cannot tell SDMA instance; `sdma_irq_msix_ack_i` wiring unconfirmed | [m:sdma-ingress-irq-is-pulse] [s:13205f4a] |
| SDMA queue size vs SRAM | 16 KB queues required (8 KB = drop threshold) but full suite uses 958,584 B of 1 MB SRAM (~47 KB spare with PSFP); SRAM_1 power-up options (prestart.S draft, NOLOAD section, loader) unresolved; ZeBu limited to SRAM_0 unless marker trick | [s:ed329670] [s:845d97e4] [s:b7143a78] |
| Receive-loop hang | `continue` skips the timeout increment in `avv_learn_rx_frames` (avv_learning.c ~92) and `avv_fdb_rx_frames` (avv_fdb.c ~124) when IRQ bit set but no consumable descriptor | [s:42991a6a] [s:13205f4a] |
| Board waits forever | `avv_auto_uart_recv_line()` / `avv_auto_start()` have no timeout; a dead or duplicate PC listener hangs the run | [s:0ce774a4] [s:404818df] |
| `avv_init()` failure not counted | avv_main.c returns without `Unity.TestFailures++` (ETH_SS path fixed) | [git show 2026-12-30] |
| SRAM cacheable build | UART1 handshake hang with SOC_SRAM0_CACHEABLE=1 (11-20); TCM variant runs cached, full suite still uncached | [s:82684f90] |
| Queue stats attribution | Enqueue on ingress-port slot, dequeue on egress slot (inferred from passes) vs Christopher's per-egress description; SWITCH_AVV_134 flaky (+1 dequeue) | [s:bb76c97c] [s:be0a8bd0] |
| MASK_BYTES bit-to-byte mapping for bytes >= 16 | Possible driver/RTL mismatch, matters for switch_cb_match_mask_regions; board check needed | [s:207ad18d] |
| Gate processing | GCL LEN >= 31 possibly ignored; base/cycle time shared by all 4 gates (RTL reading) | [s:3037f299] |
| btc805 / btc804 boards | PHY probe -5 episodes after reprograms; btc804 proFPGA `.prj` straps differ from `.cfg`; FRQ run pipelines lack SRAM ECC_CNFG write | [s:854803da] [s:95dc7d36] |
| ZeBu | One emulation per host; avv_init ~32 M clocks due to byte-wise memset on uncached SRAM_0; FRQ btc803 cannot drive host automation (request to sasaha drafted); 40 switch/SDMA tests not run on ZeBu | [s:95dc7d36] [s:846d40ca] [s:404818df] |
| Test hygiene | PC NIC background traffic (ARP, mDNS, IPv6 ND) pollutes CPU-queue counts; quiet with nmcli unmanaged + addr flush, arp off, IPv6 off | [s:7a12723f] [s:a393efbf] |

## 7. Documentation and records to fix

| Item | Fix | Evidence |
|---|---|---|
| BB_SDK_AVV.xlsx | Update column D from run 2659 (PSFP 138-151 Pass); rename 149/150 to `_policed` and fix descriptions; 143 name; 151/157 MaxSDU text; feature-coverage IDs; row 92 stale note; SDMA 000-003 provenance; reconcile `~/BB_SDK_AVV/` copy with master; recalc dashboard (F9) | [s:5ac967d6] [s:242d1ae1] [s:5f53c067] |
| `~/some_imp_files/psfp_design.md` | Lines 157-158 "Frames That PSFP Does Not Check" wrong (trapped/CPU frames are policed); one paragraph about identifying bad streams overclaims; publish to Confluence Design Notes folder 3515646296 | [s:ed329670] [s:207ad18d] |
| Confluence ZeBu page 3660121252 | Command shows `--eth-host 0:rgmii100,...` (wrong: `--eth ... --eth-host`); linked logs are 2026-12-11 runs of older code, `870612a0` never run on ZeBu; Swapnil's inline comment (2026-12-15) not resolved | [s:845d97e4] |
| Confluence AVV Findings 3571122483 | Add issue 12 to the "005 release issues" summary line; replace CS placeholders; add CTF 100M (CS-3715), CB sub-hash, PSFP policing facts if wanted | [s:3e095106] [s:13205f4a] |
| Confluence Benchmarks 3678602812 | run2610 SharePoint log link left TBD | [s:a393efbf] |
| kt.md | Branch name `feat/zebu-networking-bringup`; missing "Port, PHY, MDIO" section; `<repo link>` for Comcores Jira responses | [s:13205f4a] |
| `~/claude/03_fpga_board_and_scripts.md` | VLAN test ID ranges stale since 2026-11-12 renumber | [s:42991a6a] |
| `~/docs/queue_drop_count_reasons.md` | RTL table wrong (lookup drops do not count; run 1784) | [s:bb76c97c] |
| Internal Jira | MCUSDK-511 ZeBu comment (68 % coverage) drafted, posting by user unconfirmed; MCUSDK-542 (PSFP sub-task of MCUSDK-464) updated, "AI_Generated" label added by skill; MCUSDK-546/547 comment text written | [s:845d97e4] [s:9d7f55db] [s:0054ba76] |
| Lost drafts | steps.md, automation.md, jira_*_draft.md, trap_debugging.md, avv_known_issues_722.md, freertos.md no longer on disk (2026-12-30); content survives in transcripts under `~/claude_adarsh/transcripts/` and in 10_deliverables_docs_presentations.md | [find 2026-12-30] |
| Deliverables pending user | Final deck title rename and challenges slide unconfirmed (deck already presented 12-23); end-term report: real throughput numbers for section 7.4, TOC field update, completion certificate | [s:47a8fb3b] [s:affdc2e6] |

## 8. Security / housekeeping

- Atlassian API tokens were pasted in prompts on 2026-11-02, 2026-12-05 and 2026-12-14 (present in 7 transcripts); user stated on 2026-12-18 the token was already revoked; credentials excluded from `~/claude_adarsh`. Current API login is `adarshkumar.malviya@globalfoundries.com` (old mips.com account dead). [hist:2026-12-18] [m:atlassian-account-email]
- FPGA board rules for whoever continues: ask before programming a bitfile, always take the lock (`fpga_ctl acquire`), never force-release, close only own UART session, release at the end. [m:fpga-board-run-rules]
