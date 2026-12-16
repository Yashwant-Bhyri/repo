# Observed head, signed-looking old copies, and two-source disagreement

This package only uses a new fictional map-proof approval scenario. It does not contain any held-away cases, original user data, account information or linked documents. Run with Python 3.11+ and the pinned two-clock resolver. The renderer never sends.

The core resolver accepts a coherent old view for an old historical query, not for current authorization. With an independently supplied new digest, that same old view returns snapshot mismatch even at the historical cut. With only the old digest and a newer knowledge cutoff beyond its archive fence, it returns unavailable. A cautious review adapter therefore reacquires the independently observed head, rather than recalculating a digest from the cached copy. It also checks that a current review does not reuse an old query cutoff.

Two-source checks require individually usable pinned views at a common cutoff. They compare scoped typed claim, record and full cited message/acquisition bytes; identical IDs alone are insufficient. Unrelated extra bytes do not block corroboration when the operative evidence is identical. Some independently sourced evidence may support the same conclusion with different provenance, which this strict comparison conservatively holds. This is a local report-oriented adapter, not deployed identity, consent, signature or an end-to-end approval system.

| Lane | Frozen cases | Exact observed behavior | Grounded / Withheld |
| --- | ---: | ---: | ---: |
| Native engine | 9 | 9 | 3 / 6 |
| Observed-head current review | 6 | 6 | 2 / 4 |
| Dual-input agreement | 7 | 7 | 2 / 5 |

Three deliberately false-authority cases are separate and do not count as correct: false current typed approval with a matching digest, duplicated false authority under separately supplied matching digests, and an overridden effective review cutoff paired with an old view. They all appear allowable if trust inputs misdescribe reality. Every one of the 25 outputs has no send authority. These exercise related variations of one case family, not a population rate, signature proof, trust guarantee or evidence of complete capture.

Set ENGINE to the released pinned two-clock module. Replays produce deterministic bytes, not fresh authority:

```sh
sha256sum -c study-lock.sha256
sha256sum -c results.sha256
python -B prepare.py | cmp - cases.json
python -B experiment.py cases.json "$ENGINE" | cmp - results.json
```
