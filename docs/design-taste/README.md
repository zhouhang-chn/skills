# Design Taste v0.2 — Research prototype

Read RESEARCH.md, then knowledge/rules.json and knowledge/conflicts.md. Includes three experimental Agent Skills (install the individual top-level folders: [design-direction](../../design-direction/SKILL.md), [design-critique](../../design-critique/SKILL.md), [design-refine](../../design-refine/SKILL.md)), a source-linked registry, and a reproducible browser smoke test. English skill artifacts; suitable for hosts that support Agent Skills, subject to compatibility testing. No external scripts are bundled.

Run the pilot with Python + Playwright + Chromium installed: `python tools/browser_pilot.py` (set `CHROMIUM_PATH` if needed). Its results are written to `benchmarks/pilot-results.json`. This is not a general-purpose linter or comparative evaluation.

Proposed comparative benchmark: benchmarks/PROTOCOL.md. The prototype is not production-ready and its visual-quality benefit has not been demonstrated. Original v0.1 supplementary rule details remain in ../../design-critique/references/rules.md; normalized research rules govern conflicts. Canonical knowledge is in knowledge/; copied references in each skill must be kept synchronized.

## v0.3 — Visual Case Library and Benchmark Lab

See [LAB.md](LAB.md) for the eight paired visual cases, twelve runnable benchmark scenarios, rendering and blinded-review workflow, and actual starter smoke-test results. Comparative model runs and human ratings are still pending. Generate the annotated gallery locally with `python tools/lab.py library /tmp/taste-gallery`.

## Real-world reference research

See [REFERENCE-RESEARCH.md](REFERENCE-RESEARCH.md) for Qiaomu UI Learn analysis, the link-only reference seed, bilingual retrieval smoke test and proposed reference-context ablation. Text review is not visual validation.

## Research landscape and progress

- [Research status and next gates](PROGRESS.md): implemented assets, actual validation, open questions and proposed research backlog.
- [Design Intelligence landscape](LANDSCAPE.md): expanded comparators beyond Qiaomu, candidate architecture and evaluation/learning research. Documentation review only; no new integration or measured model improvement.
- [Design Intelligence System vision](DESIGN-INTELLIGENCE.md): eight research directions, conceptual architecture, nine testable hypotheses and evidence-gated research phases. A concept note, not a new implementation commitment.
- [Practice-first operating model and pilot](PRACTICE-FIRST.md): human/computer-use toolchain, two learning loops, databricks-agent as first pilot, and evidence-driven productization gates.
