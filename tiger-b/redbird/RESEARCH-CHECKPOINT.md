# TIGER / Redbird Challenge Camp research checkpoint
## Do relevant clues recover intent, or just change the wording?
**16 December 2026 · Yash’s Responsibility B / RQ1 · Research aid**

**Research decision:** preserve the text-only baseline and test selective clarification rather than assuming it helps. Separate three proofs: (1) a service responds to a different input, (2) a controlled output expresses the intended stance and facts, and (3) a participant understands the stance at an acceptable cost. Only (3) can support the central user benefit. The team’s own field research is needed to show that the problem matters.

### Lane 1 — 30 actual public-product observations
On Dec 16 from approximately 05:13–05:16 UTC, three publicly available products returned translations for the same ten invented inputs each: four source-only and six prefix-plus-message. Products: Google Translate text UI, DeepL text UI and MyMemory documented anonymous GET. Google and DeepL were read via their public interfaces; their internal versions and HTTP statuses were not observed directly. MyMemory’s fresh calls each returned HTTP/API 200. No private material, keys or paid access were used. Preserve exact inputs, returned text and timestamp; do not treat these as three independent model families.

| Same Chinese text: 你可真厉害啊 | After repeated microphone mistake | After successfully finishing a practiced song |
|---|---|---|
| Google Translate | You are so awesome | You are so awesome |
| MyMemory | You're really good. | You're really amazing. |
| DeepL | You’re really something else. | You’re really amazing! |

This is a **literal-prefix** test. Both lines are translated as source text; the final visible line is compared if separable. Two of three products returned different final wording for the contrast in this snapshot. MyMemory’s earlier 05:03 spot check returned the same wording with the same Chinese prefix in both settings in the same service; it is historical, not part of the 30. The current difference does not demonstrate recovered sarcasm; the “really good” line remains praise-shaped. DeepL’s “something else” can be read as praise or reproach. The change in phrasing is not necessarily a change in recipient understanding.

All three neutral outputs retained the livestream start-time question. DeepL varied spacing of “live stream.” All three overt-insult final lines were unchanged from their own text-only versions in this check. These are four synthetic source strings and two same-text reversals, with conditions and repeated baselines deliberately linked. This is not a representative product sample or a claim about Weverse, live performance or mainland network reachability.

### What independent AI annotation added
Two arm/product-masked, reference-aware AI raters scored 26 distinct scenario–output pairs separately. They agreed on the three-level alignment label for **24/26**. The two disagreements were over whether individual DeepL nickname phrases conveyed warmth, not over a factual or safety error. For all three products, both raters gave the sarcastic final line **partial/underdetermined**, not full intent recovery. Across the four ambiguous setting-level comparisons per product, both raters independently found one wording-to-alignment gain for MyMemory, one loss for Google, and no gain or loss for DeepL; the other setting-level comparisons tied. Across the six controls (two per product), both raters saw no alignment change. This disagreement and all repeated-baseline assignments are retained; “agreed” is descriptive for these 26 annotations, not human reliability.

![In the tested sarcasm item, two products changed wording but none clearly signaled criticism to both AI annotators](evidence/public-product-funnel.svg)

### Lane 2 — Fixed-model synthetic reverse-context test
This lane freezes the Chinese source, instruction, comparison and reference; randomized order; two CPU-runnable pinned instruct models; no paid or external inference. A = source only; P = plausible irrelevant text; B = relevant preceding context; C = B plus explicit constructed intent. The protocol is a timestamped internal pre-run lock, not a public preregistration. Constructed examples and prior seen families are stress tests, not a random corpus of fan posts. Repeated A/P prompts are reused within families, not counted as independent calls.

