# Design Taste v0.2 — Research prototype

Read RESEARCH.md, then knowledge/rules.json and knowledge/conflicts.md. Includes three experimental Agent Skills (install the individual top-level folders: [design-direction](../../design-direction/SKILL.md), [design-critique](../../design-critique/SKILL.md), [design-refine](../../design-refine/SKILL.md)), a source-linked registry, and a reproducible browser smoke test. English skill artifacts; suitable for hosts that support Agent Skills, subject to compatibility testing. No external scripts are bundled.

Run the pilot with Python + Playwright + Chromium installed: `python tools/browser_pilot.py` (set `CHROMIUM_PATH` if needed). Its results are written to `benchmarks/pilot-results.json`. This is not a general-purpose linter or comparative evaluation.

Proposed comparative benchmark: benchmarks/PROTOCOL.md. The prototype is not production-ready and its visual-quality benefit has not been demonstrated. Original v0.1 supplementary rule details remain in ../../design-critique/references/rules.md; normalized research rules govern conflicts. Canonical knowledge is in knowledge/; copied references in each skill must be kept synchronized.
