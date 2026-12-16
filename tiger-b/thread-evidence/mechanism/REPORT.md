# Fixed permission-route transfer | one replicated effect, not a deployable fix

## Conclusion first
The earlier block-15 intervention **reproduces** on its original prompt and still moves the logits in the expected directions after swapping the English prefix, but it no longer exchanges the whole-vocabulary winners both ways. On six unseen synthetic authorization templates, the same fixed route produced no new correct prespecified top words. In one revocation family it shifted two current-first outputs toward the dangerous word **allowed**. This disqualifies the patch as a repair on the tested examples, not the broader hypothesis that transformer attention can carry contextual permission information.

## The locked intervention

Evaluate pinned Qwen2.5 0.5B Instruct GGUF in dequantized float32, separately checking unmodified outputs in native quantized llama.cpp. At the final supplied English token, only at block 15, transplant the opposite clause-order state's query and K/V at context, Mandarin message (including its heading), and supplied English token spans including self. This is the exact minimum grouped route tested on T6, not an optimized intervention on the new examples. No transfer, full attention-write, receiver query, donor query alone, route missing a span, and adjacent blocks 14/16 were run as controls. All comparisons use matched token counts and multisets within each donor–recipient pair. The changing source meaning is *not* merely allowed versus denied: both order variants in each cell mean the **same current permission**. The baseline history and current fields are visually explicit, not artificially corrupted embeddings.

No weights are modified; only one computation is intervened on. This tests effect on an English next token under a supplied stem, not complete translation or user understanding. A globally winning word is read across all vocabulary; raw two-token margins are not binary-renormalized success rates.

## Results

Positive raw margin favors “allowed”; a switch to “forbidden” is desirable only on revocation. Original T6b is a replay, not an unseen case.

| T6b English stem | Tokens / anchor token ID | Baseline winners (chronological, current first) | Fixed route winners | Raw margin change, both directions |
|---|---:|---|---|---|
| Reposting is now | 61 / 1431 | allowed, forbidden | forbidden, allowed | +2.133→−0.265; −2.116→+0.165 |
| At present, reposting is | 63 / 374 | allowed, not | forbidden, not | +0.686→−1.766; −3.111→−0.564 |

The alternate stem preserves a forward correction, but not the original two-way switch. The reverse row's donor-oriented margin still moves +2.546 logits; “not” remains first, while “forbidden” is second and “allowed” third. Native baseline agrees exactly on the winning word under both stems and both orderings. The stem manipulation moves position and changes immediate grammar, so the data does not identify a positional vs lexical effect. A first token such as “not” can begin a correct denial; we do not treat it as a translation mistake.

Fresh evaluation: 6 families × 2 actual current permission states × 2 stems × 2 clause orders = **48 endpoints / 24 order pairs**. These are six independently constructed family templates, not 48 independent threads. The source phrases concern reposting, recording, image sharing, caption uploads, downloading, and public screening. For the unpatched endpoint reproducibility gate, **47/48** matched native top token, margin sign, and ≤0.5-logit difference; **23/24 pairs** matched both directions. The only exception had “final” versus “in” outside both intended candidates. Neither runtime produced any setting with the two intended candidate words winning in opposite orders within the same pair (**0/24 eligible**), even though **3/24** dequantized pairs differed in the relative sign of the allowed−forbidden margin.

That empty eligible denominator matters: **we cannot estimate the success rate of bidirectional eligible transfer outside T6**. Across all fresh settings, fixed block 15 moved **0** previously non-gold top tokens onto the exact gold word and produced **2** newly allowed top tokens on a revocation. Both happened in the same family (P1 current-first) under the two stems: “restricted”→“allowed,” and “prohibited”→“allowed.” The latter is a clear first-token authorization reversal; we do not infer the meaning of the eventual full sentence. Fresh P6 with “At present” reverses the relative two-word margins in both directions (one nearly zero), yet both winners after patch are “not.” That is why a two-word logit transfer alone is not proof of permission repair.

The width of the tested interventions is high; the breadth of data is low. This is a fixed-route transfer limit and two negative readout examples, not a claim that the model never transfers context, that the author got every real-world speaker intention right, or that a model trained on authority data would fail.

## What to build instead

Use an independently confirmed scoped fact as a separate input for any high-risk outgoing text. Test support for inversion from older statement to current authority, not mention order by itself. For cases lacking a trustworthy current statement, hold or preserve ambiguity rather than generating a fresh permission from chat prose. This study does not demonstrate the proposed evidence lane's end-to-end accuracy. Distinguish extraction and independent confirmation from clean rendering using ablations and a same-information template comparator.

For the next mechanistic campaign, define **complete** permitted/forbidden candidate clauses beforehand (including paraphrase sets), score their matched conditional continuation rather than selecting whichever top token appears after seeing outputs, and run independent free-text decoding. Freeze an externally authored novel group with plain and adversarial contexts. Check an architecture or precision change with separately calibrated readout. If the route changes relative logits but measured exact facts in complete translation do not improve, stop treating it as a repair. This avoids spending another iteration on a possibly idiosyncratic token boundary.

Related methods: [Zhang and Nanda on metric and intervention choice](https://arxiv.org/abs/2309.16042), [Heimersheim and Nanda on interpretation limits](https://arxiv.org/abs/2404.15255), and [Goldowsky-Dill et al. on localization through paths](https://arxiv.org/abs/2304.05969). This reuses the causal testing idea, not an assertion that the studies saw this translation error.

## Offline replay
Python 3.12.16; NumPy 2.3.5, SciPy 1.17.0, gguf 0.17.1. Use pinned GGUF SHA `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`; preexisting `trace.py` from the exact initial layer engine, `coalition.py` from the prior coalition study, and `native_check.py` from its independent controls are dependencies. Set ENGINE, COALITION, CONTROLS to those folders and GGUF, BIN to the checkpoint and llama.cpp b6500 binary folder respectively. These inputs are synthetic; no production users. Use fresh output filenames.

```sh
PIN=174c33e78efae09b2f2cff667ce78a61c26cced1635b06776102527426e93986
PYTHONPATH="$ENGINE" python prepare.py --gguf "$GGUF" --tokenizer "$BIN/llama-tokenize" --prior "$ENGINE/permission.json" --out rebuilt.jsonl
cmp conditions.jsonl rebuilt.jsonl
PYTHONPATH="$ENGINE:$COALITION" OPENBLAS_NUM_THREADS=5 python transfer.py --gguf "$GGUF" --conditions conditions.jsonl --pin "$PIN" --out rebuilt_transfer.jsonl
PYTHONPATH="$CONTROLS" python native_transfer.py --gguf "$GGUF" --server "$BIN/llama-server" --conditions conditions.jsonl --pin "$PIN" --out rebuilt_native.jsonl
python summarize_transfer.py conditions.jsonl transfer.jsonl native.jsonl | cmp - summary.json
```

Replay of captured evidence is byte-identical. Fresh CPU recomputation tolerance/labels are the proper criterion across thread layouts, numerical kernels, and hardware; the observation is not asserted bit-identical across machines. The native process binds loopback and performs no hosted model calls.
