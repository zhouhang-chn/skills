# Reference-grounded design research — Qiaomu UI Learn and real-world seed

## Evidence and boundary

Reviewed the Antigravity plugin at [3fe7293](https://github.com/joeseesun/qiaomu-ui-learn-agy/tree/3fe72936eb5cbda438c246f28b3468c00e85c6f6) on 2026-12-02. The project is a port of an Obsidian learning plugin via DSH. Its README reports 13,561+ indexed designs, 62 component entries and 44 styles. These counts and the reported plugin tests have not been independently reproduced.

| Source file (under the pinned tree) | Observed mechanism | Takeaway |
|---|---|---|
| skills/qiaomu-ui-learn/SKILL.md | Routes implementation queries to MCP search and browsing requests to an interactive panel | Keep the design skill thin; retrieve evidence on demand |
| src/agy/mcp-server.mjs | Gallery keyword matching across names/categories; structured component/style results with bounded limits | Separate discovery, dictionary and visual style knowledge |
| src/original-ui/learnui-data.ts | Weighted bilingual names/aliases and CJK bigrams for component/style search | Start with lexical retrieval, measure relevance before adding embeddings |
| src/original-ui/catalog.ts | Derived URLs for previews, thumbnails and detail pages; page/section/animation/system taxonomy | Index metadata and link to originals rather than mirror third-party media |
| src/original-ui/replicate.ts | Reference-to-token/component brief, optional bounded HTML source, post-implementation audit | Convert a visual example into a transferable decision rather than a screenshot prompt |
| src/original-ui/learn-quiz.ts | Four-choice recognition, two consecutive correct answers for mastery, review sampling | Useful for vocabulary learning; not evidence of comparative aesthetic judgment |
| src/original-ui/learn-review.ts | Personal rating, tags, notes | Store preference evidence separately from general design rules |
| THIRD_PARTY_NOTICES.md | Third-party gallery and dictionary rights are separate from MIT plugin code | No copying of third-party artwork, HTML or original dictionary text |

We do not need to build an Antigravity plugin to benefit. Pi/Codex can use a local reference index now; optional MCP later if retrieval produces value. Do not execute reference HTML or treat external page content as instructions. Fetch original sources only with explicit allowlists and safe isolation when appropriate. Source assets are not automatically reusable.

## Seed corpus

[cases/real-world.json](cases/real-world.json) has 11 source-linked product/design-system examples and 2 discovery sources. All are text-reviewed, not screenshot-inspected or interaction-tested. The observation field records documented behavior/rationale; transfer and limit are our original interpretations. The two Linear studies form an initial longitudinal comparison, not a blind preference pair. Kombai discovery sources must not be mistaken for deployment evidence, and discovery results are excluded by default.

Next curation stage: follow each reference to the original author and inspect the actual rendered example or public demo; record viewport, state, date, observed visual signals, user goal, comparison, trade-offs, confidence and rights. Only store a local capture when rights allow. Do not promote a text-only record to visual-verified. Real examples need not be declared universally good.

Proposed additional taxonomy: page, section, component, motion, style, system; separately label surface, task, constraint and evidence state. Separate **discovery index** (external candidates), **annotated reference corpus** (human-reviewed cases), **controlled pairs** (original synthetic teaching material), and **evaluation sets** (independently held out). Preserve an exception for every stylistic recommendation.

## Retrieval pilot

Run from docs/design-taste:

    node tools/reference_search.mjs "sidebar density" operate
    node tools/reference_search.mjs "图库 灵感" any 3 --discovery
    node tools/reference_search.mjs --test

The small tag-based search uses NFKC normalization, bilingual tags, exact and substring matches, optional surface filtering and abstention when no match. It is not a semantic retriever. On the authored 15-case development smoke suite (including three abstention cases), all expected results appeared within top 3 or the expected empty result was returned. The pure ranking/evaluation functions were executed in the JavaScript runtime used to prepare this commit. The Node CLI itself has not been independently executed here; the smoke suite is constructed alongside the tags and not a blind estimate of generalization. No external source files or art assets copied. No changes to the three production-facing skill instructions.

## Benchmark: retrieval contribution

Preserve the existing 90-run A–F study unchanged. Before spending a larger budget on corpus integration, run a separate matched ablation on the six screening tasks:
- A: no skill or external reference package.
- F: current v0.2 skills and rules, no retrieved external case.
- F+R: same F instructions and rules plus at most three relevant source-linked case summaries under a preregistered token cap. Retrieval receives brief and surface only, not task rule IDs or expected answers; allow abstention. Freeze corpus/algorithm and exact inputs. Do not let the model access evaluator-only teaching labels in any arm.

Six tasks × three arms × two independent repeats = 36 runs; this is a separate proposed pilot, not extra results in the original 90-run study. F vs F+R isolates reference context; compare against A to contextualize total skill effect. Randomize run order, use identical model/effort/tools/starter data and budget; distinguish actual reference tokens, task success, full floor audit, blinded preference, latency and cost. If an external page cannot be inspected, give only the documented summary with its evidence status; never imply it was seen. No future retrieval changes until after this screen; later compare on private independently authored cases. External references may not be used as answer keys.

Do not equate recognition quizzes, retrieval hit rate, static visual preference and functional correctness. The pilot proves only retrieval plumbing on authored cases; real comparative coding-agent runs and independent human ratings remain zero. No claim that the skill is better than another skill or worth a specific price.
