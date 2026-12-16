# TIGER / RQ1: whole-clause versus free English
Start with [the checkpoint](CLAUSE-CHECKPOINT.md), then [the exact inference report](methods/CLAUSE-REPORT.md). This follows the [mixed-thread checkpoint](https://github.com/Yashwant-Bhyri/repo/tree/4dbfb691b2b00fa879a9d5d213a2c3f36e0e494d/tiger-b/thread-evidence).

- `replays/TIGER-full-clause-1p5b.zip` contains the exact pinned synthetic captures, preflight, C++ scorer, reference judgments and offline replay commands. It includes neither model weights nor laptop/browser data. The test packet is now sealed, so future fitting must use genuinely new families rather than presenting these publicly visible items as a new holdout.
- `replays/` also includes independent recomputation code and results. Match files to the final archived development or test lane; re-tokenization checks require the pinned tokenizer, but replay of retained scores and sealed grades requires no model.
- `observed-head/` and `temporal-seed/` are separate public-safe temporal/authority tests, not proofs of runtime authentication or external permissions. The private four-case hold-away evidence is deliberately **not** distributed. Its independently reproduced aggregate is described in the report.

All inputs are invented. Masked English output ratings are AI-assisted, not participant behavior. No live actions, paid calls, large-model baseline, teammate sign-offs, or production performance are claimed. No user approval or contact is inferred from this packet.

Run `sh verify.sh` for the portable replay: manifest, all four captured score/grade summaries, independently reconciled held-out grades, all observed-head controls and the 14 temporal unit tests. The optional full independent raw audits used the original pinned C++ driver binary and tokenizer, not included. Their verified outputs are retained; they are not rerun by the portable script.
