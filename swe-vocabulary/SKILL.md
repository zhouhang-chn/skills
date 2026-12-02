---
name: swe-vocabulary
description: Discover, research, apply, and maintain shared engineering, domain, and project terminology to make human-agent intent precise and grounded in implementation.
---

# SWE Vocabulary

Treat terminology as an index into reusable knowledge, not as jargon to memorize. Prefer a shared, precise term over repeated descriptions only when its meaning is agreed.

## Scope and storage

- Engineering: reusable software patterns and principles.
- Domain: concepts specific to the product or technical domain.
- Project: local concepts, conventions, and explicit deviations from standard definitions.

Reuse an existing glossary or vocabulary directory. If none exists, use `docs/vocabulary.md` in the consuming project. Split into indexed domain files only when useful. Keep reusable definitions distinct from local bindings; do not duplicate an existing authoritative glossary.

## Workflows

**Discover:** During research, design, implementation, or review, identify recurring concepts, ambiguous phrases, and named patterns that could improve future intent. Search existing vocabulary and aliases before proposing additions. Do not collect every technical word.

**Expand:** For explicit vocabulary research, seed from the current domain and investigate related patterns, alternatives, contrasts, prerequisites, and failure modes. Prefer primary documentation, standards, papers, or authoritative implementation sources. Use meta-research if deeper coverage is needed. Record sources and distinguish established terms from local coinages. Stop when new terms no longer materially improve understanding.

**Apply:** Retrieve only relevant entries by term, alias, or concept. Resolve ambiguity against the current task, project decisions, and implementation. Translate the selected term into observable behavior and constraints before coding. Mention it in design/PR text when helpful; do not add redundant comments merely to cite it.

**Ground:** Inspect actual code, decisions, contracts, and tests before linking them. Distinguish observed implementation from proposed behavior. Never invent paths, tests, or sources. A glossary is an index, not a substitute for authoritative contracts or acceptance criteria.

**Maintain:** After a relevant change or at iteration close, update affected definitions, aliases, implementation references, and status. Propose ambiguous or meaning-changing additions for human review; do not silently redefine established project language. Mark obsolete terms and link replacements. Keep changes scoped and avoid mandatory updates when there is no meaningful vocabulary delta.

## Entry template

```markdown
## Canonical term (optional translation)
- Scope: engineering | domain | project
- Definition: concise, discriminating meaning
- Use / constraints: when it applies, invariants, and important counterexamples
- Related / aliases: optional; distinguish easily confused terms
- Evidence: source links or authoritative project document
- Project binding: verified code / ADR / tests, or not implemented / not verified
- Status: proposed | adopted | deprecated
```

Omit optional fields that add no value. Keep a generic definition separate from project-specific policy or parameter values. Use stable relative paths and symbols rather than fragile line numbers.

## Quality gate

- Does this term compress an important, recurring intent or distinguish confusing alternatives?
- Is the meaning grounded, unambiguous, and scoped?
- Are sources and claimed implementation references verified?
- Can a human and an agent derive the same observable behavior?
- Does the change avoid duplicates, stale bindings, and unnecessary process overhead?

Report vocabulary changes, relevant references, and unresolved ambiguity. When no change is needed, say so briefly. Do not change product behavior or add workflow hooks merely to maintain the glossary.
