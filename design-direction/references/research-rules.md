# Normalized rule registry

Original synthesis; full links in rules.json. Scope and strength govern use. Floor = applicable non-negotiable requirement; contract = explicit project/brief obligation; default = normal but contextual practice; heuristic = investigate, not an automatic fault; judgment = evidence-based qualitative review.

- **C01** [default; all] Ground the look in the product, audience and primary task. Verify: Read brief and identify first task; state rationale. Sources: A, IN, O, P.
- **C02** [default; new identity] Explore genuinely different directions before committing. Verify: Compare two or more compositions; do not force variants for minor edits. Sources: O, IN.
- **C03** [contract; existing product] Reuse actual tokens and components; preserve authorized brand. Verify: Check component imports and token diff; obtain approval for identity changes. Sources: OS, G.
- **C04** [floor; all] Do not fabricate facts, testimonials or business metrics; label synthetic data. Verify: Compare content to supplied sources. Sources: O, IN, T.
- **C05** [default; all] Use structure and copy to communicate real meaning. Verify: Remove unsupported labels, decoration and redundant introductions. Sources: A, O.
- **C06** [judgment; all] Make focal order match the user task. Verify: Identify first three focal points; compare with task hierarchy. Sources: A, I, O.
- **C07** [judgment; all] Use spacing and alignment to communicate grouping. Verify: Inspect group boundaries and rhythm at target width. Sources: O, U.
- **C08** [default; all] Use containers only when they support grouping, interaction or comparison. Verify: Explain each visual boundary; simplify nested panels when unnecessary. Sources: A, O, H.
- **C09** [default; reading or marketing] Choose deliberate type scale and manageable line lengths. Verify: Inspect long prose at target width; Latin defaults do not apply mechanically to CJK. Sources: A, H.
- **C10** [default; all] Limit type families and assign each a role. Verify: Inspect actual fonts and roles; honor existing brand. Sources: A, O, H.
- **C11** [default; all] Make palette intentional and preserve semantic color roles. Verify: Inspect foreground/background pairings and accent purpose. Sources: O, IN, G.
- **C12** [heuristic; new identity] Investigate formulaic gradients, glowing ornaments and stock palettes. Verify: Treat as suspicion; accept when brief or brand establishes a purpose. Sources: H, A, IN.
- **C13** [floor; web text] Meet applicable WCAG AA contrast for text. Verify: Measure applicable text/background pairs; gradients and images need manual review. Sources: W, V, G.
- **C14** [floor; interactive] Make controls accessible by name and keyboard. Verify: Inspect accessibility tree, tab order, visible focus, activation. Sources: V, W.
- **C15** [floor; status] Do not communicate critical state exclusively with color. Verify: Verify text/icon accessible meaning independent of color. Sources: V, W.
- **C16** [floor; responsive web] Do not lose content or actions through unintended overflow. Verify: Render agreed widths; exempt legitimate locally scrollable content. Sources: T, OD, V.
- **C17** [default; interactive] Cover empty, loading, failure and dense states. Verify: Exercise actual state transitions; preserve layout stability. Sources: V, OD.
- **C18** [default; interactive] Use motion to convey causality, avoid gratuitous movement. Verify: Check trigger and effect, reduced-motion setting and interaction responsiveness. Sources: A, E, OD.
- **C19** [heuristic; interactive] Prefer subtle interruptible feedback and anchored transitions. Verify: Inspect motion behavior; allow intentional exceptions. Sources: E.
- **C20** [heuristic; interactive] Avoid broad transition properties and excessive latency. Verify: Inspect CSS and measure interaction; duration depends on component. Sources: E, U.
- **C21** [judgment; operate] Optimize scanability, predictability and work throughput. Verify: Walk primary workflow, compare dense and sparse cases. Sources: IO, I.
- **C22** [judgment; marketing] Lead with a specific product proposition and credible proof. Verify: Review first screen and main conversion path; no generic claims. Sources: A, T, IN.
- **C23** [floor; data] Preserve data meaning, units, status and provenance. Verify: Compare visual values with source; label stale or sample data. Sources: OD, O.
- **C24** [default; data] Make charts and tables fit actual labels, numbers and viewport. Verify: Test long labels and narrow views; use local scroll if needed. Sources: OD, V.
- **C25** [default; mobile] Adapt to platform conventions and input modality. Verify: Verify real touch, keyboard, safe area where relevant. Sources: P, V.
- **C26** [contract; revision] Preserve scope and existing unrelated decisions. Verify: Compare changed files and before/after screenshots. Sources: O, OS.
- **C27** [default; all] Collect render evidence at reproducible states and widths. Verify: Record route, fixture, viewport, theme; mark unverified if unavailable. Sources: T, H, I.
- **C28** [default; all] Separate deterministic lint from contextual critique. Verify: Track findings with evidence, severity and repair; do not score unknowns. Sources: I, H.
- **C29** [default; all] Record reasoned exceptions to heuristic rules. Verify: Store rule ID, evidence, scope and reason; never waive accessibility floors. Sources: H, T.
- **C30** [default; all] Retrieve design guidance by outcome and domain before stack. Verify: Validate relevance; use narrower query or mark no match. Sources: P.
- **C31** [contract; existing product] Persist explicit project decisions in a design contract. Verify: Compare token changes; document rationale; no invented token taxonomy. Sources: G, OS.
- **C32** [judgment; all] Review design independently from its generator when possible. Verify: Blind evaluation and task-based review; report disagreement. Sources: I, H.