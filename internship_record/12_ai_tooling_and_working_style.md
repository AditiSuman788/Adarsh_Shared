# 12 AI tooling (Claude Code) and working style
scope: How Adarsh used Claude Code during the internship (sessions, skills, agents/workflows, memory, knowledge bases, home-made dependency-free tooling), the full set of working-style rules and preferences he gave (code, prints, tests, docs, Jira, commits/PRs, board/ZeBu rules, presentations), the recurring correction patterns, and lessons learned. Evidence covers 2026-07-17..2026-12-30.
see_also: 01_profile_and_context.md, 07_ws_infra_automation_runs.md (FRQ, ZeBu campaign tooling), 09_communications_jira_confluence.md (Jira/Confluence style in practice), 10_deliverables_docs_presentations.md (decks/reports built with the tooling), 13_achievements_metrics_skills.md, 14_open_items_handover.md (handover bundle), 16_sessions_catalog.md

---

## 1. Summary

- Claude Code was the main working tool from the first prompt (2026-07-17, `/init` in ~/work) to the end; 4,614 typed prompts in ~221 sessions, busiest week 2026-10-19 (497 prompts); 76 transcripts survive (2026-10-19..12-30) [hist:2026-07-17] [hist:2026-10-19]. Before Claude the user had used GitHub Copilot (Copilot-generated `Internship_Work_Summary.md`; Copilot PR reviews on early PRs) [s:31342f03] [c:9b47e9b2].
- Usage pattern: a self-described beginner ("I am new to embedded world", "software guy, not RTL guy") who used Claude to learn the codebase/IP, read RTL and manuals, draft tests and docs, and operate boards; the user kept control of edits ("draft first, apply only on 'apply edit'") [hist:2026-07-24] [m:no-code-edits].
- Assets created in the user's sessions: skills `update-test-plan`, `avv-test-style`, `pdf-read-nodeps`, a rewritten `fpga-run`, the multi-agent workflow `two-phy-port-audit.js`, 54 work-repo memory files, the `~/claude/` knowledge base, `~/Notes/Claude_ref_files/*.yaml`, the ZeBu campaign scripts and the handover bundle `~/claude_adarsh/` [s:621eb77e] [s:81abe79c] [s:404818df] [s:13205f4a] [s:315c4246] static §3-4.
- Multi-agent use grew over time: a read-only audit workflow (09-27), parallel code-cleanup subagents (12-02), parallel test-plan text drafting (12-10), chat-mining subagents for KT (12-15), and an agent-driven ZeBu campaign with Haiku executors and one Opus analyst (12-14) [hist:2026-09-27] [s:2c0792e6] [s:242d1ae1] [s:13205f4a] [s:404818df].
- The user's rules were captured as memory files and enforced across sessions; most rules came from corrections after Claude did something unwanted (rewrites, wrapped lines, long Jira drafts, RTL details in tests or tickets, guesses) [m:no-extra-helper-functions] [m:comcores-jira-short-no-internals].

---

## 2. Claude Code environment and habits

- Machine: WSL Ubuntu-24.04 on host BLRHAW11-YhRjqC; repo ~/work; no PyPI/npm access (PEP 668 + corporate TLS inspection), no LibreOffice, no openpyxl/python-pptx/pypdf; Windows PowerPoint/Word reachable via powershell.exe COM; WebFetch/WebSearch often blocked or failing (422) [hist:2026-07-17] [m:pptx-generator-no-deps] [s:35810add].
- Model access: the work-repo `.claude/settings.json` routes Claude Code through the internal Nova endpoint (model `sonnet[1m]`, effort medium); credentials are not recorded here (file inspected 2026-12-30). The user frequently used `/model`, `/effort`, `/compact`, `/context`, `/usage`, `/resume`, renamed sessions ("Zebu_run_commands", "zebu-run-agent", "KT plan", "final_presentation", "psfp-test-codes", "bringup-recv", "debug-board-rx-throughput-regression") and asked Claude to find earlier chats by searching `~/.claude/projects/*.jsonl` [hist] [s:0b20415d] [s:a1055e42] [s:4aef02f1].
- Claude Code configuration help: 2026-09-16 malformed `.claude/settings.json` fixed (sessions 29e912b0, e0744e83, 5f8f8f83); 2026-11-27 `apiKeyHelper` + `hasCompletedOnboarding` advice [hist:2026-09-16] [s:3e39c827].
- `.claude` was moved out of the repo to ~/claude on 2026-11-02; team skills merged from `.claude2` into `.claude` [hist:2026-11-02].
- The auto-mode permission classifier blocked several actions: patching cached dashboard formula values outside "column D only", reading `~/.claude/jira.json`, trying alternate Atlassian emails, dropping a git stash, stripping Word's "GF Confidential" sensitivity label; Claude stopped and handed those to the user [s:42991a6a] [s:597de286] [s:2c0792e6] [s:82b94e63] [s:315c4246].
- Claude declined to kill another ZeBu user's process (wjames) without permission [s:404818df].
- Session deletion on request: chat c7775fee (final-presentation question) and its traces removed from ~/.claude (2026-12-20) [s:e527cb8e].
- Cross-session messaging (ListAgents/SendMessage) used between parallel sessions: 0054ba76 <-> a393efbf (eth1 corruption history), d75ee96f <-> 82b94e63 (outline hand-off) [s:a393efbf] [s:82b94e63].

---

## 3. Skills

