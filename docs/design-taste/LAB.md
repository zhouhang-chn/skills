# Visual Case Library & Benchmark — v0.3 research lab

**Status:** original synthetic teaching cases and runnable evaluation infrastructure; not a validated aesthetic model. No external screenshot or asset is redistributed. The labels are author-proposed judgments, not observed human preferences. These cases are small controlled contrasts, not a representative corpus of great websites.

## Visual Case Library

`cases/cases.json` contains eight paired examples with brief, rule IDs from the v0.2 registry, preferred variant, rationale, and exception. Each pair uses the same fictional content, except deliberate semantic defects. See `gallery/index.html` in the downloadable bundle, or regenerate using:

```sh
python -m pip install playwright
python -m playwright install chromium
python tools/lab.py library /tmp/taste-gallery
```

Use `CHROMIUM_PATH` for a system Chromium. Open `/tmp/taste-gallery/index.html` in a browser. Each pair links to both live HTML variants and shows viewport screenshots; V06 must also be tested interactively because horizontal scrolling cannot be inferred reliably from a static image. The library is an annotated teaching set, not a blind evaluation set. Sources are original synthetic code; external design references may be linked in a future curated set, subject to license and asset checks.

## Comparative benchmark

`benchmarks/tasks.json` instantiates the 12 scenarios from the v0.2 protocol as lightweight single-file HTML mock products (M3 uses original SVG rather than a third-party photo). They are separate from the teaching examples, but share templates and are public. The confirmation split is a **development holdout, not a sealed independent test set**. A future blinded study needs private, independently authored cases and actual product workflows.

```sh
# 36 screening run directories, all arms start from byte-identical inputs per case
python tools/lab.py prepare /tmp/taste-screen --arms A,B,C,D,E,F
# Execute each run independently in your chosen agent host using only its run directory.
# A: no skill; B: Anthropic; C: Impeccable; D: Hallmark; E: Taste Skill; F: our v0.2.
# Pin upstream refs, same model/version/effort, tool permissions, time and token budget.
# Supply only BRIEF.md, index.html and the assigned skill; never expose case labels or other runs.
# After agent execution, copy run-template.json to each run dir as run.json and fill actual telemetry.
# status=completed; skill_ref='none' for A; model/host/version/skill ref required.
python tools/lab.py capture /tmp/taste-screen
python tools/lab.py blind /tmp/taste-screen --seed 42
# Reviewers receive ONLY blind/ (not private-key.json, run metadata or source).
# Fill reviewer, task_preference, visual_preference, reason for each pair.
# Choices: left/right/tie/unverified. Concatenate distinct reviewers' JSON ballots into one file.
python tools/lab.py score /tmp/taste-screen --ballot votes.json
```

Confirmation: prepare six confirmation tasks for A, selected eligible competitor and F in **three separate output directories**, each with an independent repeat. `--compare A:F,B:F` (replace B with the selected arm) creates direct matched comparisons. 36 + 54 = 90 planned agent runs. `prepare` refuses overwriting existing run directories. Upstream skills and model calls are not bundled; there is no automatic host adapter. Record unsuccessful, unsupported and missing runs explicitly in the study log; do not score them as wins. For incomplete comparisons create a documented eligible subset rather than fabricating `completed` status.

## Measures and controls

- Separate functionality/integrity/accessibility floors from aesthetic preference. The code captures screenshots, root horizontal overflow, JS errors, narrow interaction proxies and data text presence; data surfaces also capture desktop. These checks are deliberately narrow; manual keyboard/accessibility, exact data/source mapping, task success and interaction testing are still required. The fixture actions simulate frontend flows, not real services. The tool loads self-contained HTML into a browser and blocks network requests; use isolated workspaces and a disposable runtime when capturing untrusted generated code.
- Two independent preference questions (task fit, aesthetics); ties and unverified permitted. Report matched-case counts, rater agreement, cost, coverage and uncertainty. At least three human reviewers recommended. Do not use a model's self-critique as human preference. Randomized side and row order plus private mapping prevent direct arm labeling; `--smoke` ballots are explicitly blocked from comparative scoring. Aggregation is descriptive vote counts, not statistically independent trial estimates.
- Record real model/version, skill commit, prompt, execution environment, font/browser versions, tokens, elapsed time and costs; freeze protocol before confirmation. No claim of full WCAG compliance or complete design quality based on these proxies.
- The proposed skill must clear applicable floors; only then compare blinded task/visual preference versus baseline and best eligible competitor. This lab does not yet calculate inferential intervals or enforce equal budgets; do that in the study analysis.

## Validation on 2026-12-02

Chromium 144.0.7559.96: 16/16 authored visual fixtures rendered, V06-A intentionally overflowed while V06-B did not. 24/24 starter instances (12 tasks × 2 placeholder arms, A/F) rendered without page errors; 20 action checks and 4 data text checks passed; expected D1/D2 mobile overflow occurred in all four affected starters, desktop did not overflow. All 24 were unchanged, so none counts as agent output. Both smoke blind sets generated. Three protocol unit tests passed. See `benchmarks/*results.json`, `*smoke.json` and `unit-test-results.txt`. Comparative model runs and human ratings: **0**.

## Next

Add rights-cleared real-world case references, multiple genuinely good alternatives rather than obvious defects, complex multi-state products, independently authored sealed evaluation cases, a coding-agent adapter, and a human review study. Do not use the public teaching cases as evidence that the skill improves taste.
