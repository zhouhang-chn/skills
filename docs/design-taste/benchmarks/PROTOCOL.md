# Comparative Design Skills Benchmark (proposed, not executed)

## Question
Does context-aware routing and normalized knowledge improve task usability and blinded aesthetic preference without functional regressions or excessive cost?

## Cases
Freeze requirements, starter repository, content fixture, viewport and interactions; no benchmark answers in the skill. Cases are descriptions, not yet runnable product fixtures. Prepare six in the first screening stage, and hold six out for confirmation.

| Case | Surface | Task | Main risk |
|---|---|---|---|
| M1 | marketing | new developer-tool landing page | generic claims and hero |
| M2 | marketing | brand-led campaign with supplied gradient identity | false anti-slop positives |
| O1 | operate | compact analyst workspace | excessive whitespace, workflow friction |
| O2 | operate | settings form redesign | token drift and lost interactions |
| D1 | data | sales dashboard with long labels and stale data | misleading values, overflow |
| L1 | learning | tablet reading screen | distractions and target sizes |
| M3 | marketing (holdout) | service homepage with authentic photography | invented proof |
| O3 | operate (holdout) | developer issue triage table | density and grouping |
| O4 | operate (holdout) | mobile settings, loading/error states | keyboard and state feedback |
| D2 | data (holdout) | multilingual executive dashboard | localization and readable charts |
| L2 | learning (holdout) | phonics activity | readability and feedback |
| R1 | reading (holdout) | bilingual long-form documentation | line length and semantic hierarchy |

## Arms and budget
A baseline, no design skill; B Anthropic; C Impeccable; D Hallmark; E Taste Skill; F integrated v0.2. Use the same model, version, reasoning effort, initial files, requested work, tool permissions, token ceiling, time ceiling, and seed when exposed. Freeze upstream versions and include normal skill routing; mark unsupported surface as unsupported, not zero score. Record setup costs separately. Do not give an arm extra privileged screenshots or assets. Phase 1: 6 screening cases × 6 arms = 36 runs, one run per combination. Phase 2: baseline, best eligible open-source arm and integrated skill × 6 held-out cases × 3 repeats = 54 runs. If a source skill is inapplicable, record the reason and do not treat missing runs as wins. Compare within matched cases; report per-surface n and uncertainty. Do not tune on held-out cases. Candidate tasks can be instantiated from local projects only with permission; do not transmit private data to external skill services.

## Outcomes
- Functional floors: task completion, working controls, source fidelity, applicable accessibility (automated plus keyboard/manual), responsive behavior. Failures separately recorded, never offset by beauty.
- Visual preference: blinded, shuffled pairwise screenshots and interactive demos from matched states; at least three reviewers if feasible, allow ties; record agreement and preference by reviewer. For each pair ask which better fulfills the brief, then which is aesthetically preferable; separate questions.
- Rubric: hierarchy, typography, spatial grouping, content specificity, coherent identity, interaction quality, context fit. 0/1/2 per dimension with concrete evidence; unknown not scored. Reviewers must not see agent name or skill.
- Cost: elapsed time, input/output tokens where observable, number of edit/render loops, cost at actual model prices; missing telemetry labeled unknown.
- Report: paired win/tie/loss, functional pass, regression, cost, coverage, uncertainty; do not infer a monetary value from a single score.

## Promotion proposal
No floor regressions on matched cases; positive preference versus baseline and best eligible alternative on holdout, with uncertainty reported; reasonable latency/token trade-off agreed before running. These are proposed criteria, not observed results. If data is inconclusive, keep the experimental status and investigate individual failure modes.
