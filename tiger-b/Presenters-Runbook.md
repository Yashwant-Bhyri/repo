# TIGER B — Yash’s 10-minute run of show
Use slides 1–2, then 3–5, then 6–8. Slides 9–10 are defense/backup. Let the master deck keep the team order; this is your component. The eight core slides explain each point without relying on notes. The notes and timings below help you speak without reading a paragraph off the screen.

## 00:00–03:00 | Method and fieldwork → D / the D presenter
**0:00–0:35 | Slide 1.** “I’m Yash. My role is to study the existing translation workflow. What I bring is systems testing: start with a specific case, follow it across handoffs and check where it changes. My question: can a translation get the words right and the intent wrong?”

**0:35–1:40 | Slide 2.** Use the shared B/D sketch. At Xinyuan, one way to investigate a possible jam or damaged parcel was to inspect the transfer between stages. In our problem, the four checkpoints are what a sender intends, what they type, what the model returns and what the recipient understands. Point to the split between translated words and interpretation. The visit suggested a way to trace failures; it did not measure translation.

**1:40–2:40.** Introduce a Mandarin-speaking fan and an English-reading livestream recipient. A nickname may be an in-joke to its sender and sound like mockery to a stranger. That is a measurable difference in inferred meaning, not just a question of grammar. Introduce the RQ1 obligation: find a baseline that isolates the effect of context rather than switching engines.

**2:40–3:00.** “the D presenter, I’ve mapped the handoff where the meaning could change. Can you trace a hypothetical jam at that transfer point before we move on to the translation case?”

中文提示：我负责研究现有流程。物流考察启发我们检查交接点。文字译对，不代表接收者理解了原意。请 D 接着讲实际困难和后果。

## 20:00–24:00 | Evidence and controlled comparison → C / Han
**20:00–21:10 | Slide 3.** Weverse’s own instructions provide checkable evidence of a workflow already used in industry. Eligible members can type a message, pick a language, preview and send it. The app can copy the translated text; the preview isn’t directly editable. This isn’t evidence that Weverse translated our examples incorrectly. It is the product reference, not our experiment’s control.

**21:10–22:15 | Slide 4.** Explain three independent sources without reading every number: large multilingual benchmark shows evaluation difficulty; a smaller Chinese–English context benchmark gives reason to test context; a separate slang study demonstrates a controlled setup. Explain that none measured these TIGER users. Commercial products already offer more context in other settings; the specific research question is whether a pre-send question is worth the interruption.

**22:15–23:40 | Slide 5.** Turn three fingers into A/B/C. A sees only the source. B sees the preceding thread and relationship cues without an explicit intent label. C also sees confirmed intent, simulated in the synthetic fixtures. Use one engine, fresh sessions, same output display, and never show a recipient two variants of the same source. Measure recipient understanding before revealing the case label. Keep neutral and explicit-hostility controls.

**23:40–24:00.** “To our C presenter, the missing piece is a sender label collected independently and a recipient interpretation collected blind. How will you get those without telling participants the answer?”

中文提示：Weverse 是产品参照，A 才是实验基线。B 加自然语境，C 再加发送者确认。模型和展示方式保持相同；请 C 说明盲测。

## 31:00–34:00 | Findings, baseline and decision → D / the D presenter
**31:00–32:00 | Slide 6.** Invite the room to interpret “你可真厉害啊” before showing how it can be praise or sarcastic after different cues. Say that “Oh, great job” can still be heard as sincere. This discussion is not a blinded test; don’t record it as one.

**32:00–33:00 | Slide 7.** Eight legacy pairs changed wording, one only punctuation, three did not change. Separate that from the nine new MyMemory requests: the two opposite contexts for praise/sarcasm returned the identical final line; two nickname lines changed. The ordinary timing control stayed the same. Neither comparison measured reader accuracy. Do not say that the app changed its model prompt; the API translated a literal prefix plus source.

**33:00–33:43 | Slide 8.** Recommend default translation with a single optional private check only when the possible misreading is consequential and cues do not resolve it. Keep the original and a skip path. Propose a blind test before deployment. Report when it fails, including invented details, softening hostility and wasting time on ordinary messages.

**33:43–34:00.** “the D presenter, the next choice should depend on which misreads people actually encounter and how much repair they take. Over to you.”

中文提示：词变了不等于理解变好。默认保持；只在可能造成明显误解而自然语境不足时，请发送者确认一次。请 D 补充真实影响。

## Defense prompts
- **Is it proven?** No. We have documented workflows, offline comparisons and independently captured real service outputs on synthetic inputs. We need blinded human outcomes.
- **Why not default to the best model?** First isolate the effect of context using the same model. Add a model comparison as a separate experiment.
- **Could extra context make it worse?** Yes: unnecessary intensity, invented affiliations, or masking a genuinely hostile message. That is why the study has harm and neutrality controls.
- **Does C prove a realistic workflow?** No. In the synthetic set it is an oracle-like diagnostic. Real C requires a sender confirmation and a measured burden.
- **Why Weverse and MyMemory?** Weverse is the documented commercial workflow; MyMemory is a separate observed service-response spot check. Neither is the controlled same-model baseline.
- **What do you need from the panel?** A decision on the baseline and permission to organize consented blind screening, not an endorsement of deployment.

## Discussion record (complete in the team meeting)
Date, participants, decision owner, proposed baseline, one plausible alternative, major objection, decision or deferral, evidence still required, review owner and due date. Do not mark the decision agreed before the team agrees.
