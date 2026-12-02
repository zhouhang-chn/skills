---
name: design-refine
description: Improve a product UI through an evidence-grounded critique, targeted code changes, browser verification and before/after comparison. Use when asked to revise or polish an interface, not merely review it.
---
# Design refinement loop
1. Establish scope and protect functionality, content accuracy, accessibility and existing product conventions. Read project instructions. Do not change unrelated files.
2. Capture baseline screenshots and relevant interaction states when possible. Record viewport, route, data fixture, theme and state so comparisons are reproducible. If unavailable, report that limitation.
3. Use design-critique if installed; otherwise diagnose purpose, hierarchy, grouping, typography, consistency, accessibility and responsive fit from available evidence. Rank issues by user impact.
4. Choose a minimal coherent set of changes. For ambiguous aesthetic decisions, propose or compare alternatives only if scope permits. Preserve product facts and working interactions. Reuse tokens and components.
5. Implement. Run relevant existing build/test/lint commands. Inspect the actual after-render at matching viewports/states when possible. Check changed interactions, keyboard navigation, overflow and contrast where applicable. Do not substitute code inspection for visual verification.
6. Compare before/after against the same criteria. Log fixed, partial, regressed or unverified for each issue. If a change regresses a higher-priority criterion, revert or revise only your own change. Limit to two additional iterations by default; disclose unresolved defects.
7. Deliver changes, before/after evidence locations, tests actually run and limitations. Record explicit user preference separately from one-off design decisions; update shared design guidance only if authorized.

## Research-backed policy (v0.2 research prototype)
Read [references/conflicts.md](references/conflicts.md) and select applicable rules from [references/research-rules.md](references/research-rules.md) on substantive design work. Route by surface (marketing, operate, data, mobile, reading), then governing design contract. Do not convert heuristics into universal bans. In findings record rule ID, location, evidence, scope, severity and verification status. A waived heuristic needs a specific rationale; applicable accessibility/integrity/functional floors remain binding. The registry is provisional and is not a validated taste model.
