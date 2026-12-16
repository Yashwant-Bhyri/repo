# TIGER / Redbird checkpoint: why intervene, where to enter, when to stop

Prepared by Dot and collaborating AI agents as an auditable research aid. The group should check it against its own field evidence and make its own decisions. “CG” is not expanded in public camp material; this note treats **context gating** as a working product hypothesis, not a confirmed meaning of the rubric. It also examines adoption and commercial strategy separately.

## The claim to test is narrower than “AI translation has errors”

When a Mandarin speaker posts a high-consequence short message to an English reader in a creator community, will one **private, optional and localized** clarification improve reconstructed intent enough to justify delaying the message? Compare against native translation plus the tools people already use. A model that writes more emphatic English or makes its own intent easier for an AI evaluator to guess is not necessarily a better interface. Never ask the user to confirm an obvious ordinary line just to chase a score. If the interface exposes prior context to recipients, fix it for all conditions.

This is a human–machine division of labor for the [Red Bird theme](https://vptlo.hkust-gz.edu.cn/rbcc/?section=about): models offer a reversible draft and identify plausible interpretations; people retain authority over intent, consent and sending. It also matters whether the ground truth is actually knowable. A constructed C prompt explicitly tells the model which reading to adopt. C is, at best, an information-rich diagnostic, not what an automatic product knows or what users will tolerate.

## User, buyer and substitute are different

**Primary RQ1 segment (keep):** Mandarin-speaking participants writing short fan comments to English readers. It has frequent interactions but potentially little economic benefit per message and high timing cost. **Adjacent beachhead to test separately:** trusted bilingual moderators / small community organizers reviewing recurring event announcements before posting. They may have fewer messages but higher repair cost due to dates, deadlines, instructions, or mistaken meaning. The payer, if any, may be an organizer or platform, not the sender. A comparison that silently pools these cohorts is invalid. If the user evidence does not justify a segment shift, stay with the original B role and label the adjacent use case a hypothesis.

| Alternative | What is documented | Implication for us |
|---|---|---|
| Weverse | [App](https://weverse.io/notice/30429) and [desktop LIVE](https://weverse.io/notice/32361) already offer sender translation and preview to eligible members; separately [reader auto-translation](https://weverse.io/notice/19865) exists for specified content. | “In-chat translation” and “preview before send” are not defensible differentiators. Do not claim private API access, measured error rates, or paid translation demand. |
| Weibo / Bilibili | [Weibo 2024 ESG, PDF p.57](https://zh.ir.weibo.com/static/ESG/ESG2024.pdf#page=57) documents reader translation expanding across feed/profile/post pages. [Bilibili 2024 ESG, PDF p.10](https://ir.bilibili.com/media/gxtmixwi/bilibili-2024environmental-social-and-governance-report.pdf#page=10) describes Index translation in nearly ten languages across distribution use cases. | Mainland-native distribution exists; no evidence here of a comparable private sender prompt or live adoption. Dated public reports are not current hands-on validation. |
| YouTube Live | [Creator Help](https://support.google.com/youtube/answer/15268877?hl=en) documents incoming live-chat translation on creator/moderator devices. | Moderator understanding is a separate job; compare it before asserting a native workflow gap. |
| Google Translate / DeepL | [Google](https://blog.google/products-and-platforms/products/translate/translation-context-ai-update/) announces contextual options and follow-up questions in a defined rollout. [DeepL](https://www.deepl.com/en/features/glossary) documents reusable terminology. | Alternatives and glossaries are established. Test an unchanged term list and explicit repair costs before claiming novelty. Nothing here proves Mainland reachability. |
| Bilingual template, human moderator, do nothing | No product sign-up, integration or per-use spend; familiar handling for known phrases. | This is the strongest comparator, not an artificially weak raw engine. A template may dominate for repetitive announcements and do-nothing may dominate chatter. |

[HYBE’s Q2 2026 disclosure](https://hybecorp.com/en/newsroom/press/?id=33917) reports 14.43m Weverse MAU for the quarter. Treat it as category scale only: not the eligible cross-language denominator, app translation usage, market size or willingness to pay. Do not use user counts × ARPU from a subscription bundle.

### Falsifiable alternatives and gates
1. **Ship no new tool:** If people already resolve these cases routinely with templates/glossary, or neglected errors rarely occur, accept the null. Ask moderators to show, not merely remember, a permitted anonymized recent repair or annotate fixtures as unrepresentative.
2. **Always add thread context:** Better coverage but higher privacy/irrelevance cost and may carry false premises into a send. Run context placebo and contradictory cue tests before assuming more context helps. Never upload an entire thread by default.
3. **Targeted CG:** Use naturally available context if it helps. Ask *one* question only if readings remain consequential and distinguishable. Offer preview, skip and original; distinguish skip/abandon from failure. Compare against both text-only and context-only. No automatic posting, and no claimed access to Weverse or other private APIs.
4. **No platform integration first:** If consented users want it, a controlled prototype of manual paste/preview (not actual chat scraping) measures value without a platform dependency. Later automation needs official permission, jurisdiction-specific privacy review and access checks. Failure to recur at the next event is a stronger signal than a positive demo rating.

## Break-even is a function of prevalence and false positives, not just model accuracy

Let p be the prevalence of consequential ambiguities, r the gate recall, f the question rate on other messages, q the incremental resolution probability on a correctly triggered ambiguity compared with context-only, S the repair seconds saved when resolved, c the seconds spent answering, and h extra nuisance/avoidance cost in time-equivalent units. Illustrative incremental seconds saved per eligible message:

```text
p × r × (q × S − c) − (1 − p) × f × (c + h)
```

This simplified accounting omits privacy harms, abandonment and sender vs reader distribution. Measure those separately and treat serious errors as vetoes rather than paying them away with a time saving. For example **assume** p=8%, r=70%, f=6%, q=40%, S=25 s, c=5 s and h=3 s: net **−0.162 seconds/message**. The allowed false-positive rate is only around **3.8%** at break-even. Under the same assumptions at p=20%, the result is **+0.316 seconds/message**. These numbers are derived examples, **not estimates**. The reproducible 243-row sensitivity table deliberately lets the sign change. The question is whether a high-consequence use case can independently supply credible estimates, not whether a convenient point estimate can be made positive.

**Measure overtrust as well as satisfaction.** A separate [controlled decision-aid experiment by Zheng et al.](https://arxiv.org/abs/2611.01087) found that clarification increased perceived understanding, but participants were also more likely to accept erroneous suggestions unchanged. The setting is not translation, so do not import the effect size. It motivates measuring copied-without-review and retained errors, not simply how helpful the prompt felt.

## What qualifies as genuine field and business evidence

| Step | Observable | Stop or change direction if… |
|---|---|---|
| Problem observation | Get consent; ask users about a concrete past post, record how they noticed ambiguity, what they did, what it cost, and cases where nothing was wrong. Sample routine alongside high-consequence messages. | Only hypothetical complaints or a single highly engaged community appears. |
| Controlled human comprehension | Lock the sender's open-text intent before rendering. Randomly assign one blinded variant per case, get recipient paraphrase before confidence. Preserve all assignments/withdrawals. Double-code, report agreement and corrected disagreements. | CG doesn't beat the strongest baseline on held-out families, or errors become more severe. |
| Workflow pilot | Counterbalance order for real time-to-send and repair observations; record clarification frequency, skip, abandon, invented details and moderation friction. Ask each role what delay they tolerate; track repeat at the next event. | Extra time/abandonment outweighs gains, true hostility gets softened, neutral messages get interrupted, or next-event reuse is absent. |
| Buyer validation | Speak to the actual organizer/budget holder. Compare current effort and substitutes; test a specific future, opt-in conditional pilot only after repeat. | Interest exists without practical use, owner or budget. Never report willingness-to-pay from a generic survey or aggregate market usage. |

Reporting ladder: **official documentation → public benchmark with synthetic text → model-only controlled experiment → consented recipient trial → real next-event reuse → actual paid commitment**. Each answers a different question; a stronger method does not automatically make findings cross-tier. A genuine, honest red-team result can favor a narrower scope, templates, or no product at all.
