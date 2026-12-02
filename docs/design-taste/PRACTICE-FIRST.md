# Practice-first Design Intelligence — operating model and pilot

2026-12-02 · Direction agreed: start by operating a real design workflow with existing products, manually or through authorized computer use. Use **databricks-agent** as the first pilot project rather than starting with a marketing site. The workflow and individual tools below are candidates, not a verified integration or authorization to transmit project material to external services.

## 1. Strategy

Design Workflow → Design Skills → Design Intelligence System.

The research vision in [DESIGN-INTELLIGENCE.md](DESIGN-INTELLIGENCE.md) is a long-term hypothesis, not the initial build scope. Run the simplest useful workflow first; obtain real design experience and evidence; improve skills and tooling in response to recurring problems. Human handoffs are a valid implementation. Computer use can assist only in a supported, approved environment. Do not build a platform, new MCP server, large corpus or graph database simply because the conceptual architecture includes one.

## 2. Inner loop: deliver a real design

| Stage | Candidate products / tools | Minimum handoff |
|---|---|---|
| Understand | Human, ChatGPT or approved coding agent | Brief: task, current problem, constraints, acceptance criteria |
| Research | Inspo, Mobbin, Qiaomu UI Learn, public design systems | Reference board: selected source links, transferable patterns, exceptions |
| Explore | Google Stitch, Figma, or local HTML sketches | Distinct alternatives for substantial changes; rationale for selection |
| Contract | Existing project design system; design-direction | Approved scope and design decisions; no replacement of project authority |
| Build | Pi, Codex or approved coding agent | Working UI in an isolated project worktree |
| Render and evaluate | Local Playwright, existing tests and design-system lint, independent reviewer, design-critique / Impeccable | Actual screenshots and states, functional and accessibility checks, prioritized findings |
| Refine | Coding agent, design-refine, human feedback | Targeted changes, matched before/after evidence and unresolved issues |
| Close | Human acceptance and existing project delivery process | Accepted implementation or documented rejection, case record |

Use the smallest subset of tools appropriate for the task. For incremental changes, preserve established design direction; do not force an exploration or redesign. The target project's own design system, component contracts and delivery gates remain authoritative; the external skills and examples supplement them. Check availability, versions, terms and interoperability during the pilot. Do not assume any tool is installed or that an external design tool can faithfully import an existing app.

## 3. Outer loop: improve the workflow itself

After each completed design task:

1. Record observed friction, failures, good decisions, human corrections, rework, handoff quality, tool usage and actual cost/time where available.
2. Identify which layer caused the problem: brief, reference selection, design knowledge, existing project constraints, execution, review or tooling. Do not attribute failure to a skill without evidence that it was loaded and used.
3. Distill a candidate reusable pattern, contextual rule, checklist, example, workflow change or tool integration. Keep project-specific decisions in the project; do not automatically promote them to general rules.
4. Review and validate the candidate against another task, a counterexample or a controlled benchmark. Record the affected skill version and whether it was retained, revised or rejected.
5. Feed verified improvements into the next delivery loop.

The two loops are complementary: delivery creates value and produces learning evidence; research improves delivery capability. A successful project iteration is not by itself causal proof that a skill improved design.

## 4. First pilot: databricks-agent

Use the actual professional analytics application as the first practical proving ground. It is a better initial fit for enterprise design than a greenfield landing page: workflow efficiency, information hierarchy, data fidelity, consistency and state coverage matter alongside visual quality.

Select one bounded, real UI task after inspecting the running product and current project design contract. Candidate areas are an existing conversation experience, an analytics/dashboard interaction, or a configuration workflow. These are proposed task categories, not confirmed defects. A single task is enough for the first end-to-end pilot; choose on evidence and user impact, not aesthetic novelty.

Local preflight:
- Read the project's agent entrypoint, current design authority, owning component contract and development workflow. Follow its workspace isolation and review conventions.
- Capture the baseline in an approved local environment using synthetic or authorized test data. Check actual task states, existing component usage and applicable lint/tests.
- Preserve existing semantics, APIs, authorization behavior, data values, interactions and project design-system constraints. No redesign of the whole application, and no design-system change simply to make a proposed UI pass.
- Use public external reference boards for inspiration. Do not upload corporate code, screenshots, data, prompts containing private context, design assets, credentials or internal URLs to unapproved products. For external ideation, use only public references and independently authored synthetic briefs/fixtures when permitted.
- Implement only after the actual task has been scoped and accepted. Run existing design-system and functional gates in addition to independent visual review. Keep actual project screenshots, code, notes and detailed experiment evidence in the authorized project environment.

Pilot acceptance:
- Primary task and required UI states work at the agreed viewports; data meaning and interaction contracts are unchanged unless an explicit requirement authorizes a change.
- Existing project lint/tests and relevant accessibility checks pass, or a blocker is recorded and resolved before shipping.
- Baseline and candidate are inspected under matched conditions; a human decides whether the result better serves the task. Record preference rationale, trade-offs and remaining issues.
- Record the actual workflow, tool and skill versions, handoff artifacts, elapsed time, review cycles and manual friction where observable.
- Produce at least one reviewable candidate learning record, even if the conclusion is that no reusable rule or automation is justified.

No particular UI change is approved by this note. No application code is modified and no pilot execution has occurred. Generalized lessons may be published to this skills repository only after reviewing confidentiality, ownership and rights; the public repo must not become a mirror of internal project materials.

## 5. Minimal learning record

Use a lightweight Markdown note or structured JSON when helpful:

- Case ID and date; sanitized task class and intended outcome.
- Baseline / intervention / outcome; actual artifacts or approved references; observed versus inferred findings.
- Tool/skill versions and whether each was used; handoff friction and cost.
- Human feedback, decision rationale, remaining defects and regression checks.
- Reusable candidate, applicability, exception/counterexample, validation status and destination (project contract, shared skill, case library, benchmark or no change).

No dedicated database is required. Keep evaluation-only answers and private holdout artifacts out of generator context.

## 6. Progressive productization

| Stage | Operating form | Trigger to advance |
|---|---|---|
| P0 | Human-operated toolchain | Repeatable real delivery loop and useful records |
| P1 | Computer-use assistance and portable skills | Stable tasks and handoffs; authorized host support; evidence of reduced friction |
| P2 | Selective CLI/API/MCP automation | Repeated manual cost or demonstrated quality gap, stable contract, safe integration |
| P3 | Unified case/knowledge storage and retrieval | Proven reuse need across tasks; existing tools insufficient; measurable retrieval benefit |
| P4 | Integrated Design Intelligence System | Multiple validated capabilities and justified integration economics |

These are optional evolutionary steps, not release promises. Reuse a satisfactory existing tool indefinitely if it is more effective than building our own. The long-term architecture may change based on actual practice.

## 7. Relationship to research and benchmarks

The pilot runs alongside, rather than replacing, the existing comparative and retrieval-ablation research plans. First get the operating workflow working with real projects; collect evidence for which controlled experiments are worth running. Do not count a project case or a smoke test as one of the preregistered benchmark runs. Keep research hypotheses and implemented capabilities distinct. Update [PROGRESS.md](PROGRESS.md) as observations become available.
