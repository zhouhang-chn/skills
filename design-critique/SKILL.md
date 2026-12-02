---
name: design-critique
description: Review a rendered website or application for visual hierarchy, content, typography, layout, interaction, accessibility and generic AI aesthetics. Use when asked why a UI looks cheap or how to improve its design.
---
# Design critique
1. Identify user task, product context, target viewport and design intent. Read existing DESIGN.md or tokens when available.
2. Inspect the actual rendered UI or supplied screenshots. If browser tools are available, capture representative desktop and mobile views, plus relevant states. If only code is available, label findings code-only; do not pretend to have visually inspected it.
3. Apply the normalized research registry in [references/research-rules.md](references/research-rules.md), selecting those relevant to the context. Establish whether each issue is observed, inferred or unverified.
4. Identify the first three focal points, the primary action and the biggest comprehension friction. Compare these to the intended hierarchy. Prioritize content and structure before cosmetic changes.
5. Report each finding as: ID, location/state, observation, rule, user impact, proposed change, verification method, severity (blocker/major/minor), confidence. Cite actual visible evidence or source file/selector. Separate objective defects from taste preferences.
6. Apply the evaluation rubric below; report N/A or unverified explicitly. Never invent a score for an uninspected dimension. Prefer the highest-impact three changes over comprehensive low-value churn.
7. Do not edit code unless requested.

## Rubric
Score each dimension 0 (fails), 1 (mixed), 2 (passes), or U (unverified), N/A (not applicable): purpose/content, hierarchy, composition, typography, color/contrast, consistency, interaction/state coverage, responsive fit, accessibility, distinctiveness appropriate to context. A 2 requires evidence. Report dimension scores and coverage, not a misleading aggregate. Accessibility or broken interaction blockers cannot be offset by aesthetic strengths. See rules for specific checks.

## Research-backed policy (v0.2 research prototype)
Read [references/conflicts.md](references/conflicts.md) and select applicable rules from [references/research-rules.md](references/research-rules.md) on substantive design work. Route by surface (marketing, operate, data, mobile, reading), then governing design contract. Do not convert heuristics into universal bans. In findings record rule ID, location, evidence, scope, severity and verification status. A waived heuristic needs a specific rationale; applicable accessibility/integrity/functional floors remain binding. The registry is provisional and is not a validated taste model.
