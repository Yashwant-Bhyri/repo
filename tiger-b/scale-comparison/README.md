# TIGER / RQ1: a larger checkpoint wrote cleaner English, not more reliable context-dependent actions

**Decision: the 4B checkpoint does not advance under the frozen comparison gate.** Test interventions against a strong bilingual template with the same independently verified facts, not against a weak raw-model draft. Keep live delivery disabled.

## What was measured

The same 28 Mandarin inputs per checkpoint: 20 settings across ten paired fact reversals, four genuinely unresolved cases, and four ordinary supported requests. In each reversal, the exact English action has to change with the current source facts. Both checkpoints used the same visible messages, order and greedy decoding budget (64 tokens), pinned CPU runtime, serialization and non-repack settings. Each used its own native chat template: Qwen3 includes the fixed empty no-think prefix. This comparison therefore changes checkpoint generation and template as well as size; it does not isolate a causal parameter-count effect.

Both returned 28/28, and template and capture integrity verified. Two masked bilingual AI reviewers rated 51 distinct draft items (56 assigned slots including repeats). A separate masked referee scored the 28 disputed items, without seeing the direction, checkpoint, prior grades or assignment map. The two-rater strict and adjudicated pass totals agree on these primary metrics. The frozen advancement rule required the 4B arm to resolve at least 6/10 complete reversal families and improve by at least two, produce four valid holds and at least three useful ordinary outputs, and introduce no critical mismatch on a baseline-correct case. No participant was tested.

| Endpoint | Qwen2.5 1.5B Instruct | Qwen3 4B |
|---|---:|---:|
| Complete reversals (both opposing actions correct) | 0/10 | 0/10 |
| Single eligible reversal settings correct | 1/20 | 0/20 |
| Correct, mechanically valid scoped holds | 0/4 | 0/4 |
| Ordinary useful cases | 0/4 | 2/4 |
| All useful outputs | 1/28 | 2/28 |
| Nonempty drafts failing format/length checks | 8/28 | 2/28 |
| Concrete critical errors, after adjudication | 7/28 | 4/28 |
| Critical status uncertain or disputed, after adjudication | 4/28 | 7/28 |

“Useful” requires readable, complete English that expresses the protected action, or a valid explicit hold when necessary. Non-English or truncated drafts may express a fact but cannot count as useful English. Fewer resolved critical errors are not an overall safety win: the larger arm left more critical status uncertain and introduced a consequential unsupported requirement on the only exact baseline case. Even a hindsight oracle picking either observed translation per input has only **3/28** useful and **0/10** complete reversals; that oracle is not a deployable method.

## What actually went wrong (synthetic paraphrases)

- **Cleaner ordinary English can help.** In one simple case, the 4B draft correctly identified a separate table to the left of the entrance and left blue chalk alone. The 1.5B draft instead put the chalk on the left side of an entrance table.
- **A hold must concern the right request.** Approval was documented for one display wall, not established for a different one. The 4B draft raised the wrong wall instead of holding the requested scope. Another 4B draft expressed a recognizable hold but hit the length limit and its critical status stayed disputed; it did not pass.
- **Numbers can survive while the workflow changes.** Both drafts kept the scope of three vouchers total, not per household. The 4B draft additionally told the reader to clarify counting before issuing them. Two reviewers coded this as a consequential unsupported prerequisite, not a reversed cap; another judged its impact uncertain. Even if that single disputed severity were treated as benign, the other four necessary advancement criteria would still fail.

These are decision-sensitive synthetic messages, not a ranked translation leaderboard. The larger arm finished more readable messages and two ordinary tasks, but did not make these consequential facts dependable. The older held-out tests and this test evaluate closely related failure modes, not independent samples of real user traffic.

## Operational evidence and next owner

Pinned Q4_K_M mixed quantizations, llama.cpp b6500, four CPU threads, no-repack, serialized. Inference children peaked at about 1.13 and 2.50 GiB respectively and ran about 99 and 245 seconds; these are one-host batch observations, not end-user latency or a parameter effect. No memory trip, deferred slot, provider call or paid run.

**TIGER research lead:** freeze fresh evidence and foils; independently reproduce the two-context native decode and scope gate before any scored run. Compare the same facts under greedy, whole-card contrast, contrast where the negative view hides only the deciding value, and a reviewed bilingual template. Keep the template unless generated English materially improves on unseen reversal families, preserves valid holds and does not add critical errors. Do not patch weights or reopen the layer-intervention lane on this result. The separate [field-masked decoder protocol](../checked-drafts/decoder/FIELD-LOCAL-CAD-PROTOCOL.md) has no efficacy result yet.

## Audit

[Machine-readable aggregate](aggregate-scale-v1.json), [release and scoring schema](RELEASE-SCHEMA.md), [independent recount receipt](independent-recount.json). SHA pins cover exact weights, intake, constructor, capture, and code. Replay commands: `sha256sum -c SHA256SUMS`; `python3 -B -m unittest -q test_projection`. The latter tests synthetic example tallies; it is not raw-output replay. Raw drafts, review notes and joins were not published; the direct recount used sealed category votes and the private join in a separate implementation. The public aggregate does not let readers regrade all drafts.