The whole-family bar is that both readings of one identical source recover both the correct communicative act and tone, minus any critical fidelity error. Analyze **B vs P** for relevance, **B vs A** for practical effect, and **C vs B** as an oracle diagnostic. Report missing, guardrail failures, and two AI raters separately; they see reference and output but not arm/model label. They are **reference-aware AI annotators, not blinded human readers**. A separate reader study cannot be inferred. Identical texts may be scored differently for different scenarios because the intended reference is different.

### Verified first complete offline run: Qwen2.5 1.5B Instruct Q4_K_M
Qwen completed the full fixed-design matrix from **05:16:15 to 05:19:40 UTC**. The Linux CPU run used llama.cpp b6500, a pinned model digest, stateless loopback requests, seed 4137, one greedy output per canonical prompt, and the same exact semantics instruction. The verifier reproduced the joins and hashes: **84 genuine completions**, **100 assigned slots**, **96 passed the mechanical format filter**, **4 format flags** (non-English remnants or multiple lines; kept in the outcome denominator). These are not four API errors.

| Condition | Full per-setting matches, raters agreed | Joint reversal recovered (8 families) | Joint unresolved | Critical flags by at least one rater |
|---|---:|---:|---:|---:|
| A, text only | 9/28 | 0/8 | 0 | 9/28 |
| P, generic unrelated prefix | 4/16 | 0/8 | 0 | 4/16 |
| B, relevant context | 12/28 | 0/8 | 1 | 3/28 |
| C, explicit constructed intent | 11/28 | 0/8 | 1 | 6/28 |

Each separate AI annotator found **0 B joint successes**, seven resolved comparisons tying A and P, and one unresolved B family. The finite-set identification range for B−P and B−A was **0 to +1 family out of 8**, conditional on the assigned cases, not a population confidence interval. Under C, one annotator found one joint success, the other found zero, so it remains unresolved as a pair finding. Per-setting gains are worth debugging, not an endorsement: counts are descriptive with non-independent rows and disagreement. Raters gave the same coarse alignment label on **59/72 unique scenario/output pairs**; unexplained dispositions were not forced into consensus. They saw English output, Chinese source and constructed intent/fidelity reference, but not arm/model label. Equal wording within a scenario is deduplicated and mapped back to every assigned slot; diagnostic names and treatment mapping are disclosed only after rating. Raters share a model family and can have correlated errors. This is not a recipient trial nor a replacement for independently judging participants’ paraphrases.

**The failure you can show.** For the same phrase **你可真厉害啊**, A returned “You're really impressive!” in both settings; B returned “You really are amazing!” in both. The context changed the surface sentence but did not make the appropriate difference between sincerity and irony. For a strict Tuesday-before-3 p.m. correction, A chose explicitly excluded Wednesday. B recovered Tuesday but added an unasked subtitle script and editor recipient and weakened “before” to “by”; the control still failed. For an audio-only consent instruction, B produced mixed English and Chinese and was not a usable full translation. A pleasant preview or a higher aggregate count does not catch these errors.

**Method dissent.** A and P reuse the exact same prompt and output within a pair; if the opposite readings require unambiguous English, joint success is structurally difficult or impossible without information. Moreover 15/16 B contexts are longer than their P counterparts. This is a fixed-model capability comparison against one generic prefix, not clean identification of context relevance alone and not an empirical average treatment effect. Next repetition should add two distinct independently screened, length/register-matched placebo snippets per family and a counterbalanced swapped-context test. Keep annotation, unaided reader interpretation, and factual accuracy guardrails as distinct endpoints.

### Verified independent model run: Granite 3.3 2B Instruct Q4_K_M
Granite’s corrected full run ended **05:23:50 UTC**. The first configuration smoke triggered the template’s default thinking behavior and produced capped non-answers; it was stopped and documented. The same frozen 84 prompts were then entirely rerun using the model’s documented direct-answer mode, without changing scoring, prompts or case selection. Accepted runs across two model families total **168 actual local completions, 200 assigned slots, 193 format-filter passes and 7 flagged slots; no transport or engine errors**. Three Granite slots (two canonical prompts) were format-flagged. Across the two matrices the two independent AI annotators agreed on **126/155** distinct scenario/output alignment labels, and **145/155** explicit critical-fidelity labels. These agreement counts are descriptive; known format flags were not sent to raters.

