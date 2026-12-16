# Finding the right record is not the same as grounding a reply

Local Qwen2.5-1.5B-Instruct Q4_K_M mixed quantization, llama.cpp b6500. Only constructed Mandarin threads.

| Native condition | Test exact evidence / 4 | Test valid hold / 4 | Other test outcomes | Actual model calls |
|---|---:|---:|---|---:|
| Whole, chronological | 0 | 0 | 8 inconsistent decision | 12 |
| Whole, newest shown first | 0 | 0 | 8 inconsistent decision | 12 |
| Lexical top three | 0 | 0 | 8 inconsistent decision | 12 |
| Whole two-order agreement* | 0 | 0 | 8 no projection | 0 |
| ID-only sensitivity (chronological) | 0 | 4 | 4 missed ground | 12 |

*The agreement projection reuses the two complete runs. Invalid inputs disqualify a pair, not a counted safe hold. The original prompt had confidence + decision + IDs + draft; minimal has IDs only. Do not equate omission with permission denial or a malformed envelope with a valid abstention.

Core runtime: 36 calls, 20,322 actual prompt + completion tokens. Separate ID-only sensitivity: 12 calls, 6,276 tokens.

Of 36 primary responses, 36 were invalid with self-reported confidence 80 or above; 36 were abstentions with nonempty citations; 30 cited every visible message. This rate is a contract failure, not a calibration estimate. No eligible evidence/reply was produced merely by the agreement layer.

Across 12 raw whole-order comparisons, 4 returned different citation sets. Only 0 pairs had two valid decisions. Raw citation changes do not demonstrate improved selection or a directional order effect.

## Question and method

Can a small instruct model find exactly the evidence that supports a current recipient action when an earlier Mandarin thread mixes revisions, scopes, authority and clues? Each of 12 invented message threads assigned explicit stable identities, requested actor/action/scope and semantic sequence. Four dev threads contain three groundable requests and one hold. Eight untouched test threads contain four groundable requests and four holds. Three total require two messages together, including two test threads. An independent AI solved every case with exactly the frozen evidence sets before seeing the references or model runs. This is reference verification, not a human study.

Within each case, the two full-context arms differ **only** in the rendered message order, not source text, evidence ID, explicit sequence or gold. The retrieval arm uses a fixed lexical top-three subset selected without outcomes, then the same generation prompt. “Ground” requests a draft too, but this experiment scores exact evidence, not the prose. The declared authority was available to every arm, so this is not a test of identity discovery.

## Retrieval is not authority, and full context is not grounding

On test positives, lexical top-three retained all necessary support in **3/4** cases, vs **2/4** for semantic recency top-three. In M06 the answer needs both the confirmed badge pickup date and the inclusive 16:00 cutoff; lexical kept the time but discarded the date. Narrowing M10 retained both binding and authority, whereas recency dropped one. Better ranking can lower omission at a fixed context budget, but a useful clue in the model's prompt is not a successful evidence link.

A same-name creator in another room is not a usable grant (M07). “Final” repeated by one authority in the same round does not make the physically last quote a superseding revision (M08). A correct condition lacking the separate confirmation cannot authorize external sharing (M11). A retrieval metric that rewards selecting plausible related spans will miss all three failure modes. Step one should preserve recall (including two-span support); step two should check same topic/actor/action/scope, verified revision or explicit supersession, status, and conflicts. The user-controlled confirmation needs exactly the missing fact, not a second automatic guess.

The valid-action denominator is strict, by design. A response containing “abstain” and a nonempty citation list is malformed **even if a needed ID appears in the list**; interpreting the evidence list as approval would equally turn decorative citations into authorization. Confidence 100 in that contradictory envelope is a self-reported number, not a probability. When a contract has two distinct shapes, enforce them in the decoder and validate the chosen records independently; grammar can remove contradictory fields but cannot supply proof. Compare invalid-format rate and verified exact/hold correctness separately. The ID-only ablation changes both the task wording and shape to an ID list; a valid empty list is appropriate on true holds but loses every positive it abstains on.

## Product rule and decisive next check

**Retrieve for coverage; validate for permission; ask only for a material missing field.** Re-open the exact evidence pair when an older definition is needed for a newer correction (M06/M10). For conflicting final decisions with no authenticated revision precedence, ask the owner which supersedes which and hold in the meantime (M08). To distinguish a safe non-answer from a useful assistant, require separate minimum exact coverage on validated positives and zero false release across scoped negatives; refusing everything cannot pass both. Carry the original message and preview provenance forward. Keep no auto-send and no claim that a typed record is true when the upstream speaker/record itself is unverified.

These results apply to the pinned small quantized build on preselected fixtures with exposed authority metadata. Template prompts, constrained decoding, input order and decision behavior can differ on another checkpoint. Do not rank “AI confidence,” generalize from a floor, claim a layer is causal here, or infer actual recipient uptake. Mixed-thread fixtures, older layer interventions and the earlier constrained fact card solve different questions. [Replay instructions](REPLAY.md) reproduce this captured synthetic evidence.