### 3.1 Created or rewritten in the user's sessions

| Skill / asset | Location | Created | Purpose | Evidence |
|---|---|---|---|---|
| update-test-plan | ~/.claude/skills/update-test-plan/ (SKILL.md + update_test_plan.py) | 2026-11-17; regex extended to (AVV\|BENCH) 2026-12-04; `--col E` option for ZeBu 2026-12-11 | Fetch `GET /api/runs/<id>/uart/0.log` from mipsbtc805 FRQ, parse Unity blocks, match rows by test NAME, back up workbook (`.bak-<date>-pre-run<id>`), rewrite only column D of sheets `AVV SDMA` and `AVV TSN Switch`; options `--server --xlsx --skip --sheet --dry-run`; always dry-run first | [s:621eb77e] [s:be0a8bd0] [s:5c9c9412] [m:update-test-plan-skill] |
| avv-test-style | ~/claude/work-repo/.claude/skills/avv-test-style/ | 2026-10-28 (loaded 2026-10-21) | Coding standard for tests/avv_tests: one statement per line, TEST_FAIL() followed by TEST_ABORT() (UNITY_EXCLUDE_SETJMP_H), inline API calls, touch only named lines, draft before editing | [s:7a12723f] static §4.3 |
| fpga-run | ~/claude/work-repo/.claude/skills/fpga-run/ (23.7 KB, backup SKILL.md.bak-2026-10-30) | rewritten 2026-10-30 | Run an ELF on the proFPGA board via FRQ first; direct Vivado/Tcl fallback only after explicit user approval; lock/program rules | [hist:2026-10-30] static §4.3 |
| pdf-read-nodeps | ~/claude/work-repo/.claude/skills/pdf-read-nodeps/ (SKILL.md + scripts/pdf_text.py); symlink in ~/work/.claude/skills; alias pdf-read-nodeps1 (2026-11-23) | 2026-11-17 | Stdlib-only PDF text extraction (regex + zlib on FlateDecode streams) for Comcores manuals/datasheets; "do not try to install pdftotext/poppler/pypdf" | [s:81abe79c] [m:pdf-read-nodeps-skill] |
| two-phy-port-audit (workflow) | ~/claude/work-repo/.claude/workflows/two-phy-port-audit.js | 2026-09-27/28 | Read-only multi-agent audit of the 2-PHY-on-3-port FPGA adaptation (phases: Audit with seven parallel auditors, 3-lens adversarial Verify, Critic, Design judge panel over 3 patch plans) of the user's P_N_FPGA_ETH_PORTS / P_N_FPGA_MDIOS change | [hist:2026-09-27] (file read 2026-12-30) |
| AI board-rules skill | (rules) | 2026-10-26 | "Good-practice rules" for btc804 turned into an AI skill/memory | [hist:2026-10-26] [m:fpga-board-run-rules] |
| ZeBu tooling (not a packaged skill) | ~/work/zebu_auto -> ~/some_imp_files/zebu_auto -> ~/claude_adarsh/zebu/ | 2026-12-14 | zrun.sh, zsel.py, zparse.py, zsummary.py, zxlsx.py for the agent-driven ZeBu campaign | [s:404818df] [s:315c4246] |

### 3.2 Repo and team skills used (not authored by Adarsh)

| Skill | Purpose (frontmatter) | How used | Evidence |
|---|---|---|---|
| comcores-upstream-integration (~/work/.claude/skills) | Integrate a new Comcores 1G TSN switch upstream release (874_3_00X) into the RavenDrive SDK: planning, deletions, renames, 3-way merges, CMake porting, SRAM analysis, 4-commit layout | Authored by sagrawal-mips (2026-10-22..12-04); user only merged it; copied to the handover bundle | static §4.3 |
| confluence-reader | Read-only Confluence Cloud queries (wavecomp.atlassian.net), creds ~/.claude/jira.json | Read pages 3542942574, 3571122483, 3598352498, 3515646296 folder, brand-assets 3162832919, 1909424134; scripts run directly (`read_confluence.py page <id> --text`) because not registered as session skill | [s:621eb77e] [s:597f4964] [s:0b20415d] [s:31342f03] [m:atlassian-account-email] |
| confluence-writer | Create/update Confluence pages | Published 3639215521 (test logs), 3636266813 v3 (statistics), 3660121252 (ZeBu), 3515221445 v4 / 3515646312 v4-v6, 3571122483 v46, 3542188113 v25, 3678602812 v3-v5 (`validate_storage.py`, `publish_page.py --expect-version`, `md2confluence.py`); v2 API used directly when publish_page.py hit HTTP 410 | [s:597de286] [s:8fbde882] [s:845d97e4] [s:13205f4a] [s:0054ba76] |
| file-jira-ticket-proto / draft-jira-ticket-proto / jira-reader / jira-writer | Draft/file/read Jira | MCUSDK-542 updated via `raise_jira_and_log.py --update` (added label AI_Generated); draft-jira-ticket-proto used as reference for the MCUSDK-464 task text | [s:9d7f55db] [s:597de286] |
| copilot-relay | M365 Copilot round-trip for GF-side data (SharePoint) | Identified as the only route to SharePoint; not run | [s:845d97e4] |
| asd-ste100 (~/.claude/skills symlink to ~/.agents/skills, `npx skills add danyuchn/asd-ste100-skill` 2026-12-29) | Simplified Technical English rewriting (`scripts/ste-lint.py`) | ASD-STE100 style requested for PRs, Confluence ZeBu page, automation KB, PSFP design doc (style applied manually before the skill install) | [s:b0911252] [s:66b51e63] [s:597de286] [s:845d97e4] |
| docx / pdf / pptx / xlsx (~/.claude/skills, 2026-12-30) | Generic office skills | Installed at the end; earlier work used home-made stdlib tools | static §4.3 |
| Other team skills copied 2026-11-02 (not used for this work) | _shared, clock-gater-skill, daily-briefing, disk-check, handoff, hawk-cfgbuild, hawk-katana, measure-usage, mips-workspace-setup, monthly-report, nova-kb, pdf-extract, raven-design-backslide-watch, rtl-style-format, send-email, sva-knowledge, vcd-to-json, verdi-rc, wrap-up; agents jira-ticket-diff, mdu-*, mips-env-onboarding, raven-fixability-gate, raven-rtl-fix-proposer, sting-specialist, timing-closure-analyst, trace_debugger, wave-analyzer | Present in ~/claude/work-repo/.claude and the handover bundle; team repo ~/MIPS_ClaudeSseum (authors Gerald "Jerry" David Zuraski Jr., Arun Iyengar, Ankush Burhmi) | static §4.3 (directory listing 2026-12-30) |

