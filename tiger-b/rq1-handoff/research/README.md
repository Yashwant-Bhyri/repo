# TIGER RQ1 · From layer signals to an evidence decision
Start with [the technical postmortem](POSTMORTEM-NEXT.md), [the catalog benchmark](benchmark/BENCHMARK.md) and [the visual routing comparison](ROUTING-RESULTS.svg). The ordinary context, validated fact injection, teacher-forced word probe, and no-send typed renderer are separate studies with different endpoints. This is AI-assisted synthetic research without human findings or automatic action.

## Reproduce captured outputs
Run `sh verify.sh` from this directory. Python 3.11+ with NumPy and SciPy is sufficient for the offline gate and independent optimizer replays. The other test components use the standard library. The shell checks complete file pins where present, sealed case authorship, fixed held-out model training, mechanisms and controls, 36 independent renderer cases and 25 unit tests; no model, live data, paid service or external network needed for the offline replay.

- `gate/`: code, primary protocol, raw and scored data for original and newly frozen families; prior synthetic fixture file is retained in `prior/`. `gate/plot_gate.py` optionally rebuilds the SVG with Matplotlib.
- `mechanism/`: exhaustive single/current checkpoint block-15 coalition and grouped position interventions; `controls/` verifies selected independent dense cases. See the [earlier checkpoint](https://github.com/Yashwant-Bhyri/repo/tree/fea5a5e2f77e55350bcf492dff405c9a1ad0febb/tiger-b/layer-postmortem) for the full initial 24-block study and offline model pins.
- `engine/`, `architecture/`, `fixtures/`: no-send exact record rendering, fixture generator, independent source identity and trust-path tests. See [architecture's own guide](architecture/README.md).
- `benchmark/`: native Qwen1.5B captures, pre-output plan and amendment, masked output/rating packets, exact replay and [instructions](benchmark/REPLAY.md). No gold answers can be inferred from cosmetic format.
- `methods/`: [primary literature](methods/EVIDENCE-AND-ROUTING.md) and [reader pilot](methods/TIGER-Reader-Pilot.pdf). Reader recruitment, camp approval and task performance are not established.

To run model inference afresh, obtain the pinned official model/binaries from those project records and re-execute on a local CPU. Preserve the old captures and repeat masking/ratings; kernel choices can slightly change model floats.
