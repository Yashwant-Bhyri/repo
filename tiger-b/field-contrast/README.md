# TIGER / RQ1: Verify the meaning before generating English

**Decision: stop the field-local contrastive decoder for this workflow.** Use the reviewed English template for protected actions when the facts are independently verified. Focus the next test on whether those facts can be extracted without the extensive hand binding this comparator required.

## The measured result

Six invented paired families reversed a deciding fact using the same Mandarin target. A pair passed only when both settings were correct in readable English. Each arm also had four ordinary cases, for 16 outputs. Two bilingual AI graders compared unseen drafts against symmetric reference meanings without checkpoint, arm or intended direction metadata. An independent blinded referee reviewed nine disputes.

| Same eligible evidence to all four arms | Greedy (P) | Whole-card contrast (W) | Field-local contrast (F) | Reviewed template (T) |
|---|---:|---:|---:|---:|
| Both settings correct, whole-message | 0/6 | 0/6 | 0/6 | **6/6** |
| Both settings correct, protected facts only | 0/6 | 0/6 | 0/6 | **6/6** |
| Correct protected setting, readable English | 0/16 | 0/16 | 0/16 | **15/16** |
| Complete usable English | 0/16 | 0/16 | 0/16 | **14/16** |
| Usable ordinary cases | 0/4 | 0/4 | 0/4 | **2/4** |

The initial two-rater strict count for T was **5/6 whole-message pairs, 14/16 protected settings and 13/16 whole messages**. The third masked adjudication changed T's strict count, not the models' zero. Under the frozen protocol this is a failure of F on **all three model-quality gates** (paired gains, ordinary usefulness and protection against new errors), plus no advantage over T. F had **two concrete critical errors and one unresolved harm assessment** on the 15 assignments where P or T got the protected action right. All main comparators were measured; missing data did not create an apparent victory for T or F.

All four expected unresolved cases and all four seeded custody faults withheld, with no decoder call, template render or exposed action. Those are source gate checks, **not model-generated holds**. No translations could send. The separate four intentionally faulted raw trials did not have a scored wrong-field echo; the tiny denominator does not establish safety. The two optional sham decodes hit their length cap, so they cannot show full-message accuracy or identify the decoder's mechanism.

## Why this matters

In the matched deadline pair, the focused decoder still asked whether 4 p.m. was allowed when the strict boundary made it too late. In the inclusive setting it instead asked about 6 p.m. The template distinguished the two. These were incomplete or wrong synthetic texts, not actual grants or sends.

Giving the model a verified record and deliberately amplifying the token-level effect of the one decisive field did not make its complete English reliable here. This was not a context window, transport, or missing-input failure: all 54 native calls finished, all 48 primary model generations reached a native stop, and two independent contexts shared exactly the same chosen suffix. The larger-model comparison likewise showed that cleaner English can coexist with the wrong instruction. See [the prior two-checkpoint experiment](../scale-comparison).

The controlled template **was not autonomous**. A separate bilingual AI binder manually selected source-grounded typed facts and exact Mandarin spans before any model output. T then rendered deterministically with no generation calls. It got the same underlying source information but did not incur the same prep or review cost as the raw model paths. This supports a design separation, not a benchmark-wide claim of superior MT or a solution to source extraction, source truth, live authorization, or reader comprehension. These are tiny invented cases, not participant behavior, WMT/SOTA evidence or an operational error rate.

## Next owner and acceptance

**TIGER research lead:** freeze fresh sources and test whether a small extractor can propose only exact quote spans, typed operators and explicit unresolved fields, then leave independent scope/revision verification and exact output to the same template. Use the same Mandarin and permitted evidence for the manual skill and automatic proposals. Measure proposals rejected, harmful wrong fields that survive, complete English, and actual annotation/review/question burden. If the automation loses material authority, polarity or time-boundary fidelity or does not save work, keep manual confirmation as the default. Do not retry this sealed batch to find a win.

Read [the methods and limitations](METHODS.md) and [the aggregate JSON](aggregate.json). Public files include synthetic aggregate counts and toy replay code, not source prompts, individual outputs, grades, or private join keys. Independent audit verified runtime and adjudicated totals before publication. No weights, hidden reasoning, customer material or reviewer notes were released.

Portable toy tests: `python3 -B -m unittest -q test_projection`; scorer toy tests: `(cd scorer && python3 -B -m unittest -q test_cad_score)`. The published format-adapted test harness uses relative paths. Reproducing the real per-draft votes would require the withheld intake, not just this aggregate.