---

## 4. Agents, workflows and multi-agent patterns

| Date | Pattern | Detail | Evidence |
|---|---|---|---|
| 2026-09-27/28 | Workflow | two-phy-port-audit.js over the 2-PHY adaptation (Audit/Verify/Critic/Design) | [hist:2026-09-27] |
| 2026-10-19/20 | Subagents for lookups | Subagent corrected the stale tests path; RTL subagent on learning port/channel_id; subagent compared cco_init vs avv_init and found the missing FMR CONFIG_MODE write | [s:7a12723f] |
| 2026-12-02 | 7 parallel general-purpose subagents | Whole tests_avv style cleanup per /tmp/avv_cleanup_rules.md (fdb; statistics; sdma; trap; vlan; common; misc): 17 files +753/-643 | [s:2c0792e6] |
| 2026-12-10 | 5 parallel subagents | Drafted Setup/Flow/Validation text (G/H/I) for test-plan rows 105-226 from code | [s:242d1ae1] |
| 2026-12-14..16 | Haiku executors + Opus analyst | ZeBu campaign: one Haiku agent per run executes fixed ssh/zrun.sh commands in background; one Opus read-only agent did RCAs (8 KB drop threshold, SW_READ_PTR hang, 087 PORT_STATE) and timing reviews; plan mode first; user rule "lowest model for running tasks, Opus for thinking, only one thinking agent" | [s:404818df] [s:95dc7d36] |
| 2026-12-15 | 4 chat-mining subagents + 1 branch audit | KT plan: mined 45 stored chats (~93 MB) and 45 refs -> 63 open issues, 6 unique branches | [s:13205f4a] |
| 2026-12-23 | Chat-mining subagent | Wrote ~/work/.psfp_chat_notes.md from earlier PSFP sessions | [s:207ad18d] |
| 2026-12-04, 12-30 | Background watcher | Polled FRQ runs (2101; 2659 tracker /tmp/track.py) | [s:be0a8bd0] [s:5ac967d6] |

---

## 5. Memory system

### 5.1 Locations

- Work repo: `~/.claude/projects/-home-amalviya-work/memory/` = MEMORY.md index + 54 topic files (2026-12-30) [listing 2026-12-30].
- Notes repo: `~/.claude/projects/-home-amalviya-Notes/memory/` (3 files) [listing].
- Adarsh_Shared: `~/.claude/projects/-home-amalviya-Adarsh-Shared/memory/` (2 files, non-work) [listing].
- Aditi deck project: `~/presentations/aditi_presentation/.claude/memory/` (MEMORY.md, deck-project, feedback-deck-details, feedback-plain-design, memory-location, user-presentation-prefs; non-work; user asked to keep memory inside the project folder) [s:e85fc081] [listing].
- Backup: `~/claude_adarsh/memory/` (2026-12-29 snapshot): lacks final-ppt-hand-edited.md and psfp-trapped-cpu-frames-policed.md; its cb-subhash-table0-only.md predates the board confirmation [s:315c4246] static §3.1.
- One memory (drafts-inline-not-files) was written but its MEMORY.md index line was rejected by the user; zebu-followup-9-tests-pending was created and later deleted [s:bb76c97c] [s:404818df].

### 5.2 Work-repo memory files

