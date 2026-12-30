# Batch 10 notes (digests 061-074, 2026-12-29..2026-12-30)

## 5e6a71a7 | 2026-12-29..2026-12-29 | /home/amalviya/work | untracked-file cleanup, diag_test bringup recv (MCUSDK-383), diag usage printer, 3-ELF AVV CMake
- goal: (1) move untracked scratch files to `files_to_remove/`; (2) rework `diag_test bringup` per Jira MCUSDK-383 (receive + parse frames from partner PC); (3) add a cco_cli-style usage printer to `diag_test`; (4) CMake change so tests_avv produces 3 ELFs (all/SRAM, bench/SRAM, bench/DTCM+cached); (5) amend commit msg. Session named "bringup-recv".
- work_done:
  - Listed untracked files (scratch .md: kt.md, jira.md, psfp_design.md, psfp_test_case.md, statistics.md, zebu_*.md, run1955_uart0.log, run2584_uart0.log, sdma_rx_throughput_sweep.md, tsn_switch_summary_draft.md, vlan_jira.md, final_intern_ppt.md, .vscode, zebu_auto/, scripts/__pycache__). Asked user about `tests/tests_avv/inc/avv_psfp.h` + `src/avv_psfp.c` (real sources) -> user: leave in place. Moved everything else into `~/work/files_to_remove/` (later seen as `~/some_imp_files` in session 315c4246).
  - diag_test bringup (branch `feat/diag-bringup-recv`, files `middleware/diag_test/bringup.c`, `bringup.h`, `diag.c`, `diag.h`): Jira MCUSDK-383 at wavecomp.atlassian.net was not fetchable (WebFetch domain blocked), so user dictated the plan.
  - Draft 1: replace send-only `diag_bringup_send_test_frame()` with `diag_bringup_recv_test_frame()` using `pktgen_net_dump_open/recv/close` with 10 s timeout (`BRINGUP_RX_TIMEOUT_MS 10000`), print partner-PC command (`pktgen raw <ifname> <hex>` from `docs/pktgen/USER_MANUAL.md`), and `diag_bringup_print_received()` printing DMAC, SMAC, tagged (TPID 0x8100 at offset 12), VID/PCP/DEI, ethertype, first 42 bytes (`BRINGUP_RX_DUMP_BYTES 42`, buf 1518).
  - Draft 2 per user: insert dummy-DMAC static FDB entry (`02:00:00:00:00:<port>`) via `cco_api_fdb_insert(port, mac, pvid)`; read live PVID/AFT via `cco_api_vlan_get_pvid` / `cco_api_vlan_get_aft` (AFT 0 untagged-only, 1 tagged-only, 3 all) and print "Required frame header specification"; DMAC memcmp filter loop with `pktgen_net_uptime_ms()` deadline; FDB entry removed on every exit path. User stressed log words were placeholders, be creative.
  - Applied edits on `feat/diag-bringup-recv` with the codebase's dual-print convention (`#if !USE_CCO_LOGLEVEL os_printf ... #else CCO_LOG ... #endif`); fixed stray `e#define` char on line 28.
  - User asked whether `P_N_USED_ETH_PORTS` usable in bringup.c: yes (bringup.c includes `cco874/cco.h` -> `cco_config.h`); loop in `diag_handle_bringup()` switched from `P_N_ETH_PORTS` to `P_N_USED_ETH_PORTS`.
  - Usage printer: found no help in diag_test (only lists cmd names). Drafted `diag_print_cmd_usage()` modelled on `cco_cli_tsnss/libcli.c` `cli_help_show_one`/`cli_cmd_help_show`. Iterations: verbose -> user wanted shorter since "rsoc is very slow, shell is also slow" -> over-trimmed draft rejected as "too small" -> final: no "Enter" word, no `(int)` type, `[required]/[optional] - desc (default: X)`, "(no arguments)". Trimmed `bringup.h` phy_tx arg descriptions ("Port number", "Packet length: 1514 or 60 Bytes", "Payload to send. Max 1 Byte", "Number of packets to send. 1, 10 or 100"); `diag.c:135` error -> "Error: Missing value for '%s'". Then made `diag_test phy_tx <bad>` print only that command's usage (else branch after `diag_parse_args` fails); `diag_test`/`diag_test bogus` prints all commands.
  - Compact; later found the usage-printer work sat in `git stash@{0}` ("WIP diag-bringup-recv before switching to feat/avv_switch for benchmark run"), never committed; recv rewrite committed as `8ff4af81` "feat: Add support for the recv functionality for diag_test bringup command" (bringup.c +207/-17). Stash pop question left open.
  - CMake (branch feat/avv_switch): `tests/tests_avv/CMakeLists.txt` rewritten into `AVV_VARIANTS` foreach loop producing `tests_avv_all` (AVV_SDMA_BUF_IN_TCM=0, SOC_SRAM0_CACHEABLE=0, all groups), `tests_avv_bench_sram` (0/0, TEST_GROUP_SEL="benchmark"), `tests_avv_bench_tcm` (TCM=1, cacheable=1, benchmark). Because `soc` is a shared STATIC lib built once per configure (bsp/product/soc/bumblebee), added `soc_cacheable` clone of soc.c compiled with SOC_SRAM0_CACHEABLE=1, chosen per-variant via `${SOC_LIB}`. User asked simpler/no comments -> comma-separated variant list `"all,0,0," "bench_sram,0,0,benchmark" "bench_tcm,1,1,benchmark"`.
  - `AVV_SDMA_BUF_IN_TCM` (default 0 in `avv_eth_common.h`): 1 puts SDMA buf at `SOC_DTCM_BASE` and forces TC count 1 (`AVV_SDMA_TCM_N_TCS`); 0 uses static `sdma_dma_buf[]`.
  - Build issues: old `--target=tests_avv` no longer exists. First build: all and bench_sram failed link "Static sections collide with stack" (sram 1017592 B / 1 MB, 97.05%); bench_tcm linked (47%). text/data identical across variants (TEST_GROUP_SEL is runtime filter only); bss 0xb65f8 vs 0x36578; ~524 KB `sdma_dma_buf` is the difference. Fixed bug: `-DTEST_GROUP=benchmark` leaked into tests_avv_all via `elseif(TEST_GROUP)` fallback -> removed fallback.
  - User commented out RUN_TEST_GROUPs; explained that doesn't shrink image (sources still in target_sources; .bss dominated by sdma_dma_buf). Later sizes: all 855,100 B (81.55%), bench_sram 855,116, bench_tcm 330,700 (31.5%). `tests_baremetal_rom` separately overflows rom (33 KB/32 KB, by 1024 B).
  - Drafted amended commit message for `546cd1f2` "feat: Add support generating 3 different Elf's under the AVV test preset" (later appears as aa1c589a in git log).
  - Back to bringup: user said aim was send multiple + receive multiple, and partner command didn't work (placeholders in hex). Added `diag_bringup_send_test_frames()` (5 x 60 B broadcast, EtherType 0x88B5), receive loop collecting up to `BRINGUP_RX_FRAME_COUNT 5`; partner cmd `pktgen test burst <if> 02:00:00:00:00:00 64 5` (untagged/all) or `for i in $(seq 1 5); do pktgen raw <if> <hex>; done` (tagged). User: don't call send from recv -> moved send call into `diag_handle_bringup()` before recv.
  - btc805 partner PC NIC is `enp44s0`; `pktgen` not installed there (must build from `middleware/pktgen/pktgen_tsnss` with make + setcap cap_net_raw,cap_net_admin).
  - Final change of plan (11:02): no FDB entry; filter on broadcast DMAC ff:ff:ff:ff:ff:ff; partner command `sudo arping -I <partner_ifname> -b -c 5 192.168.1.10`.