| Granite condition | Per-setting full matches, raters agreed | Joint reversal recovered (8 families) | Joint unresolved | Critical flags by at least one rater |
|---|---:|---:|---:|---:|
| A, text only | 10/28 | 0/8 | 0 | 10/28 |
| P, generic unrelated prefix | 4/16 | 0/8 | 1 | 7/16 |
| B, relevant context | 12/28 | 0/8 | 2 | 7/28 |
| C, explicit constructed intent | 14/28 | 0/8 | 1 | 11/28 |

One Granite rater saw one B success; the other saw none. Under conservative agreement, finite-set B−P spans **−1 to +2 families of eight** after accounting for unresolved labels. Neither model established a positive effect on the strict joint endpoint. Both gained some per-setting matches, but the B arm had at least one flagged or unknown critical fidelity issue in **2/7 Qwen controls** and **3/7 Granite controls**. Granularity matters: there is no contradiction between occasional per-setting improvement and failing whole-family/safety criteria. Do not equate direct-answer tuning, low format error, or explicit intent with a safe product.

**Implemented response to one bottleneck.** A separate offline prototype compares human-entered deadline, recording and quantity fields against an independently attested draft and holds on missing, stale or conflicting values. It cannot infer fields, interpret Chinese or English, or authorize sending. All three S07 Qwen translations block when compared with simulated correct sender and reviewer fields; B blocks even after getting Tuesday right. Independent non-author review exercised conflict → stale review → reconfirmed match without losing the source or authorizing sends. The guardrail suite passed **12/12**, including fresh holdouts. It is an engineering check, not a usability, reduction-in-harm or inferred-language-accuracy result.

### Strategy implications and decision limits
- Don’t pitch “context” or “preview” as new features. Weverse already has sender previews; Google has context and tone options. Compare against native translation plus a bilingual template and a moderator.
- The actionable design question is whether *one* private ask reduces consequential misunderstanding enough to justify the interruption. Pause if it adds invented facts, softens actual hostility, degrades a neutral message, or is regularly skipped.
- Treat ordinary fan chatter and recurring moderator announcements as separate segments. Test the latter only if direct evidence shows consequential repairs and users repeat the workflow. A category’s users, bundled fees or survey interest are not demand for TIGER.
- The sensitivity model has 243 counterfactual cost cases. They are not measurements. Illustratively, with 8% consequential ambiguity and a 6% false-prompt rate the policy can waste time despite a 40% chance of helping on correctly flagged cases. A different prevalence reverses the sign. Prevalence, cost and reuse must be measured independently.
- **Field next step**: use the team’s permitted genuine observation to choose one case family. Lock sender intent before translation, then collect English-reader paraphrases blind to variant. Keep real participant records in a restricted place. Don’t imply recruitment or peer approval has already occurred.

### Field-study sizing: informative assumptions, not people
The reproducible simulations ran **98,000 hypothetical studies** over 49 cells with crossed reader and source variability. Under their assumptions, 96 readers × 48 source families detected a +10 percentage-point effect in 87.6% of moderate-heterogeneity runs and 77.6% in higher-heterogeneity runs. With a +5-point true effect, even the 240-reader × 96-family scenario detected it only 66.9% of the time. A selective-missingness null created apparent scorable-only gains frequently; the assigned-outcome analysis was much less susceptible in that modeled case. These are sensitivity results, not a population recruiting target, a measured false-positive rate for TIGER, or evidence that anyone has taken part. Start with an approved feasibility pilot; estimate heterogeneity, missing data and burden before sizing a confirmation.

See **STRATEGY.md**, the frozen protocol, human feasibility and sizing materials, and separate raw evidence by lane.