| File | Type | Date | Content (one line) |
|---|---|---|---|
| no-code-edits | feedback | 2026-09-29 | Suggestions only; user makes edits (later relaxed case by case with "apply edit") |
| no-extra-helper-functions | feedback | 2026-10-08 | Call APIs inline, no new wrappers, touch only requested spots |
| judge-before-applying-pattern | feedback | 2026-10-13 | "Do the same for X" may be a test; UART ctrl only for wire-egress tests |
| single-line-statements | feedback | 2026-10-14 | Never wrap TEST_PRINTF args / while conditions |
| sdma-recv-swreadptr-bug | project | 2026-10-13 | HAL writes start-of-descriptor; IRQ clears only at end of frame |
| sdma-722-notready-queue-holds-frame | project | 2026-10-15 | 722 not-ready ingress queue parks frame |
| sdma-722-queue-reset-static-block-alias | project | 2026-10-17 | First frame after queue reset corrupted (aligner) |
| fdb-flush-does-not-clear-cam | project | 2026-10-19 | FLUSH clears only BANK_A tables, never CAM |
| fdb-722-lookup-ignores-bank-b | project | 2026-10-19 | 722 lookup always bank 0 |
| single-line-comments | feedback | 2026-10-20 | Helper comments one-line /* ... */ |
| no-calibration-prints | feedback | 2026-10-20 | No prints of measured counters; assert only |
| single-line-paragraphs-in-docs | feedback | 2026-10-23 | No hard-wrapped prose; no unrequested summary tables |
| docs-only-what-was-asked | feedback | 2026-10-23 | Write exactly the requested item into docs |
| trap-llc-2-dead-in-rtl | project | 2026-10-23 | LLC slot 2 never traps (722+723) |
| named-locals-over-compound-literals | feedback | 2026-10-24 | Keep `const uint8_t mac1[] = X_BYTES;` |
| fpga-board-run-rules | feedback | 2026-10-26 | btc804 lock/program/UART rules |
| fpga-run-flow | reference | 2026-10-26 | Fast SRAM load via elf_to_axi_tcl.py |
| reg-audit-723-branch | project | 2026-10-27 | test/reg-audit-723_0_005 WO->RW table RAMs |
| debug-run-only-needed-tests | feedback | 2026-10-29 | Trim runner to the debugged test |
| claude-knowledge-base | reference | 2026-10-30 | Where ~/claude KB lives |
| avv-per-port-sent-count-deferred | project | 2026-11-05 | Deferred `return sent, <port>` design |
| printf-hex-no-0x-prefix | feedback | 2026-11-12 | "%x", never "0x%x" |
| register-write-two-statements | feedback | 2026-11-12 | `val = FIELD_PREP(...)`; then write |
| can-gateway-echoes-multicast | project | 2026-11-12 | Port 3 gateway echoes I/G DAs |
| flood-to-cpu-override-port5 | project | 2026-11-13 | *_TO_CPU hard-wired to port 5 |
| short-step-comments | feedback | 2026-11-13 | One-clause step comments |
| jira-filed-port-state-cpu-exemption | project | 2026-11-16 | Filed ticket text, Comcores template |
| update-test-plan-skill | project | 2026-11-17 | Skill usage; match by name |
| pdf-read-nodeps-skill | feedback | 2026-11-17 | Use the stdlib PDF script |
| check-cmake-platform-before-frq | project | 2026-11-18 | Silent board = ravendrive cache |
| sdma-ingress-irq-is-pulse | project | 2026-11-24 | 1-clock IRQ pulse; EDGE_RISING |
| comcores-jira-short-no-internals | feedback | 2026-11-26 | Short description + direct questions |
| drafts-inline-not-files | feedback | 2026-11-26 | Never save drafts to files |
| slides-fill-box-text-size | feedback | 2026-11-28 | Grow box before shrinking font; 13 pt floor |
| priority-tag-no-pvid | project | 2026-12-02 | VID 0 kept (802.1Q deviation) |
| avv-prints-test-log-info | project | 2026-12-02 | TEST_LOG_INFO("...\r\n"), compiled out in Release, 128-byte cut |
| pptx-generator-no-deps | project | 2026-12-08 | stdlib pptx_gen.py + PowerPoint COM render |
| atlassian-account-email | reference | 2026-12-05/09 | API login adarshkumar.malviya@globalfoundries.com |
| zebu-debug-rules | feedback | 2026-12-14/15 | Short counts -> raise wait; burst loss -> counters |
| sdma-ingress-queue-must-exceed-8k | project | 2026-12-14 | 8 KB = drop threshold; use 16 KB |
| kt-plan-must-cover | project | 2026-12-15 | Mentor's 10 KT points (floor) |
| psfp-sfi-pass-counters-bug | project | 2026-12-19 | max_sdu_pass == gate_pass |
| final-ppt-hand-edited | project | 2026-12-20 | Never regenerate the final deck |
| test-description-guidelines | feedback | 2026-12-21 | Name + description first; whole, specific, short |
| todo-match-rule-remove-sti-cleanup | project | 2026-12-21 | STI stays valid after match_rule_remove |
| todo-jira-gcl-cycle-time-mismatch | project | 2026-12-21 | Ask about cycle time vs GCL sum |
| todo-jira-cb-bank-switch-utility | project | 2026-12-22 | Filed: CB BANK_SWITCH purpose |
| todo-jira-flow-meter-color | project | 2026-12-22 | Filed: colour-aware input / DEI |
| todo-jira-pcp2tc-source-pcp | project | 2026-12-22 | Filed: PCP2TC source PCP |
| todo-jira-fmi-drop-counter | project | 2026-12-22 | Filed: fmi_drop with DOY |
| todo-jira-fmi-cir-eir-unit | project | 2026-12-23 | Corrected: CIR[31:15]; do not file |
| todo-jira-coupling-flag-color-aware-only | project | 2026-12-23 | CF only with CM=1 |
| cb-subhash-table0-only | project | 2026-12-24/30 | Single 69-fold sub-hash; board-confirmed 12-30 |
| psfp-trapped-cpu-frames-policed | project | 2026-12-30 | Trapped/CPU frames are policed |

(Dates are file mtimes or the dates stated inside the files; technical content is detailed in 08_findings_rtl_bugs_catalog.md.)