- findings: P_N_ETH_PORTS=3 (IP ports, HW-indexed) vs P_N_USED_ETH_PORTS = P_N_BOARD_ETH_PORTS=2 (proFPGA board wires 2 PHYs) unless CCO_CFG_LIMIT_USED_ETH_PORTS=0 (`cco_config.h:1023`); PHY/MDIO/SDMA/network stack should use USED. Unity TEST_GROUP_SEL doesn't remove code. STATIC lib compile definitions can't vary per consumer.
- outcome: diag bringup recv done on branch (latest edits uncommitted at end); usage printer in stash; 3-ELF CMake committed by user.
- artifacts: branch feat/diag-bringup-recv, commit 8ff4af81, stash@{0}; tests/tests_avv/CMakeLists.txt (AVV_VARIANTS, soc_cacheable), commit aa1c589a; files_to_remove/.
- skills_tech: C embedded CLI, FreeRTOS/lwIP, pktgen raw sockets, 802.1Q parsing, CMake (foreach, STATIC libs, per-target defs), GNU ld map/size analysis, git stash.
- people: none named.
- user_prefs: explicit "apply edit to the current branch" overrode no-code-edit default for this scope; terse output for slow RSoC shell but keep option info; no comments in CMake, keep close to original; separate send/recv functions (no mixing); placeholder log words not to be quoted.
- open_items: pop stash@{0} usage-printer; commit final bringup edits; MCUSDK-383 ticket content never fetched.
- overlap: 72 ed329670 (MRAM linker, PSFP build on same CMake); 4aef02f1 (kt.md); 315c4246 (some_imp_files).

