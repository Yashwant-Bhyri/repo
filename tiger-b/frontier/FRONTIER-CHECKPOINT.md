# TIGER frontier checkpoint / Rollback, contrast and the next proof

**Decision:** do not make contextual rewriting the default. Start with a human-controlled preview and a narrow, auditable **hold** on protected facts, then test when a private question is worth asking. The breakthrough to pursue is **reliably distinguishing “we need this answer” from “we just have two stylistic rewrites.”** No current result establishes state of the art or a real-user lift.

## 1. We changed the experiment, not just the prompt
The previous test used one generic, usually shorter placebo. The new cohort uses **four genuinely new source families** (eight constructed settings), **two distinct neutral prefixes per family**, and each setting’s opposite relevant context as a swap. A bilingual-capable independent AI advisor found semantic/register and visible-cue concerns in the proposal before any generation; the freeze preserves both pre-output revisions. The v1 actual tokenizer screen found four Qwen length mismatches on G01; v2 shortened the relevant context and rechecked both tokenizers. Final B/P prefixes were within three counted Unicode characters and passed the specified two-engine tokenizer screen. Length is not semantic equivalence, and G02 assent/G03 tone remain open to interpretation. The two independent **human** cue reviews required for a confirmatory freeze did not occur. This is exploratory.

Both exact pinned CPU engines generated **40 fresh canonical responses (20 each)** with no transport or format failures. This yields **80 assigned analysis slots**, including **16 exact oppositely donated B outputs** (S, reused without another generation request). Both AI raters saw source, reference, output and constraints but not treatment/engine; one had previously contributed advisory input on the draft anchors. They agreed on alignment in **51/62** deduplicated output-setting items, and on critical status in **58/62** (with the stated rule that a material unsupported addition counts as critical). These are not human reader observations.

| What changed | Qwen2.5 1.5B Q4 | Granite 3.3 2B Q4 |
|---|---:|---:|
| Relevant B+ vs B−, any wording change | 2/4 families | 4/4 families |
| Neutral P1 vs P2, any wording change | 1/4 families | 3/4 families |
| Strict per-setting exact A / P1 / P2 / B / swapped S | 1 / 1 / 1 / 1 / 1 of 8 | 2 / 1 / 0 / 2 / 0 of 8 |
| Strict joint success, relevant B | 0/4 | 0/4 |
| B−A and B−both placebos on joint recovery | All four tie on zero | All four tie on zero |

Strict is agreement on recipient-visible act/stance/content with no critical flag; when one side of a family is definitely not fully preserved, the family cannot be jointly successful. Unknown and matched strict counts for every arm are in the JSON. Do not equate exact wording change with recovered intent. Granite changed wording in all relevant flips, but it changed in three of four **neutral-prefix** comparisons too. Natural context did not create an agreed family win, even with closer placebo lengths. And no claim about S is causal: assignment swaps an already generated output onto a different intended reading, it is not an extra model sample. A limited per-setting B−average-P difference on Granite (+1.5 strict settings) does not survive the stronger B−A or joint checks.

## 2. A stronger reason to separate critical facts
In the original sealed 28-setting data, even an impossible **hindsight selector** that knows which A, B and C draft both AI raters preferred found only **16/28 strict candidates per model**. With only A/B, both are 14/28. Most importantly, all A/B/C candidates for the Tuesday deadline remained critically flagged for both models. Selecting softer or more confident prose could not repair this observed case; you need factual protection or a new candidate checked against explicit fields. This is a feasibility ceiling on the recorded drafts only, not a bound for newer models.

## 3. Robust extension actually implemented
A no-send policy now routes on **declared** stakes, materially different actions, author/reviewer fact confirmations, and context display approval:

- Plain routine or style-only disagreement stays quiet. If preserving ambiguity is safe, do not ask.
- A consequential, actionable fork can issue **one** sender-private question; “keep original,” skip, and stale/cancel are valid closed states. High-risk cases with no credible alternatives hold, even if a model sounds confident.
- Protect an explicit fact group with distinct author/reviewer attestations tied to source and selected draft. A required hard fact, including a negative scope like excluded Wednesday, cannot simply be left out. Unknown scope that nobody selected is still outside this prototype’s knowledge.
- A locked process-local session owner rejects cross-session and stale responses and commits at most one answer. A non-author tested ten sessions with sixteen concurrent conflicting attempts each; exactly one answer won per session. The underlying draft is never marked semantically certified or automatically sent. Production still requires authenticated, durable atomic state and reviewed context provenance. Text-overlap checks are not semantic privacy or proof of non-disclosure.

**Declared fixture comparison:** same hard floor and one-question cap, **1 selective / 3 ask-when-choices-exist / 0 never-ask** on **10 declared situations**. This tests that the routing implements its stated behavior, not that it saves two real interruptions or that people understand the drafts. Independent **19/19** tests and the baseline comparison replayed byte-for-byte.

## 4. What would count as state of the art here
The [research deep dive](FRONTIER-RESEARCH.md) separates ambiguity, context selectivity, critical facts, dissemination, revision, and human burden. The benchmark protocol requires same-backbone comparisons, glossary/templates and native strongest alternatives, matched interruption budget, independent sender intention, one blinded recipient exposure per family, chronological and cross-community holdouts, traceable split/auditing and blocked repeated fact prompts. It sets explicit proposed improvement and noninferiority margins, not claimed field outcomes.

Next engineering gate: **shadow mode**, routing recommendations logged without prompting or sending. Independently validate the signal that two candidate readings would result in different downstream behavior. Use matched facts and held-out examples with missing, misleading and contradictory context. Only enter the consented stage when privacy/critical-error guardrails and no-repeat/revision rules hold. Stop or use the simpler native/template flow if readers don’t improve at an acceptable interruption budget. If the honest question is “what is the point of asking?” and the data cannot answer, report the null.

The polished stage deck is intentionally separate from this research audit. It reports the sealed previous checkpoint, not unreviewed new results.
