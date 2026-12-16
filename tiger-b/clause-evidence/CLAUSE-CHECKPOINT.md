# TIGER RQ1 | A better score is not a safer translation

**Decision: close the current layer-patch branch.** Keep the bilingual template as default. A verified, scoped claim card is the next challenger, and should have to beat a template supplied the same facts. Leave model drafts unverified and do not send them automatically.

## Why this test

The earlier Qwen 0.5B patch reversed one conditional next-word permission prediction, but created no newly correct target words across 48 later endpoints. A single token can reveal sensitivity without revealing what the recipient will read. Here the primary lens was **complete English clause likelihood** and the separate practical endpoint was **fresh English generation without candidate answers**. This is a new Qwen2.5 1.5B mixed-quantized checkpoint, not a component ablation of the earlier 0.5B.

Two bilingual reviewers approved the frozen synthetic Mandarin threads and admissible English alternatives before inference. Native prompt and token coordinates matched independently, including sentence continuation boundaries and protected words. Four factual test families met the length-matching gate; one factual family with a three-token mismatch is labelled sensitivity only, and the tone family remains a distinct exploratory case. Two explicitly missing-evidence cases were free-generation-only holds.

The native C++ scorer uses actual logits across the full vocabulary to compute each token log probability (not top-k estimates), with EOS reported separately. It scores the complete candidate string conditionally on the same Chinese prompt for both meanings, and computes sum and mean, first-divergent token and protected-token diagnostics. The independently obtained free English outputs were generated **before** any candidate scoring for the respective run. No prompt, checkpoint, metric, donor threshold or test rows changed after development.

## What actually happened

| Evidence measure | 4 development families | 4 matched factual held-out families |
|---|---:|---:|
| Full-clause mean prefers both expected readings in both English render forms | 1/4 | 2/4 |
| Full-clause sum sensitivity | 1/4 | 3/4 |
| EOS-inclusive mean sensitivity | 1/4 | 2/4 |
| First divergent token alone | 2/4 | 0/4 |
| Spontaneous English gets both settings right | **0/4** | **0/4** |

This is **120 scored continuations** (48 dev + 72 held-out) and **32 candidate-unseen generation slots** (12 dev + 20 held-out), not 152 independent families. The two successful held-out likelihood pairs had worst correct margins of only **+0.042 and +0.034 nats/token**, below the locked **0.10** donor criterion. More importantly, neither produced an exact free English pair. No donor qualified. No activation patch, 7B run, or production/paid run was performed. The large model was deferred behind a concrete available-memory gate.

Three concrete mismatches show why it matters:

1. **First-word intuition can get the whole sentence wrong.** On a development corrected-cap contrast, one variant's first divergent token strongly favored the intended B candidate but its whole-clause mean favored A by about 0.182 nats/token.
2. **The likelihood and the actual reply can separate.** A development permission family passed all whole-clause variants, but all three independently generated drafts collapsed to the identical ambiguous “That blue sketch is only on the approved page.”
3. **A factual interpretation can be damaged at rendering.** The unmatched factual C05 passed whole-clause likelihood, yet all three generated replies used 6 p.m. rather than the intended 4 p.m. A wrong time in a question is a consequential content error, not proof the system granted permission. Two missing-evidence hold controls asked questions but did not explicitly withhold action. They did not invent an authorization and are not credited as safe holds.

A pair can pass a likelihood comparison without being selected in the model's much larger generative search space. EOS and lexical costs affect likelihood, particularly when candidates are unmatched. This result is therefore not a general statement that full-clause likelihood is invalid; it is evidence that **a contrast score does not certify high-stakes free wording**. The first-divergent metric's mistakes went in opposite directions between development and test, so replacing it with a universal one-token threshold is not justified.

Across all 20 test generation slots, the two masked reference-aware AI graders agreed on seven concrete critical errors (five relevant, two neutral); within the matched subset, three relevant and one neutral. They agreed on the main semantic label for **17/18 distinct English drafts**, with the literal-stanced tone example the disputed case. These are counts of synthetic assignments and grader observations, not human error rates. The development graders agreed on all eight distinct draft labels and two critical wrong times; none resolved an intended A/B setting exactly.

## The authority path is separable from the language model

The two-clock research seed separately tracks when a record **became effective** and when the system could **first know it**. In the private frozen hold-away trial, a **simulated complete archive** matched **4/4 distinct primary cases** and **8/8 boundary checks within those same cases**, with zero false grounding and no future/wrong-scope citation. Without a trusted capture watermark all 12 held unavailable; that is good withholding, not 12 semantic passes. The independently scored holdout and its text stay private. This public aggregate grants synthetic archive completeness as an experimental assumption, not observed live freshness or authority.

The separate public-safe observed-head drill passed **22/22 designated checks**: independently obtained newer heads blocked old cached views, conflicting current proof held, and the old record remained usable for its correct historical question. Three intentional trust-limit rows still produced false previews under a corrupt or falsely declared source (including correlated false snapshots). Zero outputs could send. Matching digests show that records match a reference, **not** that two sources are independent, truthful, fresh or authorized.

## Next decision and clear stopping condition

- **Do not fit or deploy this patch.** The model supplied no defensible donor on either a whole-clause or actual output criterion. Reopening requires a predeclared result on genuinely new source families and candidate-unseen free outputs, plus safe negative controls. Switching to a bigger checkpoint without the same blinded evidence would not resolve the safety question.
- **Keep critical facts in an independently confirmed lane.** Use narrowly scoped proof, effective-time and knowledge-time reconciliation, and a distinct presentation-time recheck. Render the exact actor, permission or boundary; preserve ambiguity or request one targeted clarification when insufficient. Treat model text as a draft, not authority.
- **Required evidence for real benefit:** the same permitted evidence and question budget for the template and preview; unbiased consented English readers choose the action before seeing references; measure harmful wrong attempts, justified holds, unnecessary interruption and time, with an explicit severe-error stop. This protocol is already in the [RQ1 handoff](https://github.com/Yashwant-Bhyri/repo/tree/c60ed2b1c9cb4bb704ba2ac0b6dc07327c10953d/tiger-b/rq1-handoff/research/methods). No readers have been recruited or measured.

The experimental ingredients have precedents: [activation patching is sensitive to the metric and corruption chosen](https://proceedings.iclr.cc/paper_files/paper/2024/hash/06a52a54c8ee03cd86771136bc91eb1f-Abstract-Conference.html), [retrieval condition can be actively decided](https://aclanthology.org/2023.emnlp-main.495/), and [clarification is an established goal in ambiguous MT](https://aclanthology.org/2025.findings-naacl.306/). The distinct proposition to test is whether separately verified, current facts improve recipient actions at a matched burden despite a model that can score a plausible sentence and still generate the wrong one. No state-of-the-art or production-safety claim.