## 4aef02f1 | 2026-12-29..2026-12-29 | /home/amalviya/work | find KT chat and rewrite kt.md section 5
- goal: locate session that prepared KT document; rewrite deleted section "5. How I work: from test plan to code" in kt.md.
- work_done: grepped ~/.claude/projects jsonl; kt.md edited in session 13205f4a (from 2026-12-17); also 47a8fb3b had methodology version. Merged both into kt.md section 5.
- findings: Version A (13205f4a) 7 steps: read Comcores manual/regmap -> take test-plan row (ID, name, desc, expected) -> write test in `tests/tests_avv/src/` named `<ID>_<name>`, add to runner -> add PC-side handler in `test_automation.py` -> run FPGA then ZeBu -> if fail decide test vs IP bug; IP bug -> 99x reproducer, Comcores Jira, AVV Findings page -> update test plan column D/E. Version B (47a8fb3b) methodology: start from register map (e.g. `cfg_vlan_txp`), separate generic 802.1Q from Comcores-specific, connect tables (FDB, VLAN, trap), use Claude to verify, cover every permutation following frame flow (e.g. tagged/untagged ingress x kept/stripped egress = 4), don't think about feasibility while writing cases, clear ID + motive description, refine description while coding.
- outcome: done; kt.md section 5 rewritten.
- artifacts: /home/amalviya/work/kt.md.
- skills_tech: transcript forensics, documentation.
- overlap: 13205f4a, 47a8fb3b (earlier batches).

## 030e2d32 | 2026-12-29 | /home/amalviya/work | GitHub SSH key question (trivial)
- goal: user asked about GitHub SSH keys (one key for many repos? install keys in several places?). No answer recorded in digest.
- outcome: unclear/abandoned.

## 315c4246 | 2026-12-29..2026-12-29 | /home/amalviya/work | export Claude chats/skills/tools to ~/claude_adarsh
- goal: update `~/claude_adarsh` export with all chats across WSL (excluding presentation-making chats), include ZeBu run tooling, and anything else needed for a handover.
- work_done:
  - Existing export had README, knowledge_base, memory, skills (35), transcripts (2026-11-16..12-18).
  - Copied 19 new sessions (2026-12-21..12-29) with subagent folders from ~/.claude/projects/-home-amalviya-work; excluded final intern presentation session 47a8fb3b (24 MB pptx work) and aditi_presentation project; kept small lookup chat a1055e42.
  - Synced 10 new memory files (cb-subhash, test-description-guidelines, several todo-jira-*), excluded final-ppt-hand-edited.md, updated MEMORY.md index.
  - Skills checked across ~/.claude/skills, ~/claude/work-repo/.claude/skills, ~/MIPS_ClaudeSseum/.claude/skills, ~/work/.claude/skills: only __pycache__ drift.
  - No packaged ZeBu skill exists; ZeBu tooling found in `~/some_imp_files/zebu_auto/` (zrun.sh, zparse.py, zsel.py, zsummary.py, zxlsx.py) + zebu_avv_run.md, zebu_basic_tests.md, zebu_confluence_draft.md, zebu_pr.md -> copied to `~/claude_adarsh/zebu/`.
  - zrun.sh: one tests_avv run on ZeBu kit host mipseph802 over ssh (`stop|clean|start [-c N] [--eth-pcap]|status|wait|pack`), uses U0.M2, KIT=/home/cgogulamudi/work/emu_ws/ep1/bb_emu_kit_v0758_20261126, ELF=$HOME/tests_avv.elf; needs $AUTO/test_automation.py and venv (missing). Added test_automation.py/.sh from repo, requirements.txt (scapy), zebu/README.md documenting host-specific blockers (ssh access to mipseph802, own kit copy, built ELF).
  - Added `tools/automation_scripts/elf_to_axi_tcl.py`, `tools/test_plans/BB_SDK_AVV.xlsx`, `templates/jira.json.example`; permission classifier blocked catting ~/.claude/jira.json (credentials) — not touched.
- findings: test_automation.py is the UART1 partner; only dependency scapy; needs raw socket rights.
- outcome: done.
- artifacts: ~/claude_adarsh/{transcripts,memory,zebu,tools,templates,README.md}.
- skills_tech: handover packaging, bash/python.
- people: cgogulamudi (owner of ZeBu kit path, role unclear).
- user_prefs: exclude presentation chats; add as many supporting things as possible, RTL excluded.
- overlap: KT/handover theme (4aef02f1).

## b0911252 | 2026-12-29 | /home/amalviya/Adarsh_Shared | install asd-ste100 skill (trivial)
- goal: `npx skills add danyuchn/asd-ste100-skill`. No result recorded.

## 66b51e63 | 2026-12-29 | /home/amalviya/Adarsh_Shared | asd-ste100 skill check (trivial)
- goal: confirm skill present. Claude confirmed `.claude/skills/asd-ste100/` with `scripts/ste-lint.py` (Simplified Technical English rewriting). No use.

## 153f30e8 | 2026-12-29 | /home/amalviya/Adarsh_Shared | presentation prep start, failed (API error)
- goal: read friend Gaurav's internship report/PPT + senior's templates as prep. pip blocked (PEP 668); repeated "API Error: 400 duplicate document names". Abandoned; redone in 5b60b7a2 (also failed) and d75ee96f.

