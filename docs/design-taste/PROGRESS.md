# Design Taste — research status and next gates

Last updated: 2026-12-02.

## Goal

Investigate whether contextual design knowledge, reference-grounded judgment and an evidence-based refinement loop improve coding agents' UI output. Design Intelligence System is a possible longer-term direction; do not infer that a hosted service, plugin or new repository has been approved.

## Current operating direction

Practice first: operate a minimal workflow using existing tools and human or authorized computer-use handoffs. **databricks-agent is the selected first pilot.** See [PRACTICE-FIRST.md](PRACTICE-FIRST.md) for the delivery/learning loops, confidentiality boundary, candidate tools and pilot acceptance. No concrete UI task has been selected or implemented. Productize only when repeated evidence justifies it.

## Research history and evidence

| Stage | Delivered | Evidence / remaining gap |
|---|---|---|
| v0.1 | Three skills: direction, critique, refine; 24 supplementary judgment rules | Initial author synthesis, not measured |
| v0.2 | [Research report](RESEARCH.md), 32 normalized rules, 8 reconciled conflicts, source links, three installable experimental skills | 12/12 synthetic browser detector examples; no skill effectiveness claim |
| v0.3 lab | [Visual Case Library & Benchmark](LAB.md), 8 authored A/B pairs, 12 benchmark scenarios, preparation/capture/blinding/scoring scripts | 16/16 teaching renders; 24/24 unchanged starter renders; 20 interaction proxies and 4 data-text checks passed; 3 protocol tests passed; 0/90 comparative runs |
| v0.3 references | [Qiaomu implementation review](REFERENCE-RESEARCH.md), 11 text-reviewed reference candidates + 2 discovery sources, bilingual tag search | 15/15 authored ranking smoke cases; Node CLI not independently executed in that pilot; no visual verification of real cases; 0/36 reference-ablation runs |
| Landscape expansion | [Design Intelligence landscape](LANDSCAPE.md), subsystem comparators, candidate card model and reasoning approach | Public documentation review; new projects not run; no code changes in this stage |
| Design intelligence vision | [Concept note](DESIGN-INTELLIGENCE.md), eight research directions, nine experimental hypotheses and four research phases | Proposed conceptual architecture only; no new implementation or experiments |

The 90-run comparison and 36-run retrieval ablation are plans, not observations. The public confirmation split is not a sealed holdout. No independent human preference results yet. Existing installed skill behavior is unchanged by the v0.3 research branch.

## Research backlog (proposed sequence, not committed milestones)

The immediate practical step is the databricks-agent pilot (R0); controlled benchmark and upstream research remain independent workstreams.

| Workstream | Priority and question | Concrete evidence / exit condition |
|---|---|---|
| R0 — Practice-first pilot | P0: Can a minimal human-operated toolchain deliver a useful real UI change? | Scope one task from the actual application, follow the project design system and delivery gates, capture matched evidence and human feedback, distill a reviewed learning record; no unauthorized external transfer |
| R1 — Benchmark execution | P0: Can we measure the current three skills before adding complexity? | Freeze model/host/effort, upstream skill commits, budgets and input fixtures; establish coding-agent adapter or repeatable local run procedure; complete a matched screening block; capture failures, actual telemetry and blinded judgments; do not score unexecuted runs |
| R2 — Inspo | P0: Can an existing system supply references rather than building our own scraper and index? | Pin repository; trace collection, capture, extraction, index and retrieval; run a small rights-safe sample or document blocker; record schema, costs, provenance, limits and recommendation quality |
| R3 — Design Scope / Design DNA | P1: What is the minimal useful case schema? | Compare observed schemas and extraction implementations; inspect a small sample of actual render/state evidence; distinguish measured from inferred attributes; propose a backward-compatible card migration only if needed |
| R4 — UI Design Knowledge | P1: Does composition-aware reasoning improve design? | Trace pattern and recipe formats, compatibility logic and exception handling; create a few conflicting-pattern tasks, compare against rule-only baseline; no universal style bans |
| R5 — Frontier Design Benchmark and complementary studies | P0: Are our judge, rubric and data appropriate? | Verify source identity, original evaluation protocol, rater population, rubric and result denominators; inspect reusable data rights; define independent holdout and human preference protocol before executing confirmation |
| R6 — Designer feedback | P2: Which feedback is useful for future designs? | Verify original paper and data; define context-bound preference records with concrete critique and before/after evidence; do not train from unreviewed model labels or infer persistent preferences without consent |
| R7 — Real-world curation | P1: What do genuinely good alternatives look like? | Inspect actual render or public demo with viewport/state, rationale and rights; include good-vs-good and contextual exceptions; keep discovery index separate from reviewed cases |
| R8 — Reference contribution | P1, after execution plumbing: Do references improve the skill? | Run the separately planned 36-run A/F/F+R ablation with frozen retrieval, bounded context and same model/budget; record abstention and cost; compare matched human ratings and functional floors |

R1, R2 and R5 can proceed independently. R3/R4 inform any subsequent architecture revision. R7 may use R2/R3 if justified. Do not expand the rule count or build an MCP server merely to complete the architecture diagram.

## Decision gates

1. Baseline evidence before feature expansion. Preserve the existing protocol; revisions must be recorded before the relevant runs.
2. Reuse vs build: assess actual source quality, licenses, integration effort and retrieval effectiveness before adopting any dependency.
3. Knowledge integration: promote only rights-cleared, provenance-linked, context-specific knowledge; record conflicting evidence and unknowns.
4. Skill promotion: require task/functional floors, independent preference evidence and acceptable cost; report coverage and uncertainty. If evidence is weak, retain prototype status or adopt a stronger existing solution.
