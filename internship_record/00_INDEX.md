# Internship record of Adarsh Kumar Malviya — INDEX (read first)
scope: entry point; what this record is, how it was built, which file answers which question
see_also: all files in this folder

## What this is
- A factual record of Adarsh Kumar Malviya's internship at MIPS (a GlobalFoundries company), 2026-06-08..2026-12-31, as a student of MNIT Jaipur. Main work: pre-silicon validation (AVV tests) of the Comcores 1G TSN Ethernet switch IP and its Stream DMA (SDMA) in the RavenDrive RISC-V SDK (`~/work`), on FPGA boards (btc804/btc805, P-SoC and Bumblebee R-SoC) and ZeBu emulation; RTL root-cause analysis; Jira tickets to Comcores; test plans; KT handover; presentations.
- Written for AI agents first. It is general purpose: revisit the work, write a resume or CV, write KT or handover docs, prepare for interviews, or answer any question about the internship.
- Built 2026-12-30 from: 76 deduplicated Claude Code chat transcripts (2026-10-19..12-30), 4,614 typed prompts in `~/.claude/history.jsonl` (2026-07-17..12-30; the only source for July..mid-Nov), git history of `~/work` (637 commits by the intern), Claude memory files, the knowledge bases `~/claude` and `~/claude_adarsh`, the test plan `~/test_plans/BB_SDK_AVV.xlsx` and the deliverable files on disk.
- Evidence tags: `[s:xxxxxxxx]` chat session id prefix (see 16_sessions_catalog.md for paths), `[c:hash]` git commit, `[run:board/N]` FRQ run, `[m:name]` memory file, `[hist:date]` prompt history. Later corrections override earlier beliefs; superseded beliefs are noted.
- Known gaps: full chats from before 2026-11-18 were deleted automatically (only the prompts survive). Some draft files mentioned in chats no longer exist on disk. Details were cut in places to save tokens.

## File map (question -> file)
| File | Answers |
|---|---|
| 01_profile_and_context.md | Who, where, when; people and roles; company, products, IP, boards, RTL and SW releases, environment |
| 02_timeline.md | What happened each month and each week; milestones |
| 03_ws_early_phy_register_tests.md | Jul..Oct: bare-metal bring-up, PHY DP83865/MDIO, register R/W suites, loopback, diag_test, KB articles |
| 04_ws_avv_sdma.md | SDMA AVV suite: design, every test, findings, queue/TCM history |
| 05_ws_avv_switch_l2.md | FDB, hash, flooding, aging, learning, trap, VLAN tests and findings |
| 06_ws_avv_fmr_stats_psfp.md | FMR/CTF/mirroring, statistics, PTP/TSS, PSFP (CB, QCI, TPU, SFI, GCL, flow meter) |
| 07_ws_infra_automation_runs.md | PC automation protocol, FRQ runs, board rules, ZeBu campaign, R-SoC port, presets/ELFs, benchmarks |
| 08_findings_rtl_bugs_catalog.md | Catalogue of every IP/RTL/driver/doc bug or behaviour found, with evidence and status |
| 09_communications_jira_confluence.md | Jira tickets (CS-/MCUSDK-), Comcores replies, Confluence pages, emails, PRs |
| 10_deliverables_docs_presentations.md | Test plans, KT docs, design docs, decks, reports, resume drafts, side tasks |
| 11_code_inventory_git_tests.md | Branches, commits, PRs, full test-ID catalogue (162 tests), renumbering maps, helpers |
| 12_ai_tooling_and_working_style.md | How Claude Code was used: skills, agents, memory; the intern's working-style rules |
| 13_achievements_metrics_skills.md | Quantified outputs, technical skills with evidence, problem-solving episodes |
| 14_open_items_handover.md | Everything pending at 2026-12-30; next steps for a successor |
| 15_glossary.md | Acronyms and project-specific terms |
| 16_sessions_catalog.md | Every chat session: id, dates, topic, transcript path, duplicates/forks |
| SUMMARY_compact.md | Self-contained ~2K-word (~4K-token) summary for small models (Haiku); give this alone when context is tight |
| facts.jsonl | One atomic fact per line (tests, bugs, Jiras, docs, runs, decisions) for filtering |
| raw_notes/ | Per-session extraction notes (batch_00..10), prompt-history timeline, static-source notes, transcript manifest. Use these for detail the topic files left out |

## Original sources (for deeper digging)
- Live chats: `~/.claude/projects/-home-amalviya-work/*.jsonl` (also `-home-amalviya-Adarsh-Shared`, `-home-amalviya-presentations-aditi-presentation`). Backup copy with 17 older chats: `~/claude_adarsh/transcripts/` (zipped duplicate: `~/claude.zip`).
- Prompt history: `~/.claude/history.jsonl`. Memory: `~/.claude/projects/*/memory/`. Knowledge bases: `~/claude/`, `~/claude_adarsh/`, `~/Notes/Claude_ref_files/`.
- Code: `~/work` (branch feat/avv_switch, HEAD 7275199e at 2026-12-30). Test plan: `~/test_plans/BB_SDK_AVV.xlsx`.

## Suggested reading order
- Quick overview: 00 -> 01 -> 02 -> 13.
- Technical deep dive: 04, 05, 06, 08.
- Taking over the work: 14 -> 11 -> 07 -> 12.