## 5b60b7a2 | 2026-12-29 | /home/amalviya/Adarsh_Shared | same request, failed
- pip SSL CERTIFICATE_VERIFY_FAILED; same API 400 error. Abandoned -> d75ee96f.

## 68fc5c3b | 2026-12-29 | /home/amalviya/Adarsh_Shared | empty session (trivial)

## d75ee96f | 2026-12-29..2026-12-30 | /home/amalviya/Adarsh_Shared | "presentation maker" -> Aditi Sloop presentation (friend's deck)
- goal: build an internship presentation following senior Tilak Sharma's PPT template, using friend Gaurav Singh's Sloop report for company info. Initially framed as user's own; at 20:27 user clarified it is for friend Aditi (Aditi Suman, 2023UME1936, Mechanical Engg). Not Adarsh's own GF internship work.
- work_done:
  - No pypdf/pptx/docx; wrote stdlib PDF text extractor (/tmp/pdftxt.py) and read OOXML zips directly. Read Gaurav_Internship_Report.pdf (Swyclr Ventures Pvt. Ltd., Jaipur; Sloop swap/auction app; Director Mr. Priyansh Joshi; supervisor Dr. Anil Swarnkar, EE), Tilak's pptx (JSL Hisar, 26 slides, 16:9), Arin Tanwer's NBC report docx (A4, TNR 12, borders, Roman front-matter).
  - Read Travel-Recommendation-System Jupyter_code.py: TF-IDF + cosine similarity content-based city recs (top-10) and user-user profile similarity (top-5) "collaborative"; flagged off-by-one bug, not true CF, unmerged lists, NaN risk, gender bias.
  - Outline/timeline invented with user's permission (ramp-up, exploratory study, mentor decision, learning, implementation, testing, demo; 19 May–21 Jul 2026); models evaluated: popularity, content, collaborative, matrix factorisation.
  - Built two B/W templates with hand-rolled pptx writer (/tmp/deckgen/pptlib.py, build.py) in `Presentation Deck/` (Template_1_Classic.pptx, Template_2_Framed.pptx), render-checked through Windows PowerPoint COM via powershell.exe.
  - Built final deck from Presentation_Outline.md (written by session 82b94e63): `Aditi_Sloop_Presentation.pptx` (18 -> 19 slides), speaker notes on slide 10, added drawn diagrams (TF-IDF, cosine 2D vectors A(4,1.5) B(2,3) θ≈36°, similarity matrices, hybrid flow, Precision@10 bar chart, cold-start decision chart, roadmap), extracted Sloop logo + app screen from Gaurav's PDFs (Windows.Data.Pdf rendering), enlarged diagram text per user.
  - Sent overview to peer session via SendMessage.
- outcome: done (deck for Aditi).
- artifacts: /home/amalviya/Adarsh_Shared/Presentation Deck/ (later moved to Adarsh_Shared/Aditi_Training_Seminar/), memory internship-report-ppt-task.md.
- skills_tech: OOXML hand generation, PowerPoint COM automation from WSL, PDF stream parsing, recommender systems explanation.
- people: Gaurav Singh (friend, intern at Swyclr), Tilak Sharma / Arin Tanwer (seniors, templates), Aditi Suman (friend, deck owner), Mr. Priyansh Joshi (Swyclr director).
- user_prefs: plain black/white "not AI-made" look; text in boxes should be bigger when space allows; don't mention "Tinder".
- overlap: 82b94e63 (outline + report for Aditi).

