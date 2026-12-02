# Design Intelligence System — research vision

2026-12-02 · Concept note, not an approved implementation specification.

## 1. Objective

Skills are portable entrypoints to knowledge and capabilities. The long-term research question is whether a system can accumulate, retrieve, reason over, evaluate and continuously improve design knowledge instead of relying exclusively on a model's latent aesthetic intuition.

Start with web UI and coding-agent design tasks. Broader artifact types, a standalone product, a hosted service, MCP integration, graph infrastructure and model training remain optional directions, not commitments.

A useful system should improve task fit and aesthetic quality while preserving integrity, functionality, accessibility, brand constraints and reasonable execution costs. It must distinguish verified facts from interpretations and subjective preferences. Complexity is justified only by measured incremental value.

## Practice-first route to the vision

The agreed starting point is a human-operated workflow using existing products, assisted by authorized computer use where practical. The first pilot is databricks-agent. Real delivery and a separate learning loop provide the basis for incremental skill improvements and selective automation. See [PRACTICE-FIRST.md](PRACTICE-FIRST.md). The conceptual architecture below is a research horizon, not a platform to build before practice.

## 2. Conceptual architecture

```text
Design world (products, artifacts, systems, human experience)
       |
       v
Perception -> Knowledge production -> Knowledge representation
                                           |
                                           v
Product brief + project contract -> Retrieval -> Reasoning
                                                   |
                                                   v
                    Design Harness: Direction -> Generate
                        ^                         |
                        |                         v
                        +--- Refine <- Critique <- Render
                                                   |
                                                   v
                           Independent evaluation / human feedback
                                                   |
                                                   v
                         Reviewed learning and knowledge revision
                                                   |
                                                   +--> Knowledge representation
```

This is a conceptual data/control flow, not a description of current implementation. Independent evaluation must remain isolated from the generator; its private labels and holdout cases must not enter the execution context. Only approved learning evidence is admitted to future knowledge versions.

## 3. Eight research directions

| Direction | Research problem | Candidate outputs / evidence |
|---|---|---|
| Design Perception | How to understand an artifact beyond screenshot descriptions? Measure visual properties, infer hierarchy and grouping, observe interaction and responsive states; distinguish observed facts from inferred intent. | Provenanced visual/DOM measurements, state captures, semantic annotations, confidence and missing evidence. Compare Inspo, Design DNA MCP and Design Scope. |
| Design Knowledge Engineering | How to transform individual examples into transferable knowledge? Observation → Extraction → Abstraction → Generalization → Validation. Can automated hypothesis generation discover useful contextual rules? | Curated cases, patterns, candidate principles, counterexamples, scope, source and verification. |
| Design Ontology & Knowledge Graph | How to represent design decisions, user tasks, components, styles, cases, principles and constraints with explicit relations? | Minimal schema and typed links: applies_to, supports, conflicts_with, requires, alternative_to, constrained_by. Compare graph-enabled reasoning against simpler representations before adopting graph infrastructure. |
| Design RAG | Which retrieval and context compilation strategies supply the most useful evidence? | Lexical, semantic, visual, structural, relational and preference-conditioned retrieval; task/surface/contract filtering; relevance, abstention, context budget and downstream quality measurements. |
| Design Reasoning | How to balance competing objectives and compose individually valid design choices? | Contextual trade-off rationale, compatibility checks, alternatives, bounded search: Diverge → Compare → Critique → Refine → Converge. Preserve explicit constraints and record exceptions. |
| Design Harness | How to turn design decisions into verifiable artifacts and prevent drift? | Design contract, plan, actual render, deterministic lint, independent review, targeted refinement, before/after evidence and drift analysis. Keep tool and host adapters separate from knowledge. |
| Design Evaluation | How to measure recognition, judgment, explanation, generation and improvement independently? | Matched task completion, functional floors, defect detection, blind preference (including good-vs-good pairs), critique accuracy, cost and regression. Calibrate raters, preserve ties and unknowns, and use private independently authored holdouts. |
| Taste Learning | How to improve future decisions from human feedback and experimental evidence without mistaking preferences for universal truths? | Context-bound ratings, comparison reasons, revision history, preference-weighted retrieval and reviewed knowledge changes. Explicit consent for persistent personal preferences; no automatic promotion of model self-judgments. |

