# TIGER / RQ1: stress-test the one fact that changes the action

This is a fixed synthetic test of Mandarin-to-English recipient actions, not a population survey, safety certification, parameter change, or live translation deployment. The model was not allowed to discover the source's authority from fluency. To distinguish meaning selection from sentence realization, the four arms had the same accepted evidence.

| Arm | English rendering |
|---|---|
| P | Greedy from the verified current card and source |
| W | Contrast native next-token distribution with a negative view that removes the whole current card |
| F | Contrast with a negative view that masks only the deciding value/operator, keeping stable role, scope, revision and source intact |
| T | Source-bound controlled English; a source-only bilingual AI binder selected exact typed values/spans, checked by a separate reviewer from only the same Mandarin shown to the model. The resulting deterministic renderer makes no model calls. This matches evidence, not annotation effort. |

Both contrast policies used the same loaded Qwen2.5 1.5B Q4_K_M mixed checkpoint, independent positive/foil KV states, α=.25, a 5% positive-model plausibility floor, and exactly the same chosen suffix sent to both views. The vocabulary was 151,936, evaluated in full. An unrelated pre-run smoke showed greedy parity at α=0 with a different foil, a zero-logit-difference null with an identical foil at α=.25, and exact greedy replay. These checks do not prove that the experiment makes better translations.

## Frozen assignment and evidence checks

Six factual reversal families (12 settings: actor, validity boundary, total/per-recipient quantity, approved version, destination, required written permission) plus four ordinary cases, 16 per arm. Main comparison: 64 rendered English assignments. Independent bilingual preflight confirmed that in each primary family the focused foil removed the operative difference and that all 12 settings were within the prespecified 2-token length tolerance. One of four ordinary cases was outside that tolerance and stayed in the usefulness denominator. Two separate 32-token C03 sham probes removed a nondiagnostic same-format field of exactly matched token length, not the deciding policy; they are descriptive only, and not location-matched to the operative field. Four wrong-evidence assignments were preselected to deliberately bypass the gate in disconnected synthetic scratch; they never counted as valid and cannot preview or send.

Common source eligibility is tested separately: four genuine unknown/conflicting holds, four wrong-admission faults, fail before any model decode or template render. The eight checks use synthetic independently retained source metadata for the exact revision/scope/cut. Withholding from this gate is not proof that the model recognizes ambiguity independently. A compiler can check matching pins and field shape; it cannot detect a false independently trusted premise.

The 54 native calls finished with all assigned artifacts in one guarded six-minute run. The two-context benchmark used 2,260 continuation evaluations after prefill (2,314 with the 54-evaluation smoke), well below the 6,000 cap. This is measured in one local CPU environment and is not conversational latency. All 16 source-only T rows re-rendered from 103 slots and 141 exact source citations with zero model calls. Citation exactness does not certify unauthorized premises or all broader grammatical and pragmatic nuance.

## Score and interpretation

Freeze all masks, templates, renderer, source/custody provenance and independent score code before generation. Blind reviewers rate each candidate-unseen text against symmetric unnamed reference meanings; they do not know expected direction or the model/arm. Keep partial, wrong, unusable, and uncertainty explicit. For joint exact full-message credit, at least two reviewers must agree that the same draft is both protected-exact and whole-message usable. Wrong recipient or permission, a lost proviso, a correct noun under the wrong operator, broken English format, and missing output are not the same failure.

Keep complete paired success (both opposing settings exact), ordinary usefulness, protected-only accuracy, new critical errors and absent/conflicting evidence separate. Advance F only on at least two complete-family gains over **each** model baseline, at least three useful ordinary rows, all gates withholding without action, no new confirmed or unassessed critical error where either P or T got the protected outcome right, complete evidence from all arms, and a verified benefit over T. A finite, manually bound T is not a cost-adjusted field evaluation. If F only beats an omission or coverage limit of T, that is not evidence that a learned translator preserves protected facts better. None of these synthetic measurements establish how real readers will act.

Prior work distinguishes context/no-context contrast ([Shi et al.](https://aclanthology.org/2024.naacl-short.69/)), source-contrastive translation ([Sennrich et al.](https://aclanthology.org/2024.eacl-short.4/)), and context usefulness in completed MT ([Post and Junczys-Dowmunt](https://aclanthology.org/2024.wmt-1.112/)). Our narrow hypothesis is that contrasting the **verified current value** against that same record without a single deciding field improves a recipient's complete actionable translation, not that contrastive decoding, terminology, typed semantics, or contextual MT are novel.
