# Design Skills Research — v0.2 research prototype

2026-12-02 · Scope: web UI and design engineering, not universal aesthetics.

## Executive conclusion

Build a contextual design judgment system, not a larger universal prompt. Keep three skills (direction, critique, refine); normalize reusable knowledge, distinguish integrity/accessibility requirements from stylistic recommendations, load relevant guidance by surface, and require evidence. Reuse proven external detectors where practical, rather than rebuilding them all. This is a first systematic, selective source review and pilot, not an exhaustive literature review or a comparative agent benchmark.

## 1. Collect

Primary files reviewed directly or in the preceding Open Artifact review. Source IDs and exact URLs live in `knowledge/rules.json`. Main-branch links are mutable; commit SHAs were not pinned. The extraction is paraphrased, with no upstream scripts or artwork bundled. Verify individual file and asset licenses before redistribution; public availability alone is not permission.

| Source | Evidence examined | Contribution | Limitation |
|---|---|---|---|
| A Anthropic | frontend-design | subject-grounded identity, typographic roles, meaningful structure and motion | qualitative; file-specific license |
| I, IO, IN Impeccable | critique, operate, new-work; product overview | severity and persona-based review, domain routing, intentional color | some guidance is opinionated; no independent effect measurement here |
| H Hallmark | gates and sloplint source description | explicit severity tiers, static/render/judge split, evidence-based exceptions | house rules exceed universal requirements |
| O, OD, OS Open Artifact | design craft, data defaults, real components | domain craft, resilient layout, actual components and targeted edits | runtime-specific instructions not portable |
| T Taste Skill | taste-skill SKILL.md | marketing-oriented render and layout checks, copy and performance checks | landing-page assumptions do not generalize |
| P UI UX Pro Max | skill-content | context and semantic-outcome search, stack-specific retrieval, validate matches | catalog provenance and retrieval quality not independently audited |
| E Emil | emil-design-eng | feedback, anchored motion, interruptibility | animation recipes are contextual |
| U UI Skills | baseline-ui, create-design-md excerpts | UI hygiene, design system grounding | implementation prescriptions can be stack-specific |
| V Vercel | web-interface-guidelines | resilient text, forms, state, semantics and keyboard accessibility | not a complete taste model |
| G Google | DESIGN.md spec overview | machine-readable tokens and rationale, lint and diff | no aesthetic quality guarantee |
| W WCAG | normative reference for applicable accessibility criteria | contrast and accessible control requirements | a separate full conformance audit is needed |

Confirmed repository-level licenses in the source review: Impeccable and Open Artifact Apache-2.0; Hallmark, Taste Skill, UI UX Pro Max MIT. Other file-level licenses were not fully verified. Use original synthesis or cite upstream; preserve required notices if future releases incorporate licensed material. Do not copy paid Denotes material.

## 2–3. Extract and classify

The 32 rules in `knowledge/rules.json` are original consolidated candidates, each with ID, category, strength, scope, verification and source IDs. Not a claim that all sources agree with every combined rule. Distinguish:

- Floor (6): applicable integrity/accessibility/functional requirements.
- Contract (3): governing brief and design system.
- Default (15): contextual practices.
- Heuristic (3): suspicious patterns, not automatic failures.
- Judgment (5): qualitative review grounded in evidence.

Additional field for a future version: exceptions, positive and negative examples, detection capability and confidence, revision history. Keep dimensions independent of strength: typography, composition, color, motion, accessibility, data, interaction, etc.

## 4. Deduplicate

Semantic/manual consolidation, not counting exact strings or reporting a fabricated extraction reduction ratio. Examples: multiple sources' anti-template advice -> C12; existing brand and real component reuse -> C03; long-label and small-screen concerns -> C16/C24; grounded hierarchy -> C06; stable feedback and state coverage -> C17; render verification -> C27. Source IDs preserve multiple provenance links. The prior v0.1 rules are retained as supplementary inspection details, not a second independent gating system. The full raw upstream corpus has not been atomized, so completeness and inter-rater deduplication are unmeasured.

## 5. Reconcile

Eight explicit conflict resolutions are in `knowledge/conflicts.md`. Priority: applicable floors > authorized project/brief contract > domain practice > taste defaults > heuristics. For example, a gradient can be poor in a generic admin app yet suitable for a brand-led campaign; compact tables may be appropriate in analyst workspaces; approved fonts outrank novelty; interaction feedback is not decorative motion. Preserve an exception ledger rather than teaching agents to satisfy a detector by hiding the issue.

## 6. Benchmark

Actual narrow pilot: Chromium rendered 12 authored fixtures at 390x844. All 12 matched the expected set of findings for three limited checks: C13 (flat paragraph contrast), C14 (simple button-name proxy), C16 (root horizontal overflow). `benchmarks/pilot-results.json` contains the per-case results, `tools/browser_pilot.py` reproduces them. The pilot is synthetic, in-sample and tests only detection. It provides no evidence that the integrated skill beats any baseline in visual preference. See `benchmarks/PROTOCOL.md` for a proposed blinded cross-skill benchmark.

## 7. Integrate

This package includes revised v0.1 direction/critique/refine skills. Each includes the same generated registry and conflict policies to support self-contained installation. These are copies of one canonical source under `knowledge/`; synchronize on changes. Prior rules supplement detailed inspections. No automatic adapter for external lint, rule retrieval service, design image corpus, persistent preference learning, or production integration is implemented. Browser pilot is a standalone research tool, not a general production linter. Agent host discovery and actual task performance are untested. No user repositories have been modified.

## Next research priorities

1. Pin source commits, audit licenses and complete rule-level extraction; curate rights-cleared paired visual cases with human explanations.
2. Run the staged head-to-head benchmark, separating functional floors from visual preference and task utility.
3. Decide whether retrieval and extra commands are justified by measurable improvement; favor the smallest effective knowledge set. Only then promote the prototype or adopt an existing skill directly.