## 82b94e63 | 2026-12-29..2026-12-30 | /home/amalviya/Adarsh_Shared | Aditi presentation outline + Aditi 40-page report
- goal: create Presentation_Outline.md from "presentation maker" session; refine content; then generate a ≥30-page Word report (diagrams + maths) for Aditi.
- work_done:
  - Cross-session messaging (ListAgents/SendMessage) with "presentation maker"; read its transcript directly. Wrote Presentation_Outline.md (20 -> 18 slides after removing mentor-decision and travel-prototype slides; replaced "Tinder-style" with "Card-based swipe feed"; Option A Show Interest -> Chat with Seller -> Purchase; added 14 product variables; user-profile signals; weighted interaction score Purchase=5, Request=4, Chat=3, Right swipe=2, Long view=1, Left=−1).
  - Explained hybrid score Final = w1·Content + w2·Collab with worked example (Riya), collaborative score as similarity-weighted average /5, handling of non-interacting similar users (count as 0; none -> 0).
  - Report_Outline.md (≥30 pages, Arin's format). Checked docx skill; pip/npm blocked by SSL inspection; user installed python3-defusedxml, pandoc, poppler-utils via apt. Round-trip test on Arin's docx OK (51 pages).
  - Built new report from scratch (~/aditi_report_build/docxlib.py, diagrams.py rendering SVG->PNG via headless Edge, build_report.py): 40 pages (10 front + 30 body), 19 diagrams, 12 equations, 28 tables, auto cross-refs, TOC via Word COM.
  - Attempt to strip Word's auto "GF Confidential – Need to know" sensitivity label was blocked by permission classifier; Claude stopped and left it to user.
- outcome: done; report in Aditi_Training_Seminar/Report/Aditi_Suman_Internship_Report.docx/.pdf.
- artifacts: Adarsh_Shared/Aditi_Training_Seminar/{Presentation_Outline.md, Report_Outline.md, Report/}; ~/aditi_report_build/.
- skills_tech: OOXML docx generation (OMML equations, fields), Word COM, SVG diagrams.
- people: Aditi Suman; faculty names from Arin's declaration (Prof. G. D. Agarwal, Prof. Harlal Singh Mali, Dr. Surendra Singh Godara, Dr. Vineet Kumar Saxena).
- user_prefs: suggest first, edit only after acceptance; outline only, no unnecessary info.
- overlap: d75ee96f; toolchain reused in affdc2e6.

## ed329670 | 2026-12-30..2026-12-30 | /home/amalviya/work | MRAM linker debug, SRAM budget, PSFP build/debug on btc805 FRQ, CB sub-hash fix, trapped/CPU PSFP finding
- goal: use fpga-run skill (~/claude/work-repo/.claude/skills/fpga-run) to run on btc805; check MRAM-linked AVV; size optimisations to fit in SRAM; build PSFP tests on new branch; debug FRQ runs 2648/2652; fix tests 140/141/145/149/150; commit message.
- work_done:
  - fpga-run skill lives at `.claude/skills/fpga-run` (description names btc804); used FRQ REST API at http://mipsbtc805.mipstec.com:8000 (`/api/runs`, `/api/runs/<id>/uart/0.log`, `/api/uploads`, `/api/pipelines`, `/kill`; X-FPGA-User header required, user "Adarsh").
  - User said run 2683; doesn't exist; latest 2638 (tests_avv_all.bin MRAM-linked, pipeline `rsoc_v0.4.1_mram0`, ttyUSB0, bitfile release_20261115_RSoC_NWK_MTR_757_la-corvi-vpx) gave silent UART (1 null byte), killed. Run 2637 same pipeline with SRAM-linked AVV: `116 Tests 18 Failures 0 Ignored`. FreeRTOS run 2639 (1g_switch_freertos.bin) booted.
  - RCA: both use `bsp/product/m8500/config/corvi_mram.ld` where `__nvm_origin` defaults 0x60000000; `apps/1g_switch_freertos/CMakeLists.txt:56-58` overrides `-Wl,--defsym=__nvm_origin=0x40000000` for bumblebee (Bumblebee MRAM_0 at 0x40000000). AVV lacked the override -> entry 0x60000000 (no MRAM there). Added the same `if(CONFIG_PLATFORM STREQUAL "bumblebee") target_link_options(... __nvm_origin=0x40000000)` in tests_avv foreach; rebuilt: entry 0x40000000, .data LMA 0x4000fd08. (User asked "add that fix".)
  - SRAM-fit analysis (no MRAM): full suite links into corvi_sram.ld at 958,584 B / 1 MB (91%), ~57 KB free after 16 KB heap+16 KB stack. Breakdown: sdma_dma_buf 512 KB, g_avv_ccod (struct cco_data) 147 KB (150,296 B; fdb 15,376, fdb_tmp_rehash 15,376, fmdb 15,600, vlan 8,844, macsec 17.4 KB, frer 23.5 KB, qci 27 KB, ptp_info 5.9 KB), .text 139 KB, .rodata 70 KB, loopback_q_buf 32 KB (avv_sdma_egress.c:447), g_platformIrqMap 22 KB, gw_rxq_buf 16 KB (avv_fdb.c:1467), cco_err_strings+errno 9 KB. Build already Release -Os -flto --gc-sections. Suggestions: disable CCO_CFG_MACSEC_ENABLED (FRER needed for PSFP CB tests), share loopback/gw buffers, trim IRQ map, fdb_tmp_rehash, error strings, g_avv_vlan_vid_seen bool[4096] -> bitmap, heap reserve. gdb missing libtinfo.so.5; used readelf DWARF.
  - PSFP size probe: +8.9 KB -> 967,480 B (92.3%), ~47 KB free. Needed: cco874_baremetal lacked `tsn/qci.c`, `tsn/fmdb.c`, `cco_clock.c`; `os_bf_shf` missing in baremetal OSA.
  - On new branch `feat/psfp-avv`: added avv_psfp.c to AVV_SRCS, `RUN_TEST_GROUP(psfp)` after benchmark in avv_main.c, 3 driver sources to `third_party/drivers/cco874/CMakeLists.txt`, `#define os_bf_shf(_m) ((unsigned int)__bf_shf(_m))` in `middleware/osa/cco_osa_baremetal.h`. All 3 ELFs build: all 967,288 B (92.25%), bench_sram 967,544, bench_tcm 443,128.
  - Run 2648 (pipeline rsoc_nw_0.4.1_sram) SWITCH_AVV_138 failed `avv_psfp.c:232` sfi filter_match expected 1 was 0. RTL read (723_0_006 `d74_frame_parser.sv`, `d74_hash_functions_pkg.sv` xor_folding69_cb_key, `d74_cb_lookup_engine.sv`): sid_key always from hash-0 (69) fold; Table 1 entry must store simple_69 sub-hash. Fixed line 215; run 2650 PASS (`DBG tid 0 bucket 12 sub_hash 2000010 match 0 -> 1`, `tid 1 bucket 32 ... 1 -> 2`). Memory cb-subhash-table0-only updated to board-confirmed.
  - Manual check via pdf-read-nodeps skill (874-00028 1G TSN Switch IP UM, 723 subsystem UM): manual only says STREAM_HASH `sid_key` = "Mask-and-Match function 32-bit sub-hash", no function; Comcores driver `cco_fmdb_insert_match_rule()` in tsn/fmdb.c has same bug (per-table 70-fold sub-hash), unmodified Comcores code (874_3_007); hidden because ties go to Table 0; utests only check constants. No readback registers (CB lookup engine 0x13f4–0x1408 write/exec only). Explained A/B test concept.
  - Run 2652 (14 PSFP tests) "14 Tests 5 Failures": not stuck — FRQ keeps run until timeout_s (400 s). 140 (516 expected, 260) and 141 had same simple_70 bug -> fixed lines 322, 377; run 2653: 140/141 PASS.
  - 145 failed "Expected 1 Was 8": PC script test-ID clash — `switch_145` still mapped to old stats test `switch_stats_q_drop_lookup` (test_automation.py lines 833/1241) sending 8 frames (one per TC). Repo script had no PSFP handlers; restored them from `stash@{1}` ("unsaved changes of psfp"), removed stale switch_145 stats entries. Partner PC copy must be updated (no SSH access to btc805: publickey denied).
  - 149/150 (trapped / CPU-port frames exempt from PSFP) failed; debug run 2653: `DBG 149 cpu_q 0 match 518 -> 519 sdu_drop 0 -> 1`, `DBG 150 match 521 -> 522 sdu_drop 3 -> 4`. RTL: frame parser clears `frs_req[C_FRS_QCI]` for trapped and CPU-port frames, but `d74_traffic_policing.sv` uses `qci_applies` only for `null_stream_demote`. Initially framed as possible RTL bug; user quoted description; Claude checked `c23_subsystem_register_map.html`: `cfg_null_stream` (0x17bc) text "trapped frames and CPU port ingress are exempt" applies only to null-stream priority demotion; `cfg_null_stream_en` (0x17c0) "CPU ports are exempt". Corrected: test expectation error, not Comcores bug. Memory psfp-trapped-cpu-frames-policed.md written/updated.
  - Verified CPU port mask applied: run 2656 `DBG 150 cpu_port_idx 4 cfg_cpu_port 10` (CFG_CPU_PORT 0x1310 = bit 4, AVV_CPU_PORT_IDX 4, set in avv_eth_common.c:230). (Run 2655 accidentally submitted old ELF after failed build; killed; submit flow fixed to require successful build.)
  - Rewrote 149/150 as `SWITCH_AVV_149_switch_tpu_trapped_frame_policed` (trapped matching frame increments SFI filter_match and max_sdu_drop by 1, not in CPU queue) and `SWITCH_AVV_150_switch_tpu_cpu_port_ingress_policed` (SDMA-sent matching frame increments both, does not leave egress port; CPU sub-port frames skip FDB lookup). Run 2657: 2 Tests 0 Failures. Also noted ~/some_imp_files/psfp_design.md "Frames That PSFP Does Not Check" lines 157-158 wrong (not edited).
  - Commit message drafted: "feat: Add test for PSFP functionality" listing SWITCH_AVV_138..151 + driver/OSA build + PC script lines (matches commit 7275199e in git log).
- findings:
  - Bumblebee MRAM_0 at 0x40000000; corvi_mram.ld default 0x60000000 needs defsym (board-confirmed boot for FreeRTOS; AVV fix built, not run in this session).
  - CB lookup: sub-hash always 69-fold Table-0 function for Table 0, Table 1 and CAM (RTL + board runs 2648/2650/2653); Comcores driver bug in cco_fmdb_insert_match_rule (likely Jira).
  - PSFP polices trapped and CPU-port frames; regmap exemption only for null-stream demotion (HW runs 2652/2653/2656 + RTL + regmap; high confidence).
  - TEST_LOG_INFO compiled out in Release; use TEST_LOG_ERROR for temp debug prints.
  - FRQ runs stay "running" until timeout after Unity summary.
  - Note: driver macro D74_FRAME_PARSER_CFG_CPU_PORT_BASE_ADDR = 0x1310 while regmap html lists cfg_cpu_port at 0x16a0 (different addressing base; unclear).
- outcome: done; PSFP 14 tests built and debugged; 138/140/141 fixed; 145 script fixed; 149/150 rewritten, passing.
- artifacts: branch feat/psfp-avv; tests/tests_avv/src/avv_psfp.c, inc/avv_psfp.h, scripts/test_automation.py, CMakeLists.txt, avv_main.c, cco874 CMakeLists.txt, cco_osa_baremetal.h; FRQ runs 2637-2639, 2648-2657; memory cb-subhash-table0-only.md, psfp-trapped-cpu-frames-policed.md; commit 7275199e (msg).
- skills_tech: linker scripts/LMA-VMA, readelf/nm DWARF struct sizing, FRQ REST automation, RTL (SystemVerilog) reading, cuckoo hash/CB lookup, 802.1Qci PSFP, Unity tests, python test harness.
- people: sasaha (owner of FRQ server paths /home/sasaha/.fpga_web, role unclear).
- user_prefs: test name+description draft first (test-description-guidelines memory); use specified pipeline; bitfile already programmed.
- open_items: run MRAM AVV build on board; copy test_automation.py to partner PC; Comcores ticket for driver sub-hash bug + manual gap; fix psfp_design.md bullets; avv_psfp.c registered tests restored, debug prints removed.
- overlap: 5ac967d6 (full-suite run 2659 with these fixes); 5e6a71a7 (3-ELF CMake).

## 5ac967d6 | 2026-12-30..2026-12-30 | /home/amalviya/work | predict full AVV FRQ results vs test plan, track run 2659
- goal: predict pass/fail of full suite FRQ run from BB_SDK_AVV.xlsx column D, then compare.
- work_done:
  - Parsed workbook via zipfile (no openpyxl); sheets AVV SDMA / AVV TSN Switch columns: Test ID, Name, Pseudo-SoC FPGA, R-SoC FPGA, Zebu, Silicon, Setup, Flow, Validation, Notes.
  - Run 2644 (no PSFP): 143 tests (sdma_egress 10, sdma_ingress 11, fdb 25 incl 996, learning 5, trap 20 incl 998, vlan 29, fmr 14, statistics 27, benchmark 2); predicted 16 fail. Not run: register tests SDMA_000-003/SWITCH_000-003, SDMA_017/026 commented, SDMA_027 & SWITCH 081-085,088-090,097,103,104,114 not in code; bench_001/002 instead of BENCH_001-006.
  - After PSFP added: 157 tests; predicted 18 fail, then 17 after user uploaded STI fix scripts. Background tracker on run 2659.
  - Run 2659 result: `157 Tests 17 Failures 0 Ignored` — exact match. Failures: SWITCH_AVV_027 broadcast_cpu_override, 028 multicast_cpu_override, 062 trap_ethertype_rule_capacity, 064 trap_llc_rule_capacity, 066 trap_ethertype_miss_forwarding, 071 trap_ethertype_rule_remove, 079 trap_multiple_rule_match, 080 trap_llc_tagged, 087 fmr_cpu_traffic_forwarding_bypass, 098 fmr_ctf_rx_mirroring_interaction, 099 fmr_ctf_tx_mirroring_interaction, fmr_ctf_forwarding_all_tcs, 111 stats_rx_mcast_sdma, 113 stats_rx_bcast_sdma, 125 stats_tx_mcast_sdma (sheet 123), 127 stats_tx_bcast_sdma (sheet 125), 128 stats_tx_flood_per_port (sheet 126). All 14 PSFP pass.
- findings: sheet IDs drift from code IDs in stats group (match by name). 996/998 are bug reproducers asserting current wrong behaviour (pass).
- outcome: done; suggested `/update-test-plan 2659`.
- artifacts: FRQ runs 2643, 2644, 2658, 2659; /tmp/track.py.
- skills_tech: xlsx XML parsing, regression triage, prediction vs actual.
- overlap: ed329670.

## affdc2e6 | 2026-12-30..2026-12-30 | /home/amalviya/Adarsh_Shared | Adarsh's own end-term college presentation + report (GF internship)
- goal: 20–30 min end-term presentation for MNIT (different panel; no internal details), outline with slide text, using Sample1 (late-midterm college deck, template) and Sample2 (final company intern deck, diagrams); then report outline and full Word report.
- work_done:
  - Mined ~/work chats (73 sessions), kt.md, knowledge base, memories, test-plan workbook. Wrote `Adarsh_SemWaiver/Presentation_Outline.md` (34+4 backup slides) titled "Pre-Silicon Validation of an Automotive TSN Ethernet Switch with an Automated Test Framework", Adarsh Kumar Malviya 2023UEE1046, GlobalFoundries 8 June 2026 – 31 Dec 2026; Part C full work list (internal); Part D names to scrub.
  - Report_Outline.md: 9 chapters, builds on 18-page mid-term report (`Resources/Adarsh_Internship_Report_2.pdf`), supervisor Dr. Anil Swarnkar; mid-term numbers 138 planned, 107 run, 101 passed; flagged "R-SoC FPGA" as internal name.
  - User trimmed deck: new slide 3.2 "Aim of the internship" (MCU with many IPs, networking team in charge of Ethernet switch IP); removed many slides; single "Results at a glance" (220+ planned, 130 passed on FPGA, 10+ issues, 8+ docs + KT) and "Learnings and the way forward". 21-slide deck.
  - Built deck with Sample-1 generator (~/presentations/temp/pptx_gen.py, t1_style.py) -> `Adarsh_SemWaiver/Adarsh_EndTerm_Presentation.pptx` (21 slides) via deck_build/build_deck.py + render.sh (PowerPoint COM render). Grep verified no comcores/bumblebee/zebu/jira/frq/btc80 strings. Slide 6 reduced to key points; slide 8 renamed "Platform setup".
  - Report: fixed "owner" wording (intern under mentor/manager in networking team); section 3.2 L2 switching written from Confluence page 3515221421 "L2 Switch Fundamentals" (via confluence-reader skill, read-only; not cited). Built `Adarsh_EndTerm_Internship_Report.docx` (51 pages: 12 prelim + 38 body, 27 figures, 18 tables) reusing aditi docxlib; 28 figures incl. deck crops + new SVG diagrams (timeline, frame/VLAN format, learning, ageing, SF vs CT, ring, token buckets, gate GCL, irq wave, charts; palette validated with dataviz skill).
  - Numbers from workbook: main FPGA 147 run/130 pass; second FPGA 78/71; emulator 127/115; 223 planned. Throughput "~97 Mb/s" from chat; sweep table not found.
- findings: n/a (doc work). Word on this machine auto-adds "GF Confidential" label on save; report not saved through Word.
- outcome: done (deck + report drafts).
- artifacts: /home/amalviya/Adarsh_Shared/Adarsh_SemWaiver/{Presentation_Outline.md, Report_Outline.md, Adarsh_EndTerm_Presentation.pptx, Adarsh_EndTerm_Internship_Report.docx, deck_build/, report_build/}; memory adarsh-endterm-presentation.md.
- skills_tech: technical communication, anonymisation, OOXML, Confluence API.
- people: Dr. Anil Swarnkar (college supervisor).
- user_prefs: don't disclose internal names; slides minimal (detail goes in report); don't call user "owner"; use many images; Word doc only.
- open_items: real throughput numbers for slide 17 / section 7.4; update TOC fields in Word; completion certificate.
- overlap: final intern deck 47a8fb3b (earlier); toolchain from 82b94e63.

## BATCH THEMES
- PSFP (802.1Qci) AVV group SWITCH_AVV_138–151 brought from uncompiled code to passing on btc805: driver/OSA build plumbing, CB Table-1 sub-hash fix (simple_69 always), PC script ID clash fix (switch_145), and 149/150 rewritten as "policed" after HW+RTL+regmap evidence.
- Full regression run 2659: 157 tests, 140 pass, 17 fail — exactly as predicted from the test plan; all PSFP pass.
- New IP findings: CB lookup uses one 69-fold sub-hash for all tables/CAM (Comcores driver bug in cco_fmdb_insert_match_rule, manual gap); PSFP polices trapped and CPU-port frames (regmap exemption only for null-stream demotion).
- Memory/linker engineering: 3-ELF AVV CMake variants (SRAM vs DTCM queues, soc_cacheable clone); MRAM linker RCA (__nvm_origin 0x40000000 on Bumblebee); SRAM budget breakdown (958 KB, PSFP fits with ~47 KB spare).
- diag_test bring-up per MCUSDK-383: receive/parse frames, send burst, broadcast filter + arping partner command; cco_cli-style usage printer (stashed).
- FRQ REST API automation (upload, submit, poll, kill) and fpga-run skill usage on btc805; debug-print-and-rerun loop.
- Handover: kt.md methodology section rewritten; ~/claude_adarsh export updated with chats, memory, ZeBu scripts, tools, templates.
- Non-work side tasks: built friend Aditi's internship deck and 40-page report (Sloop recommender); built Adarsh's own anonymised end-term college deck (21 slides) and 51-page report on GF TSN switch validation.
- Tooling without network: hand-rolled pptx/docx writers, PowerPoint/Word COM via powershell.exe, SVG->PNG via headless Edge; permission system blocked credential read and sensitivity-label stripping.
