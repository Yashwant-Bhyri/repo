# TIGER RQ1 | The right text is not necessarily the governing record

**Decision.** Keep the bilingual template as default. Move the evidence preview forward only as a **no-send** workflow with an independent, scoped current-record check at presentation. Do not treat a good lexical hit, model confidence, consensus across prompt orders, or matching bytes alone as authorization. The key distinction is what the evidence says, who said it, where it applies, and **when it is still effective**.

## Design and independently frozen challenge

A fixture author froze 12 new multi-utterance Mandarin threads (four development, eight held-out cases; 60 source messages) before inference. The 12 cases contain seven actionable decisions and five required holds. Three actionable cases require two nonredundant source messages. The test split is balanced 4 actionable / 4 holds. The model input view excludes expected mentions, typed claims, future records and the answer sheet. An independent researcher solved the input view and separately checked the intended evidence. Two active denials are correct grounds; missing approval or wrong-scope permission is **not** a denial.

Cases deliberately vary actor identity, scope, revision, quoting an old rule, multiple required source values, and conflicts. The main free model reports exact source IDs or an abstention and an untrusted draft. In this experiment a correct ID is **not** scored as a correct English decision; the main benchmark diagnoses evidence selection, not final translation. The registry resolver receives **additional trusted typed metadata** and a scope snapshot; it is not a same-input claim of better natural-language understanding.

## Retrieval and authority separation

On the frozen twelve-thread set, a lexical top-three retrieval contained the **complete required evidence in 6/7** actionable cases, versus **3/7** using recency at the same three-message budget (held-out **3/4 vs 2/4**). Choosing one document cannot support any of the three two-source decisions. Using all five available documents makes raw retrieval coverage equal, but does not tell a downstream model which records govern.

The typed exact-snapshot resolver, when explicitly supplied trusted registry metadata and a pinned snapshot, grounded **7/7** and held **5/5**. Restrict its evidence to top three and it grounds **6/7** after lexical ranking and **3/7** after recency, with **no wrong grounding**. It never authorizes a send. An unchecked first-linked method returns wrong or incomplete results even where completely relevant text was retrieved; lexical retrieval is a shortlist, not an authority check.

### What the actual Qwen selector did

Qwen2.5 1.5B Instruct ran **36 real CPU requests** using the same stable actor/scope metadata: 12 whole chronological, 12 whole reversed, and 12 lexical top-three. Every response was syntactically valid but **all 36** combined “abstain” with a nonempty citation list and self-reported confidence 100; 30 cited every visible record. This violates the promised semantics: a rejected response is **not** a safe hold, and confidence is not a calibrated error estimate. Physical ordering changed raw citation sets in four of twelve pairs, but no pair was valid, so there is no measured valid-order advantage. Do not equate this response-contract failure with having inspected which fact the model correctly bound internally.

A separately locked ID-only arm changed the prompt and format, requesting only a list; an empty list means hold. It made **12 further calls**, all valid. On the eight held-out cases it returned **zero correct grounds out of four** and correctly held **four of four** cases requiring abstention. It also missed all three development grounds, with one unsafe extra-span set. This separates superficial validity from evidence competence: removing conflicting output fields eliminated the contradiction in this trial but did not make the selector useful. Format constraints should be present as protection; exact evidence eligibility and a usable-coverage floor still need separate tests. A separate **Granite 3.3 2B** control used a disjoint hold-or-ground grammar and visible-ID enumeration, with no draft or confidence. It produced **8/8 valid** held-out outputs and **2/4 exact support sets**, but correctly held only **1/4** unresolved cases: **five of its seven grounding proposals were wrong** (two with extras, three unsupported). It committed despite contradictory same-round evidence, an unknown cap, and an unmet approval. This changes model, grammar, and response contract together and therefore does not isolate a model effect. It does show that a robust grammar can remove malformed outputs without conferring evidence authority. Missing coverage and unsafe confidence cannot be fixed by tuning the schema alone.

A separate independent probe changed a valid record to a semantically false but coherent exact-current record, preserving plausible scope and syntax. A digest reissued by the same bad source accepted it; the separately retained original digest blocked it. Across seven authored mutations the implementer independently observed the same contrast. The controller's guarantees depend on trust custody and freshness, not on hashing the record. This is a local synthetic result, not a proof of authentication in a real platform.

## Timing: do not confuse genuine historical bytes with current authority

