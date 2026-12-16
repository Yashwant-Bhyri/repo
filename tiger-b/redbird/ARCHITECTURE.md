# TIGER architecture: Two readings, one choice, protected facts
## 双解对照、一次确认、关键事实核验

**Research decision:** do not ship “more context.” Keep the familiar translation workflow. Treat the absence of a reliably conveyed stance as a distinct state, and keep it separate from factual integrity. The proposed architecture tests a local, opt-in preview before sending; it is not integrated into a third-party platform. Only the structured comparison component is implemented.

| Unresolved bottleneck | Evidence → what it does not prove | Proposed design response |
|---|---|---|
| A plausible translation can hide opposite social intentions | [CULTURE-CMT](https://arxiv.org/abs/2611.02018) reports residual cultural failures with context. Our two small models each recovered **0/8** complete opposing readings under conservative scoring; an unresolved outcome is not a failure counted as success. | Explicitly test whether two plausible readings would produce materially different recipient-visible actions or tone; never treat one smooth sentence as own evidence of confidence. |
| Giving more context changes wording and can inject facts | [CSM-MTBench](https://aclanthology.org/2026.findings-emnlp.386/) documents model differences in informal language and style. Our S07 relevant context introduced a subtitle script and editor recipient. P was shorter and constant across the pair, so the present result does not isolate relevance alone. | Select lean, consented context with span pointers; compare facts in candidate renderings with separately confirmed fields, not free-text self-reports. Test independently matched neutral and swapped contexts on a new cohort. |
| Clarification can burden or over-reassure the human | [Controlled decision-support experiment](https://arxiv.org/abs/2611.01087) found increased reliance on some erroneous answers after questions; it is not translation evidence. Actual TIGER latency/behavior unmeasured. | Budget at most one optional private question for consequential disagreement. No prompt for cosmetic fluency or irrelevant context. Offer skip, original, or a faithful ambiguity-preserving draft; do not imply that answering guarantees correctness. |
| Live chat is not one uniform product | [Weverse already previews translations](https://weverse.io/notice/30429); [Google already provides contextual alternatives](https://blog.google/products-and-platforms/products/translate/translation-context-ai-update/). | Do not pitch preview, asking a question or adding context as new. Compare against native translation plus template/moderator. Distinguish fast fan chat from higher-consequence announcement review. |

## Components and contract

```text
Original + consented local context
      │
      ▼
Snapshot and scope ─────► Original retained, revision-locked
      │
      ├──► Meaning lane: base draft → two plausible readings → conflict check
      │        │
      │        ├─ low consequence + no material contrast → plain preview
      │        ├─ consequential disagreement + useful answer → private A/B/skip once
      │        └─ still unclear + high consequence → hold for human review
      │
      └──► Fact lane: explicit sender fields + reviewer fields on current revision
               ├─ missing, stale, different, or unconfirmed → needs manual review
               └─ matched fields only → may preview; meaning still unverified
      │
      ▼
Revision-bound preview of source and selected draft → user copies or decides
No automatic posting, no remote archive of the thread, no permission to send
```

1. **Input contract.** Keep exact source, language pair, opt-in context scope, opaque draft revision and any **explicitly selected** protected field groups. Keep private prompts invisible to the recipient. Start with current message and at most a small allow-list of relevant preceding spans; no profile inference, identity guesses, channel scraping or entire conversation. Context selection or a model-extracted field may produce a suggestion for review, never a sender attestation. Switching draft or original invalidates the old attestation and preview.
2. **Meaning lane / contrast-evidence pilot.** Ask the translator for two distinct plausible **speech acts**, not superficial paraphrases, with support from user-authorized spans. Examples: genuine compliment vs criticism, affectionate tease vs hostility. Draft each in English under an instruction not to copy contextual facts into the message. A critic or separate interpretation probe asks whether each English candidate actually reveals the claimed distinction. Reject pairs that differ only by punctuation or rely on invented context. Two plausible candidates are still correlated hypotheses, not a calibrated probability. On uncertain direction prefer reversible rendering.
3. **Policy lane / ask or abstain.** One human decision at most. Ask only when alternate readings are both plausible, a wrong automatic choice matters, and the answer will change the visible candidate. Do not ask the reader to guess what the sender meant. Prefer a neutral, parallel question such as **“Is this genuine praise, a criticism, or neither?” / “这是真心夸奖、在批评，还是都不是？”** plus **Skip**. Treat “neither,” timeout or skip as an explicit abstention; preserve the original and a faithful literal draft where appropriate. Prompt choice/order can bias answers; randomize order in testing and include free correction.
4. **Fact lane / safe refusal.** Deadlines including strictness/time zone/exclusions, explicit recording permissions, and counts are independent gates. The **implemented** offline check compares human-attested declared fields whose digests match current drafts; it does not read or verify translation semantics. Unknown, unsupported, stale and conflict block automatic readiness. A future authenticated review event must bind actor, source/draft revision and expiry. A positive structured result never licenses copying an unrelated draft and never authorizes a send. No automatic posting or cross-session memory by default.
5. **Preview and minimal measurement.** Show original, draft, optional uncertainty and only the author-approved content. A public tooltip explaining a joke can alter it; make any “tone not clear” label private or an explicit sender choice. Use locally logged event types and blocked reasons, not text, if the team later approves consented telemetry. By default, leave no conversation logs behind. Native translation and manual copy stay untouched on the quiet path. Initially use an opt-in button with one optional local call and no remote inference by default; a 2-second cancel point is an engineering target, not a latency measurement. Distinguish lead-time, wrong facts, extra clarifications and abandoned sends.

### Novel proposal to test, not patent or first-to-market claim
**Closest prior art:** [Zhang and Choi, Findings NAACL 2025](https://aclanthology.org/2025.findings-naacl.306/) already evaluate when to clarify during machine translation under a question budget, on English–French contrasts. Their simulations are not a trial of Mandarin fan chat. [Mohammed and Niculae, Findings EACL 2024](https://aclanthology.org/2024.findings-eacl.113/) already analyze correct versus random context. [Qian et al., EAMT 2023](https://aclanthology.org/2023.eamt-1.13/) already use human evaluation to study emotion errors in Chinese–English machine translation. [Robertson and Díaz, FAccT 2022](https://doi.org/10.1145/3531146.3534638) describe difficulty spotting fluent errors in translated role-play chats. These works rule out broad originality claims about context, clarification, tone evaluation or preview. The specific proposal is the combination below, tested as a workflow at a fixed interruption budget, not a new inference algorithm.

**Counterfactual disagreement with a separate fact ledger.** A clarification is justified only by a specific pair of recipient-visible interpretations with different consequences, not model confidence or a vague request for more context. Separate sender intent confirmation from invariant factual review. Leave ambiguity intact when it is harmless or when the sender chooses not to disambiguate. To challenge even this: prototype an **optional after-send repair card** instead (speaker can privately clarify if a user asks). That alternative changes less and may beat pre-send interruptions on low-stakes chatter. Do not use it as fallback for high-impact dates/consent. Compare both to a native preview and a bilingual template; do not frame one deliberately weak alternative to assure a win.

### Engineering and research gates
- **Done:** published evidence tiers, two fixed synthetic model matrices, external cross-product observations, independent AI output annotation, offline structured guardrail 12/12. The guardrail blocks three exact S07 drafts only given truthful synthetic reviewer declarations. It cannot confirm those declarations.
- **Next private, no-preregistration claim:** freeze fresh length/register-matched placebo pairs and swapped contexts after independent review; test the critic’s discrimination on the two different recipient-visible candidates, under conflicts and sparse cues. On a fixed corpus, report harms/misses, not just mean accuracy.
- **Feasibility:** test plain baseline, context-only, targeted clarification and optional after-send repair with consented sender-confirmed intent, randomized blinded recipient paraphrases and real timing. Keep candidate display identical when measuring translation; evaluate UI utility separately. Guardrails: no newly changed date/negation, permission, quantity, threat or material invention; count false prompts, skipped questions, delay, repair effort and abandonment for both parties. No participant-level engine assignment leakage. Break-even sensitivity is a scenario model; wait for observed burden before setting thresholds.
- **Stop:** if targeted clarification is no better than a template/reviewer on held-out families, increases critical errors, or participants routinely skip without returning, keep the baseline. Do not deploy from the fixture set.
