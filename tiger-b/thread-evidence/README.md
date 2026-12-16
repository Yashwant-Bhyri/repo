# TIGER / RQ1: mixed-thread evidence checkpoint

Start with [THREAD-CHECKPOINT.md](THREAD-CHECKPOINT.md), then [the scorecard](methods/BENCHMARK-SCORECARD.md) and [the previously published handoff](https://github.com/Yashwant-Bhyri/repo/tree/c60ed2b1c9cb4bb704ba2ac0b6dc07327c10953d/tiger-b/rq1-handoff).
This is a no-send, synthetic checkpoint. It does not contain real creator messages, model weights, secrets, human ratings, or the next held-away temporal cohort. The tests validate behavior given these authored cases or an independent trusted pin; they do not prove source truth or authentic authority.

## Replay the retained evidence first

From this package root, run `sh verify.sh` using ordinary Python 3.11+ (assertions enabled). No model calls are needed for offline replay. The report's four scopes vary independently: evidence retrieval, authority resolution, deterministic claim rendering, and downstream recipient action. The last was not run.

- `fixtures/` contains separately materialized model-input and answer views frozen against one 12-case source packet.
- `architecture/` contains an intentionally naive first-link comparator and a separate pinned-snapshot resolver called by `preview/`. No actual permission check happens in an external platform; a real source interface must supply an independent latest scoped view.
- `visibility/` and `controls/` include two separately coded enumerations and exact output comparisons. `visibility/plot_visibility.py` optionally rebuilds the figure with Matplotlib.
- `benchmark/` supplies pinned CPU model/runtime setup, exact prompts/outputs and JSON diagnostics, not human translations or field rates.
- `mechanism/` contains the independent-prefix transfer, native parity, and a controlled transfer assay. To reproduce using official weights and release binaries, see its REPORT.md; the prior scripts and synthetic permission record it references are bundled together in `prior/`. `ENGINE`, `COALITION`, and `CONTROLS` all point at that folder for this distribution. Prior source [checkpoint](https://github.com/Yashwant-Bhyri/repo/tree/fea5a5e2f77e55350bcf492dff405c9a1ad0febb/tiger-b/layer-postmortem).
- `methods/` includes primary literature and a proposed consented follow-up. No recruitment or external communication took place.

## Preview demonstration

```sh
python3 -B preview/render_card.py fixtures/threads.jsonl preview/frozen-oracle-pins.json
```

The two required independent observation points (open and display) are tested separately in `preview/test_preview.py`. The demo command reuses one explicitly frozen synthetic benchmark pin for the stable case; never compute both observations from the untrusted input in production. A blocked card is not a permanent denial. A correct card is not a complete free translation and is never authorization to send.