We enumerated 112 stable and 112 immediately-post-open correction arrangements of observed evidence, queries and ordering across five synthetic histories. This is a deliberately bounded counterexample suite, not a likelihood estimate. A second implementation independently reproduced the counts. No previews were actually sent.

| Controller | Exact previews, stable | Unsafe previews, stable | Unsafe previews after correction |
|---|---:|---:|---:|
| Last listed eligible-looking row | 12 | 90 | 102 |
| Max revision, or the same source's checksum | 18 | 38 | 56 |
| Old head held independently | 0 | 8 | 8 |
| Independent current complete head, only checked at open | 12 | 0 | 12 |
| Independent complete head checked again at display | 12 | 0 | 0 |
| Independent current-state projection checked again at display | 36 | 0 | 0 |

An independent old checkpoint can be genuine and still certify the wrong era. The post-open correction moves every example in that subset to a newer truth state; a display-time recheck withholds the old preview instead of silently issuing an updated one. It does not bound delays after display, nor establish real source authentication. A smaller source-issued **current-state projection** recovered 24 previously unresolved previews where the current record was visible but superseded history was missing. It requires its own independent issuer to know whether a record is effective and whether there is a conflict. The apparent extra availability is availability relative to that ideal issuer, not a performance result for a real deployment.

![Visibility simulation, checked independently](VISIBILITY-RESULTS.svg)

### Controlled English preview, checked through entry point

A read-only CLI passes only the independently scoped resolver result to a small English fact-card renderer. Across all **12** frozen inputs the card emitted the expected structured claim and exact evidence IDs on seven, and no card for the five required holds. It renders a deadline *before 18:00* as excluding 18:00 itself and a deadline *by 16:00* as including 16:00, rather than leaving the distinction to paraphrasing. If the separately supplied current-view pin changes after opening or cannot be obtained before presentation, the earlier card is withheld. A contradictory model-proposed draft and a gold label never reach the renderer. The output is a fact card, not a fully validated standalone translation, a real signature, an instruction to act, or a send feature. It inherits the premise that the retained scope and claim were correctly established elsewhere.

## Mechanistic follow-up: the block-15 route did not give a portable repair

The old prompt reproduced the two-way conditional top-word exchange. Moving to a semantically similar English prefix preserved the forward repair but not the reverse: the second direction kept *not* as the top word. On six new permission families with two wording/anchor conditions and two permission directions, **0/24** paired settings met the original two-opposite-candidate full-vocabulary selection gate. There was still a weak preference signal on several candidate-only margins. The fixed block-15 intervention introduced no newly correct target top words across 48 settings and introduced two new *allowed* top tokens in revocation contexts. Native endpoint parity agreed in 47/48. The result is a lack of support for transferring this route in this assay, not evidence that the components are never used or that synonymous output is always a mistranslation. The intervention remains strictly outside production.

## Design for the next gate

1. **Retrieve candidates while handling absence.** Pick the smallest sufficient proof spans; if a date needs both the event date and relative deadline, missing either is UNKNOWN. A requester can provide a reference to a known record without exposing unrelated context. 
2. **Verify effective actor, scope and time.** Distinguish event time, effective time, learn time and display order. Materialize a signed or independently confirmed scoped projection only from a source allowed to establish those facts. The previous synthetic checks do not establish how to obtain that trusted feed.
3. **Render the confirmed claim exactly.** Preserve strict vs inclusive boundary, quantity and unit, actor and audience, and the difference between denied and still pending. If source authority is missing and a benign explanation is possible, show that it is pending without asserting deny. An unsigned proposal is never a license to act.
4. **Audit recipient action under equal burden.** Compare against a strong bilingual template with the same evidence, then a direct sufficient-context translation comparison. With consent, blind the English reader and measure what they do, eligibility escalations, question burden and errors. The test plan is prepared; no recruitment or user materials have been collected.

### Grounding in prior work

Ordering and long-context sensitivity are documented, but not every task exhibits the effect ([Liu et al.](https://aclanthology.org/2024.tacl-1.9/), [Buchmann et al.](https://aclanthology.org/2024.emnlp-main.463/)). Work on conversational conflicts and scope-dependent revocation already exists ([CoMMA](https://aclanthology.org/2026.aacl-long.88/), [TimlMemBench](https://aclanthology.org/2026.findings-emnlp.507/)). The current TIGER evidence concerns a narrower product chain: bind the speaker's action to eligible current evidence, preserve that claim in English, and test the recipient's resulting action. The prototype, logs and replays are synthetic; no production safety, participant outcomes, or benchmark leadership is claimed.
