# TIGER / RQ1 · Research handoff
**Redbird Challenge Camp · Responsibility B · Yashwant Bhyri · checkpoint 16 Dec 2026**

## One-sentence research question
For Mandarin-to-English creator–fan chat, can a translator use only verified, decision-changing context to improve what the English recipient understands and does, without imposing unnecessary clarifying questions or exposing unrelated chat?

**My part (B):** problem framing, contextual-translation experiments, error analysis, a scoped prototype, and the next evaluation. The experiments, drafting and replays were AI-assisted. This packet does not establish a teammate's approval, participant interviews, a camp submission or field incidence.

## What to open
1. [RQ1 brochure (3 pages)](TIGER-RQ1-Brochure.pdf) is the shareable briefing: research question, contribution, strongest results, and what to do next.
2. [Latest postmortem](research/POSTMORTEM-NEXT.md) is the technical transfer: head combinations, on-demand evidence gate, protected preview and limits. [Independent reader protocol](research/methods/READER-PILOT.md) is design-ready, not executed.
3. [Latest reproducibility guide](research/README.md) and `sh research/verify.sh` replay the new synthetic evidence. The packet also includes the previous layer archive and the unmodified stage deck.
4. Earlier checkpoints: [initial research and architecture](https://github.com/Yashwant-Bhyri/repo/tree/bd1eb917dea9bc9f15c7b459dd38bcf945aa035d/tiger-b/redbird), [frontier literature, tests and prototype](https://github.com/Yashwant-Bhyri/repo/tree/cda66067eb855b52c2d523b3c8f316cb74e9ce9e/tiger-b/frontier), [24-layer postmortem](https://github.com/Yashwant-Bhyri/repo/tree/fea5a5e2f77e55350bcf492dff405c9a1ad0febb/tiger-b/layer-postmortem). They are immutable pins, not evidence of human performance.

## The through-line
- **Problem:** a fluent reply may turn revoked permission into consent, Tuesday into Wednesday, or a six-ticket cap into another number. Meaning should be scored by recipient decisions, not surface words alone.
- **Exploration:** commercial UI checks and controlled Qwen/Granite translation with actual captured outputs showed prompt/context can change wording without resolving both meanings. Matching an irrelevant prefix and reversing meanings mattered.
- **Internal diagnosis:** a 24-block sweep exposed a biased forced-choice format; the model chose A in 47/48 primary runs. A label-free forced-word probe showed one conditional, bidirectional attention switch at block 15. No tested single or 1,470 head subsets up to size four fixed the chronological wrong token alone. The result is not a universal mechanism or an intervention to deploy.
- **On-demand evidence:** on six newly frozen synthetic families at the same six-query budget, adding layer-trajectory features did not improve on trained output-only routing. The two selectors rescued 2/2 thin cases, 1/0 with irrelevant context, and 2/1 with wrong context (counts of rescued settings, not accuracy); both had only two possible rescues per condition in that captured run. Internal risk is not permission or a reason to bypass independent evidence checks.
- **Prototype:** protect exact high-stakes facts with an independently bound scoped record and a deterministic preview, then keep free wording separate. In a 46-call Qwen 1.5B comparison, strict masked AI grading scored the typed card 4/5 vs raw contextual and source-plus-verified generation 0/5. The card made five previews, held six uncertain cases and preserved one benign ambiguity. Without independent custody, five coherently wrong facts still rendered as unsafe previews. Nothing was sent.

## Current decision and next owner
**Keep the bilingual template as default.** Test the evidence reuse path in shadow; do not wire internal states into approval, publish a performance claim, or automatically send translated content.

- **Yash / B, before running:** agree on the recipient action metric and check team/camp approval for a consented, mock-reader pilot. Optional study sheet is included. No one was contacted by the assistant.
- **Pilot owner:** randomize verified-evidence preview vs bilingual template with the same evidence, hide the arm and gold, record unaided action, severe errors, question count and time. Use newly held-out families, not the public examples. Include a strong direct translation baseline in the larger follow-up.
- **Independent reviewer:** verify scope/revision, a revoked-permission and strict-deadline case, grading and replay before changing product policy. Do not count ready previews as authorization to act.
- **Model research owner:** only advance a route signal if it improves held-out rescue without increasing severe harm at a matched burden, and replicates on another checkpoint. Do not tune a layer using the just-reported probes and then call it held out.

No confirmed human benefit, general circuit, state of the art, or production-ready consent handling. The archive is safe to share as synthetic research; it contains no private chat, teammate approvals or model weights.