## 4. Knowledge and preference boundaries

Distinguish general principles and applicable floors, domain craft, project-specific design contracts, and consented personal preferences. Personal taste is conditional on task and context, not a universal style. Project contracts and stylistic preferences cannot silently override applicable functional, integrity or accessibility floors. Where constraints conflict, surface the conflict and preserve evidence.

Knowledge candidates should record source, version, rights, scope, observation method, confidence, exceptions, counterexamples and validation status. Keep the discovery index, reviewed reference library, teaching cases and private evaluation sets distinct. Avoid copying third-party assets or treating retrieved source material as executable instructions.

## 5. Experimental agenda

All are proposed hypotheses, not established effects. Use matched tasks and fixed model/version, host, effort, permissions and budget wherever applicable. Record intervention versions, real telemetry, failed runs, uncertainty and functional regressions. Preregister the contrast, metrics and promotion criteria; do not change holdouts after observing outcomes.

| ID | Question / controlled contrast |
|---|---|
| E01 | Do design rules improve output? No skill vs current rules/skills; distinguish knowledge from workflow effects with a rule-only arm if needed. |
| E02 | Are examples more useful than textual rules? Matched rule-only vs case-only vs combined context; control context budget and task relevance. |
| E03 | Does a structured Design Card help beyond screenshots? Same cases as screenshot-only vs card-only vs combined; separate measured and inferred fields. |
| E04 | Does task-conditioned retrieval outperform fixed context? Compare matched static and retrieved knowledge within the same token budget; test abstention. |
| E05 | Does bounded multi-option search outperform one-shot generation? Control compute/time budget and report both quality and cost. |
| E06 | Does relational knowledge improve composition? Flat rules vs typed compatibility relations on independently authored conflicting-pattern tasks. |
| E07 | Does independent critique improve refinement? Self-review vs independent review with matched iteration budgets and comparable before/after states. |
| E08 | Does human feedback improve personalized outputs? Frozen vs consented feedback-informed retrieval on later tasks; distinguish individual preference from broad usability. |
| E09 | Can automated knowledge production discover generalizable design principles? Generate candidate hypotheses, test on independent cases, include counterexamples and require reviewed promotion. |

E01 and E02/E04 relate to, but do not replace, the existing [90-run comparison](LAB.md) and [36-run reference ablation](REFERENCE-RESEARCH.md). Neither planned study has comparative agent runs or human votes yet. Future experiments should be scoped separately, avoiding redundant arms and unnecessary cost.

## 6. Research ordering

1. **Measurement:** establish a trustworthy baseline, executable benchmark and independent human review before promoting new capabilities.
2. **Knowledge:** investigate reference acquisition, perception, provenance and minimal Design Card representation; curate a small rights-cleared sample with good-vs-good comparisons.
3. **Intelligence:** test context compilation, compatibility reasoning and bounded decision search; add infrastructure only after a simpler baseline demonstrates a gap.
4. **Self-improvement:** collect specific critique and revisions, generate candidate knowledge, run independent experiments, review and version accepted changes. Preserve rejected hypotheses and negative evidence.

These phases are a research ordering, not committed release milestones or a strict dependency chain. Detailed comparator research and actionable gates are tracked in [LANDSCAPE.md](LANDSCAPE.md) and [PROGRESS.md](PROGRESS.md).

## 7. Long-term hypothesis

A self-improving design intelligence system could observe high-quality work, formulate contextual design hypotheses, generate test artifacts, independently evaluate them, and preserve validated findings as new knowledge. This resembles an experimental research loop rather than automatic prompt expansion or unreviewed self-training.

The central research areas are knowledge production, contextual design reasoning and evidence-driven taste learning. The system must earn any claim of superior design quality through independent evaluation, not architectural sophistication or corpus size.
