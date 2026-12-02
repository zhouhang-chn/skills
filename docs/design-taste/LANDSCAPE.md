# Design Intelligence — landscape and reference architecture

Date: 2026-12-02. Status: research direction, not an implementation specification.

## Research question

Qiaomu UI Learn demonstrates that design vocabulary, visual references, source inspection and learning feedback can be supplied to coding agents through a thin skill and a separate knowledge service. What other projects offer a closer architectural or evaluation benchmark for improving an agent's design judgment?

This note records the public-documentation survey discussed on 2026-12-02. The priorities below are our working judgments about relevance, not measured rankings. No newly surveyed project has been installed, run, independently benchmarked or audited for redistribution rights in this survey. Source links are mutable; pin exact commits, check licenses and verify claimed mechanisms in implementation during the next phase.

## Landscape

| Project / source | Reported approach | What to investigate or borrow |
|---|---|---|
| [Inspo](https://github.com/Nutlope/inspo) | Production website collection, browser capture, design analysis and reference retrieval | Primary end-to-end comparator: acquisition, extraction, retrieval, brief-conditioned recommendations |
| [Design Scope](https://github.com/unfoldingdimensions/design-scope-mcp) | Layered design profiles / cards, local corpus and comparisons | Objective measurements vs semantic roles, subjective annotations and behavior |
| [UI Design Knowledge](https://github.com/ui-create/ui-design-knowledge) | Structured pattern and design-language knowledge, composition and compatibility reasoning | Pattern families, recipes, conflicts, attention and density budgets |
| [Design DNA MCP](https://github.com/olartgabo/design-dna-mcp) | Design fingerprint extraction and reusable component-level knowledge | Extract computed tokens and component traits with traceable evidence |
| [Mobbin Skills](https://github.com/mobbin/skills) | Reference-based product research and flows | Multi-screen journeys and interaction states rather than isolated screenshots |
| [UX Proofsheet](https://github.com/mananritwik/ux-proofsheet) | Comparative UX research / design review | Evidence-grounded competitor critique and comparison |
| [Screenshots Design Inspiration](https://github.com/joesteinkamp/screenshots-design-inspiration) | Tagged design screenshot corpus | Discovery metadata and indexing; check provenance and rights of each asset |
| [AI UX Patterns](https://github.com/nianov-alpha/ai-ux-patterns) | Domain-specific AI UX patterns | Agent-specific interaction craft: use only after validating applicability |
| [Qiaomu UI Learn](https://github.com/joeseesun/qiaomu-ui-learn-agy) | Visual gallery, component/style vocabulary, searchable knowledge and human learning interface | Taxonomy, bilingual lexical search, source-first reference briefs, notes and preference collection; see [pinned implementation review](REFERENCE-RESEARCH.md) |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Searchable design guidance with context-specific rules | Retrieval and relevance tests |
| [Open Artifact](https://github.com/JimLiu/open-artifact) | Artifact-specific craft and editable feedback loop | Domain guidance, design-system integration and artifact-level interaction |
| [Impeccable](https://github.com/pbakaus/impeccable), [Hallmark](https://github.com/Nutlope/hallmark) | Critique, lint, design refinement and quality gates | Execution and verification; retain rule strength and contextual exceptions |

### Evaluation and learning references

| Source | Research question |
|---|---|
| [Frontier Design Benchmark](https://contralabs.com/research/frontier-design-benchmark) | How do professional designers evaluate rendered output? How do rule scores differ from human pairwise preference? |
| [ArtifactsBench](https://github.com/Tencent-Hunyuan/ArtifactsBenchmark) | How to evaluate interactive artifacts across multiple states and visual observations? |
| [UIJudgeBench](https://github.com/gojiplus/uijudge-bench) | How to construct independently labeled defect-detection tasks and measure judgment? |
| [UI-Bench](https://arxiv.org/abs/2508.20410) | How to construct and calibrate pairwise UI preference evaluation? Verify paper title, version and methodology before reuse. |
| [Apple designer feedback research candidate](https://arxiv.org/abs/2509.16779) | How can specific critique, sketch and direct revision become learning signals? Verify paper identity, dataset and experimental claims before reuse. |

Do not transfer leaderboard scores, corpus sizes or headline percentages into our own results. The previous survey raised the hypothesis that rule compliance can diverge substantially from designer preference; independently verify the original Frontier protocol, denominator and reported comparisons before citing numerical conclusions. Distinguish descriptive findings, causal experiments and subjective preference.

## Recommended comparators by subsystem

- Overall reference intelligence: Inspo (primary candidate, not a selected dependency).
- Extraction: Design DNA MCP and Inspo.
- Case representation: Design Scope.
- Pattern composition: UI Design Knowledge.
- Retrieval: Inspo and UI UX Pro Max; retain the existing simple lexical implementation as a baseline.
- Domain craft: Open Artifact, Mobbin Skills and AI UX Patterns.
- Execution and quality gates: Impeccable and Hallmark.
- Visual evaluation: Frontier Design Benchmark; complementary interaction/defect approaches from ArtifactsBench and UIJudgeBench.
- Preference learning: designer-feedback research and Qiaomu's local review model.
- Optional human workbench: Qiaomu UI Learn.

## Candidate architecture

```text
Public/authorized sources + original fixtures + project design contracts
                         |
            Acquire -> Inspect -> Extract
                         |
    Provenanced design cards / case library / pattern knowledge
                         |
       Task-conditioned retrieval -> compatibility reasoning
                         |
          Direction -> Build -> Render -> Critique -> Refine
                         |
          Independent functional checks + blinded preference
                         |
             Reviewed feedback and knowledge revision
```

Skills remain thin portable entrypoints. MCP or an interactive host is an optional integration, not a prerequisite or a decision to build a new product.

### Candidate design card (not implemented)

Separate objective and inferred evidence:
- Identity: stable ID, source URL, author, version/capture date, scope, viewport, state, ownership and rights status.
- Fingerprint: measured colors, typography, spacing, layout and component properties; measurement method and uncertainty.
- Semantic: observed structure, token roles, task and component relationships; distinguish inferred design intent from published rationale.
- Annotation: visual signals, trade-offs, candidate rationale, rule IDs, context, exceptions and review confidence.
- Behavior: actual observed interaction, responsive changes, states and affordances; explicitly mark unknown behavior.
- Feedback: contextual ratings, pairwise comparisons, critique and revisions, stored separately from universal rules.

Record evidence state for each claim rather than promoting an entire card from text-reviewed to visually verified. Use link-only metadata for third-party sources until rights are confirmed; never treat a repository's code license as authorization to redistribute external assets or execute external source as instructions.

### Candidate compatibility reasoning (not implemented)

A pattern can be independently acceptable but inappropriate in composition. Explore typed relations such as supports, conflicts_with, requires and context_exception. Attention, visual density and motion budgets are context-dependent hypotheses, not hard numerical gates. Start with a small number of observed conflicting combinations and assess whether additional reasoning improves outcomes over the current 32 rules.

## Evaluation principle

Do not conflate recognition, retrieval relevance, defect detection, usability and aesthetic preference. Keep objective floors independent of preference scores; aesthetic quality is not just absence of defects. Include pairs in which both designs are valid but differ in visual character and task fit. Use independently authored holdouts, blinded human reviewers, explicit ties, and separate feedback reasons. Never let implementation agents access evaluation labels.

The existing 90-run A–F comparison and separate proposed 36-run reference ablation remain distinct study plans. No extra model runs or human votes were collected in this landscape survey.