### 5.3 Other memory

- Notes repo: avv-tests-cleanup-workflow (2026-10-13: draft first, one test at a time, one-line statements, `os_fpga_ioread32/iowrite32` directly, user's verbatim `name — Verify ...` descriptions, helpers in avv_eth_common.c/.h, re-read before editing because the user edits in parallel); d74-switch-doc-sources (RTL/regmap/driver paths; doc conventions: H1 sections with `---`, ASCII diagrams, Bits|Field|Meaning tables, RTL-vs-regmap discrepancies as explicit notes); doc-style-preferences (diagram-led, plain register wording, no RTL jargon, facts before use, "just two line answer" means it) [file reads 2026-12-30].
- Adarsh_Shared: adarsh-endterm-presentation (own anonymised end-term deck/report; user is "an intern in the networking team", not "owner"); internship-report-ppt-task (friend Aditi's deliverables, not the user's internship) static §3.4.

---

## 6. Knowledge bases and reference files

- `~/claude/` (written 2026-10-30 at user request, updated to 2026-12-19): README.md (index + one-screen summary), 01_rtl_releases.md, 02_phy_dp83865.md (corrected 2026-11-17 after "md file or actual code?" challenge), 03_fpga_board_and_scripts.md (VLAN ID ranges went stale after renumbering), 04_codebase.md, 05_known_hw_issues.md (PSFP pass counters added 2026-12-19), eth_100m_knowledge_base.md, 100m_test_matrix.md, fpga_run.md, zebu_avv_run.md, PHY_DP83865.pdf, EB-PDS-GbitEthernet PDF; rule: read README.md before re-deriving board/RTL/PHY facts [m:claude-knowledge-base] [s:621eb77e] [s:3037f299] static §4.1.
- `~/Notes/Claude_ref_files/` (2026-09-26/10-05): codebase_map.yaml (328 lines), docs_map.yaml (1514 lines, 723_0_004 docs), rtl_map.yaml (733 lines, 723_0_004 hdl) — AI reference indexes [hist:2026-09-26] static §5.
- `~/Notes/*.md` (git repo, user commits 2026-09-26..10-19): FDB.md, SDMA.md, FrameParser.md, FMR.md, RX_PORT_LAYER.md, TPU.md, L2 Switch Fundamentals.md, document2.md (VLAN), FrameFlow.html, To_do_things.txt — written with Claude, basis of Confluence pages static §5.
- `~/claude_adarsh/` handover bundle (113 MB, README 2026-12-29): memory/, transcripts/ (90 entries, 2026-11-16..12-29, presentation chats excluded), skills/ (update-test-plan, comcores-upstream-integration, shared skills, agents, workflows), knowledge_base/ (~/claude copy + CLAUDE.md, settings.json, page_3571122483.txt), zebu/ (scripts + README with host blockers), tools/ (elf_to_axi_tcl.py, BB_SDK_AVV.xlsx), templates/jira.json.example; excluded jira.json, settings.local.json (35 personal allow rules), Zone.Identifier files [s:13205f4a] [s:315c4246].
- Mentor's KT point 8 asked for a backup of all AI conversations (~93 MB), OneNote and Outlook content [m:kt-plan-must-cover].

---

## 7. Home-made dependency-free tooling (built with Claude)

| Tool | Purpose | Evidence |
|---|---|---|
| Raw OOXML xlsx editing (zipfile + XML/regex; /tmp/sheet_edit.py, /tmp/cmp_plan.py, /tmp/dump.py) | All BB_SDK_AVV.xlsx edits: column D/E results, coverage tables, new rows, dashboard COUNTIF ranges, renumbering; 21 dated backups | [s:7a12723f] [s:42991a6a] [s:be0a8bd0] [s:242d1ae1] [s:7a8536a7] |
| ~/presentations/temp/pptx_gen.py (+ t1_style.py, build_clg.py, make_3_templates.py, rideflow_deck.py, make_gf_template.py, patch_*.py) | Stdlib PPTX writer (rect/text/table/PNG/connector arrows), per-slide XML patching of hand-edited decks | [s:31342f03] [s:0596d391] [s:47a8fb3b] |
| PowerPoint/Word COM via powershell.exe | Render slides to PNG for visual checks (copy to %TEMP%, inline -Command because .ps1 on WSL paths is blocked); Word COM for TOC | [s:0596d391] [m:pptx-generator-no-deps] [s:82b94e63] |
| ~/presentations/docx_gen.py, ~/aditi_report_build/docxlib.py | Stdlib DOCX writers (OMML equations, fields) for reports | [s:ad0f5015] [s:82b94e63] |
| pdf_text.py (pdf-read-nodeps) | PDF text for manuals (874-00028, 889-00007, 723 subsystem UM) | [s:81abe79c] [s:5c21a78a] |
| /tmp/frq_submit.py | Clone a run's pipeline, upload ELF, submit FRQ run | [s:854803da] [s:0054ba76] |
| /tmp/split/tool.py | Hunk-level commit splitter for the "temp commit" history rewrite | [s:42991a6a] |
| Python aligner model | Bookkeeping model of the SDMA 128-byte aligner free pool to design the deterministic reproducer | [s:854803da] |
| Local http.server mock of the FRQ API | Feed ZeBu UART logs into update_test_plan.py | [s:5c9c9412] |
| /tmp/regaudit (parse2.py, extract.py, xref.py) | Register-access audit vs 723_0_005 HTML regmap | [m:reg-audit-723-branch] |
| zrun/zsel/zparse/zsummary/zxlsx | ZeBu campaign | [s:404818df] |

---

## 8. Working-style rules and preferences (consolidated)

### 8.1 Editing permission and change scope

- Drafts first; apply only on explicit "apply", "apply edit", "edit into the file"; "do not edit, discuss"; "just say yes or no" [hist:2026-08-05] [s:32545721] [s:5f53c067].
- 2026-08-05 "it takes mine effort to clean up your code"; "don't directly write into file, first tell me what will you write" [hist:2026-08-05].
- 2026-09-29 "don't make changes in any code files. Just give me suggestion" -> memory no-code-edits; later explicit per-case permission ("fix it in this branch", "Edit the files directly", "apply edit to the current branch") [m:no-code-edits] [s:7a12723f] [s:5e6a71a7].
- Minimal in-place diffs; no new helper functions unless asked; when filling TODO spots touch only those spots [m:no-extra-helper-functions]. Later the user did ask for general, scalable helpers in a specific case (PSFP `avv_psfp_set_gate` with driver structs) [s:5f53c067].
- Never revert the user's parallel edits; re-read before editing [Notes memory avv-tests-cleanup-workflow].
- Drafts inline in the reply, never as files [m:drafts-inline-not-files].
- Write to .md/test-plan files only when asked; Excel: fill only the requested columns (ID/Name/Notes; column D only) [m:test-description-guidelines] [m:update-test-plan-skill].
- Don't change deliberate configuration (SDMA instance move) or files outside the request (hal.c, cache flush calls) [s:854803da] [s:32545721] [s:0ce774a4].
- Review-only when told "do not change anything" [s:a393efbf].

### 8.2 C code style in tests_avv

- One statement per line; never wrap arguments or conditions [m:single-line-statements].
- But: no long nested one-liners; split into multiple statements; no single-line if/for bodies [s:2c0792e6] [c:11c766b3].
- Register writes in two statements: `val = FIELD_PREP(...); val |= ...;` then `avv_iowrite32(val, addr);` (earlier `os_fpga_iowrite32`) [m:register-write-two-statements] [s:7a12723f].
- Use existing macros/APIs instead of literals or new macros (P_N_USED_ETH_PORTS, CCO_SDMA_CPU_PORT(1), AVV_SDMA_RX_TIMEOUT_US, build parameter macros P_N_SFI etc.); `#if X == 1` not `#ifdef`; base addresses must come from existing repo code [s:42991a6a] [s:95dc7d36] [s:5f53c067] [s:a393efbf].
- Readable named locals over compound literals [m:named-locals-over-compound-literals].
- Use driver APIs when they do the whole job, write own code when the API does half the job [s:5f53c067]; use existing trap API rather than raw writes [s:5f53c067].
- Comments: one-line `/* ... */` [m:single-line-comments]; short numbered step comments "// N. what is set: what is expected", no register/RTL prose [m:short-step-comments]; no AI-looking comments; human-written, plain [s:2c0792e6].
- No unrequested includes (questions about <string.h>, <inttypes.h>) [hist] [s:0054ba76].

### 8.3 Prints and logging

- `%x` only, never `0x%x` or `%02x` (`%02x` unsupported by TEST_PRINTF; UnityPrintNumberHex workaround) [m:printf-hex-no-0x-prefix] [hist:2026-10-15].
- `%d` early (10-14), reversed to `%u` for all unsigned after PR review 2026-12-14 (`%d` only for negative error codes) [c:8b6cbd60] [s:8c0da149].
- No calibration prints of measured counters [m:no-calibration-prints]; debug prints removed before commit; TEST_LOG_ERROR for temporary debug prints in Release builds [s:8359bddf] [s:ed329670].
- Since 2026-12-02 TEST_LOG_INFO("...\r\n") with ERROR/INFO/DEBUG level policy; only TEST_LOG_* in tests_avv (os_printf replaced) [m:avv-prints-test-log-info] [s:8c0da149].

### 8.4 Test design

- Tests assert the specification/expected black-box behaviour and are allowed to fail as bug reminders; never bake RTL behaviour into asserts (2026-11-13 "how many such cases you made me missed") [s:42991a6a].
- Exception: bug reproducers numbered from 999 downward (999, 998, 997, 996, 995) assert the observed buggy behaviour and pass as regressions; their wire IDs must stay numeric [s:7a12723f] [s:42991a6a].
- When a test hides an RTL bug, make it fail (SWITCH_AVV_080 changed to expect trapping) [s:be0a8bd0]; do not fix tests to hide RTL bugs (CB Table-1 sub-hash) — later fixed once the driver/RTL behaviour was proven and accepted [s:5f53c067] [s:ed329670].
- No untested setup steps (no up-front clears that the test does not verify); no FDB entries when not needed; minimal delays; restore config inside the test or teardown as the user specifies [s:bb76c97c] [s:42991a6a].
- Use meaningful protocol values (LLDP, PTP 0x88F7, SNAP, STP) not random ones; avoid VID 0 in VLAN tests [s:7a12723f] [m:priority-tag-no-pvid].
- Single count-driven request per test, PC script handles per-TC sending [s:7a12723f] [s:bb76c97c].
- Avoid duplicating existing coverage; review redundancy before adding tests [s:621eb77e].
- Methodology (user, KT): start from the register memory map, separate generic 802.1Q from Comcores-specific behaviour, understand each table's role in frame flow, verify understanding with Claude, then write test-plan rows covering every permutation per processing step (e.g. tagged/untagged ingress x keep/strip egress = 4) without thinking about feasibility (avoid bias toward passing tests), clear ID + motive, coding last, refine the description while coding; failing test -> decide test vs IP bug -> 99x reproducer + Comcores Jira + AVV Findings page -> update column D/E [s:13205f4a] [s:4aef02f1].
- Run only the needed tests while debugging [m:debug-run-only-needed-tests].

### 8.5 Test names and descriptions

- Short names (rejected long names on 2026-10-19); format `SWITCH_AVV_0NN_<name>` / `SDMA_AVV_0NN_<name>`; one-line `name — Verify ...`, objective only, specific, no vague "operate correctly", no RTL parentheticals [s:7a12723f] [hist].
- PSFP rules (2026-12-21): name + description first; whole, specific, short; no register write sequences or DONE/FAILURE; name states intent, description makes intent vs method clear without labels; generic, no example values; rephrase the user's good statements; one line per test in the .md [m:test-description-guidelines].

### 8.6 Documentation

- Exactly what was asked, no background sections or unrequested summary tables [m:docs-only-what-was-asked] [m:single-line-paragraphs-in-docs].
- One line per paragraph/bullet in .md [m:single-line-paragraphs-in-docs].
- Diagram-led, plain register wording, facts before use, short answers when asked [Notes memory doc-style-preferences].
- ASD-STE100 for PRs, Confluence, KB docs; layman wording for automation KB; no RTL details or bugs in design notes ("why reading the rtl?", "too much technical/RTL detail") [s:597de286] [s:845d97e4] [s:a393efbf] [s:207ad18d].
- Only document tested features; generic not AVV-specific; no irrelevant config tables; stop/cleanup as last step [s:845d97e4] [s:404818df].
- Confluence edits: draft first, publish only on approval, add only approved lines, content-sized column widths, hyperlinks with names not IDs [s:13205f4a] [s:8fbde882].
- KT document is "what was done / pending / next", not teaching; open to points beyond the mentor list [m:kt-plan-must-cover] [s:13205f4a].

### 8.7 Jira and vendor communication

- Comcores tickets: short description, numbered direct questions, Priority, Release ID; no RTL mentions, no board port map, no "our understanding" lists, no test IDs; address the vendor as "you"; don't write "Comcores" inside a ticket to Comcores; register-level steps only when there is a board observation; single direct question preferred; no unverified IEEE claims; start the story with the spec fact when relevant; Issue 1/Issue 2 structure [m:comcores-jira-short-no-internals] [s:621eb77e] [s:a7927af6] [s:87ea9e92] [s:a393efbf].
- Internal Jira: short, crisp, human-sounding, ASD-STE100, real release/bitfile names, written as work to be done, directive; "don't reflect my understanding into the desc"; no "already exists" wording [s:5c9c9412] [s:9d7f55db] [s:0054ba76] [s:a393efbf].
- Mail to manager short [s:b3521e40].

### 8.8 Commits and PRs

- One-line commit messages, sometimes with a few short bullets listing test names; no Co-Authored-By/AI attribution (commits presented to the mentor as own work, 2026-11-18); when rewording change only messages [s:42991a6a] [s:5141513f] [s:a393efbf].
- PR descriptions follow `.github/pull_request_template.md`, brief, ASD-STE100, no filler/placeholders ("rubbish"), facts only, test-group table [s:597de286] [s:b7143a78].
- Minimal diff vs dev (keep dev's PHY order; restore unrelated whitespace/regmap changes) [s:5141513f] [s:597de286].

### 8.9 Board, FRQ and ZeBu rules

- btc804: ask before programming, lock always, never force-release, close only own UART session, release at end, read-only server [m:fpga-board-run-rules].
- FRQ: read logs only unless asked to submit; use the specified pipeline; bitfile assumed programmed unless stated [s:82684f90] [s:ed329670].
- ZeBu: one module (U0.M2) only, never block both; short counts -> raise wait and retry; burst loss -> print SoC counters; record only full runs (failed_logs per test, passed_logs collective); STATUS.md + short chat updates; Excel column E only for the campaign's results; pause when asked and let the current run finish; don't kill others' processes [m:zebu-debug-rules] [s:404818df].
- Won't run unexplained commands on shared hosts [s:846d40ca].

### 8.10 Presentations and reports

- Draft/outline first; no dark or "AI-looking" templates; plain white + one accent (GF orange FF6012 style); big readable box text (grow box, 13 pt floor); real arrows only for sequences; never regenerate hand-edited decks, patch single slides [m:slides-fill-box-text-size] [m:final-ppt-hand-edited] [s:47a8fb3b] [s:e85fc081].
- College/end-term material anonymised (no Comcores, BumbleBee, R-SoC/P-SoC/ZeBu, release IDs, Jira/Confluence, hostnames, measured numbers in the mid-term deck) [s:31342f03] [s:affdc2e6].
- Final company deck: college-project framing, automation as a sub-part, no tshark/pktgen mention, don't mention reading RTL in challenges, "don't quote me" [s:47a8fb3b].

### 8.11 Communication style expected from Claude

- No guesses; final answers with evidence ("check from the rtl", "do not make mistakes", "come with final answer"); verify against code, not notes ("md file or actual code?") [hist] [s:621eb77e].
- Layered explanations with diagrams for new topics (standard -> HW requirement -> our HW), "two registers at a time", layman explanations, exact command sequences [s:35810add] [s:32545721] [s:95dc7d36].
- Explain in words before drafting some tests [s:42991a6a].
- The user tests judgment with rhetorical requests ("do the same for X") [m:judge-before-applying-pattern].
- Blunt pushback when Claude is wrong (e.g. 2026-10-22, "are u hallucinating?", "see i was right") [s:7a12723f] [s:32545721].

---

## 9. Recurring correction episodes (Claude wrong, corrected)

| Date | Claude's claim / action | Correction | Evidence |
|---|---|---|---|
| 2026-10-13 | Added UART ctrl to self-loopback test with count 0 | Rhetorical test; loopback never egresses | [m:judge-before-applying-pattern] |
| 2026-10-19 | Blind `sed s/AVV_SDMA_/SDMA_AVV_/g` corrupted macros | Reverted macro names individually | [s:7a12723f] |
| 2026-10-20 | Blamed missing LLP BIU enable | Already done by test_framework_init; retracted | [s:7a12723f] |
| 2026-10-22 | Trap dst "port 0" as empty mask 0x0 | Mask 1<<0 | [s:7a12723f] |
| 2026-10-23 | 5-section trap_debugging.md | "delete whole file and write table only" | [m:docs-only-what-was-asked] |
| 2026-11-13 | 032/033 asserted RTL behaviour (port 5) | Tests must assert spec | [s:42991a6a] |
| 2026-11-17 | Blamed SRAM overflow for silent board | Linker region 1 MB; real cause stale CMake platform | [s:854803da] |
| 2026-11-17 | Claimed PORT_SPEEDS/link mismatch | Speeds consistent (RGMII 100M) | [s:621eb77e] |
| 2026-11-18 | Advised reverting SDMA instance 1 move | Move was deliberate; run 1061 passed with it | [s:854803da] |
| 2026-11-19 | IRQ/DMA race for run 1212 | Aligner corruption (after model switch) | [s:42991a6a] |
| 2026-11-24 | SDMA IRQ wire is level | RTL: 1-clock pulse | [s:32545721] |
| 2026-11-25 | Terminator overwrite race in 026 | Run 1548 disproved; user's start-offset hypothesis | [s:32545721] |
| 2026-12-01 | cco_hw_reset clears counters; queue drops counted on ingress for lookup drops | Core clear not wired; lookup drops not counted (runs 1766, 1784, Christopher) | [s:bb76c97c] |
| 2026-12-03 | Test overwrote ring -> halt; HW_READ_PTR advance proves frames sent; frame buffer overflow | Board counters disproved each (port 5 enqueue 37, 5 garbled frames) | [s:597de286] |
| 2026-12-14 | IRQ-clear race for ZeBu burst loss | User rejected; real cause 8 KB drop threshold | [s:95dc7d36] [s:404818df] |
| 2026-12-21..23 | CIR unit "244 kbit/s per unit" -> TODO "it's a bug" | RTL CIR[31:15], ~0.93 x bytes/s; do not file | [s:a7927af6] [m:todo-jira-fmi-cir-eir-unit] |
| 2026-12-30 | PSFP exemption of trapped/CPU frames as possible RTL bug | Regmap exemption only for null-stream demotion; test expectation wrong | [s:ed329670] [m:psfp-trapped-cpu-frames-policed] |
| 2026-12-29 | Misread "asd-stee100" as a hostname | It was the ASD-STE100 style skill | [s:a393efbf] |

---

## 10. Credentials and security hygiene

- Atlassian API tokens were pasted into chat on 2026-11-02, 2026-12-05 and 2026-12-14; Claude advised revocation; the user said on 2026-12-18 they were already revoked; tokens excluded from the handover bundle (jira.json, settings.local.json) [hist] [s:597de286] [s:13205f4a] [s:315c4246].
- API account changed: amalviya@mips.com stopped working (401/403); adarshkumar.malviya@globalfoundries.com since 2026-12-05 [m:atlassian-account-email].
- The permission classifier blocked credential reads; Claude used skills instead of printing jira.json [s:9d7f55db] [s:315c4246].
- Confidential material kept out of college deliverables (sanitisation lists) [s:31342f03] [s:affdc2e6].

---

## 11. Lessons learned (as stated or demonstrated in sessions)

- Read the RTL to predict behaviour, then confirm on the board; RTL readings by Claude were wrong several times and board counters or Comcores answers settled them [s:bb76c97c] [s:597de286].
- Encode every recurring correction as a memory rule; check memory and the KB before re-deriving facts [m:claude-knowledge-base].
- Match test-plan rows by name, never by ID; IDs drift between code and sheet [m:update-test-plan-skill].
- Keep tests honest to the spec; isolate known bugs in 99x reproducers [s:42991a6a].
- For long board/emulator campaigns, use cheap executor agents with a fixed command set and one analyst agent; persist state outside /tmp [s:404818df].
- Check the build platform, bitstream and PC partner before blaming code [m:check-cmake-platform-before-frq] [s:82684f90].
- Without network packages, small stdlib tools (OOXML, PDF, COM rendering) are enough for office deliverables [m:pptx-generator-no-deps].
- Hand-edited deliverables must be patched, never regenerated [m:final-ppt-hand-edited].
