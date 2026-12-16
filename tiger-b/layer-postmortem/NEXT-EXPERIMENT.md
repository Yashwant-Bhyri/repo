# The next experiment to make a product decision

**Question.** Does a versioned evidence lane improve what English readers *do*, beyond a strong translation model with the same context and the same small interruption budget? The layer sweep alone cannot answer this.

## Concrete design

1. **Retrieve minimum permitted context.** Keep original Mandarin and permitted source spans. Store only facts actually supplied or confirmed, with actor/referent, scope, status, value, units, effective revision and provenance. Retain the difference between an earlier record and a superseding correction; do not treat last mention as current. A sender's recording decision is scoped to the actor and action, not unrestricted permission inferred from tone.
2. **Bind before rendering.** A model proposes a typed reference to a permitted source span (or `unknown`) and a renderable meaning. It cannot change a confirmed date/limit/consent. An independent check detects absent, stale or conflicting scope. The model still owns semantic judgment; checking typed facts is not proof the surrounding sentence is faithful.
3. **Render and verify independently.** Compare generated English against the cited evidence, not just against what the first model said. Wrong or missing decision-critical content blocks the preview. If low stakes and multiple readings legitimately survive, preserve ambiguity. If a distinction would change the recipient's action and cannot safely be preserved, ask one neutral sender-private question; otherwise hold. Return to the sender for manual copy/send. A nonanswer is not permission.
4. **No hidden-state editing in the delivery path.** A separate offline mechanistic lab can test model interventions when an uncontrolled probe is not the endpoint and baseline competence is demonstrated. An intervention must work on independently held-out families, actual English outputs, and portability checks before it can outperform the evidence workflow.

## Comparator ladder, matched on evidence and cost

| Arm | Method | Diagnostic question |
|---|---|---|
| A | Strong direct model, full permitted context | Does a stronger base eliminate the observed failure without workflow changes? |
| B | Identical model with same context plus a bilingual template/glossary | Is there value beyond simple formatting and vocabulary? |
| C | Model-generated typed evidence pointer followed by constrained rendering | Does reference binding save facts without increasing wrong-ref certainty? |
| D | C plus the selective one-question policy | Does asking improve actual decisions under a fixed question cap? |
| E | Strong native translation workflow chosen before the trial | What gain survives comparison to what readers already use? |

Keep endpoint requirements, context visibility, time cap and answer availability matched. Log one-time and median/p90 per-turn inference time, requests and token volume; rerankers and multi-pass arms cannot quietly spend twice the budget. A privileged author-confirmed reference arm is a diagnostic upper bound, not a shipping comparator. Include blind poison/control tasks with wrong scope, missing referent, same text with opposite approved action, explicit revocation, strict-vs-inclusive time boundary, numeric cap, and ambiguous tone no careful reader can disambiguate.

## Gates

- **G0, before enrollment:** create a new untouched split by source family, author scenario, and time; recruit and collect only with explicit permission. Do not mix these invented passages with claims from real creator or fan research. Screen for code-switching, sensitive content, screenshot norms, and cultural interpretation with bilingual reviewers.
- **G1, semantic robustness:** both opposite settings accepted with the same contract; measure strict per-setting and family success and decision-critical errors. Candidate and route acceptance alone are not end-to-end.
- **G2, recipient benefit:** blind the English reader to engine, gold, and study hypotheses. Their action is recorded before revealing original/context. Primary outcome is exact fulfillment choice (who, did they consent, what may be shared, what quantity/time); secondary is tone, question rate and elapsed time. Count abstentions and missing as unresolved in the primary denominator; separately publish selective risk among answers and the coverage trade-off.
- **G3, progress threshold:** pre-register a feasible meaningful lift and a non-inferiority margin on severe errors before seeing new outcomes, using feasibility and confidence-interval width rather than invented power. Pair by family and use reader+family cluster-aware uncertainty. Assess harms on fact-sensitive strata and stop on unexpected consent inversions. If the strong direct model wins at fixed burden, ship that with the no-send safety boundary, not the more complex design.
- **G4, optional model work:** evaluate fully open checkpoints at multiple scales and a nonquantized run; make recipe, architecture, normalization and support checks public. Only consider paired contextual preference training or constrained lexical rendering after the baseline and product comparisons establish where extra complexity actually pays.

No human performance, global benchmark ranking, opt-in outreach, production release, or participant numbers are claimed here.
