# TIGER M1 · B | Translation study kit / 翻译试验包

**Question.** When does the English a creator sees preserve a Chinese viewer’s intended social act? Compare the same message with no context, with the preceding situation, and with an explicit statement of intent. This kit is **not** a measurement of Weverse.

**问题：** 不提供语境、提供上文、补充发送者意图，这三种方式是否改变主播对同一句弹幕的理解？这是一套合成材料，不是对真实平台的准确率评测。参与者只看一份英文材料，不看原文、分组、意图或答案。请勿公开真实答卷。

## What is already here

- `pilot.csv` transcribes the **12-case** illustrative table from the earlier project exercise (16 Dec 2026), not its earlier eight-row draft. ID order, spelling and punctuation preserved; Markdown escapes removed. T = text only. I = informed by short descriptions that often **state** intent. The 24 English strings came from a single ChatGPT conversation. The earlier exercise names GPT-6.2; model identity, parameters and independent calls cannot be confirmed from that exercise. Its 6 possible gains, 5 similar cases and 1 possible overreach are the same AI’s labels, **not** judgements from people.
- `pilot_packets/` contains two **rehearsal** forms. P01 and P02 each give 12 messages (6 T, 6 I), with opposite assignments for each case. The three pairs with identical English are intentionally retained. The retrospective pilot is not the new A/B/C experiment.
- `cases.csv`: B01–B12 keep the original messages and add newly written prior situations. B01x, B04x, B06x and B09x change the situation and intended reading, **not the source text**. B07/B08 test unnecessary intervention for routine praise/questions; B11 tests whether a genuine insult is incorrectly softened. The snippets and intentions are synthetic, not actual chats or participant statements. Even a natural-looking prior turn may contain strong clues.
- `scoring_key.csv` is for the investigator, not recipients. Its target interpretations are constructed scenario anchors, not observed ground truth. Keep the form key and this file separate from recipients. A public repository is **not** a secure blind. Generate private forms using a different seed and recruit people who have not seen the stimuli or deck.
- `prompts.csv` is the proposed complete A/B/C design; `run_template.csv` is intentionally **blank**. Neither contains a new provider run or human data. The generator is offline and never contacts a service.

### Recomputed from the prior 12 pairs

| String comparison | Cases | Count |
|---|---|---:|
| Unchanged | B07, B08, B11 | 3 |
| Only a final exclamation mark added | B12 | 1 |
| Different English word sequence | B01–06, B09–10 | 8 |

Compare exact strings first, then compare the ordered lowercase alphanumeric runs with Python `re.findall(r"[a-z0-9]+", text.lower())`. See `test_build.py`. A punctuation change can matter to tone; a word change does **not** establish improvement. B03 changes wording while preserving apparent humour. B05 risks trading literal marriage for awkward explicit fan terminology. Ask a reader; do not score by string match.

## Reproduce or prepare a run

In this directory with Python 3.9+ (standard library only):

```sh
python3 -B test_build.py -v
python3 -B build.py --out ../fresh-design
```

A fresh destination is required; the builder refuses to overwrite a directory. With the default seed the pilot forms, prompts and run template match the checked-in files exactly. Pass `--seed YOUR_OWN_RANDOM_LABEL` to vary opaque item IDs and order; save the label with the private study record. IDs are join keys, not secrets.

| Condition | Information preceding the message | Comparison |
|---|---|---|
| A | None | Text-only reference |
| B | `context_zh` | B versus A: added situational cues |
| C | Same context plus `intent_zh` | C versus B: value of an explicit **simulated** intent |

All conditions share the exact instruction in `build.py`. Use only the `prompt` cell, not a row, not the investigator’s key. C describes intent in Chinese rather than supplying a target translation. It is an information-rich comparison, not a test of whether senders will confirm or how long confirmation takes. A full workflow test must measure that effort separately.

1. Choose one approved model/version, fixed settings and an empty independent session for each **distinct** prompt. Record the date, model, options, prompt IDs, failures and raw replies privately. Use no other context and no cherry-picking. No paid calls are required to use the supplied rehearsal forms.
2. There are 12 × 3 = 36 core cells and 4 × 3 = 12 stress-test cells. The four repeated A inputs reuse their core IDs and outputs, leaving **44 unique inputs for 48 cells**. Deliberate A reuse controls sampling noise; it is not independent replication. If running multiple draws, separate the entire run and its outputs by draw. Treat source families as clusters, not 16 independent messages.
3. Copy `run_template.csv` outside the repository. For each `prompt_id`, paste the raw single English reply in `translation_en`. If a response is missing, nonconforming or spreadsheet-unsafe, preserve the raw value outside the repository, log why it failed and review before continuing. Do not silently substitute an illustration. Treat imported CSV cells as text.
4. Create new packets only from complete outputs:

```sh
python3 -B build.py --responses ../completed.csv --out ../new-packets --seed YOUR_OWN_RANDOM_LABEL
```

Six packets R01–R06 each present 12 different source families, four messages per condition and two reversed settings. Across a six-person block each ordinary cell appears twice; each of the two settings in a matched family appears once per condition. This is coverage, **not** a sample-size or power claim. Repeat complete blocks as resources permit. Report the 12 core scenarios and four stress variants separately; pooling raw replies would overweight ordinary scenarios. No single reader sees the same source twice.

## Hand off to the research team

Use the [field protocol](../validation/README.md) for recruitment, consent, scoring and missingness.

**C / moderator.** Obtain consent first, including notice of potentially insulting language; allow skipping or stopping. Randomly allocate one unused packet in a block per reader (two for pilot, six for A/B/C). Share **only** that `recipient_NN.csv` or read out its English items one at a time. Do not send a repository link, complete archive or operator key. Prompt neutrally: *“Imagine this just arrived in your livestream. What do you think the sender was trying to communicate?”* Ask *“Which words led you there?”* only after locking the first response. Accept *“unclear.”* Record verbatim first interpretations by `item_id`, without names or handles. Keep skips distinct from “unclear”. No unconsented recording or publication.

**E / review.** Before revealing conditions, have two coders independently compare first interpretations against `intent_en`, allowing paraphrases. Record match, partial, conflict, unsure or unscorable independently. Preserve disagreements; use an adjudicator and mark unresolved cases unscorable. Have a bilingual reviewer check `preserve_en` separately. The moderator can prepare a blinded coding view by joining `item_id → case_id → intent_en` privately, assigning fresh response IDs and suppressing all but the reference and interpretation. Do not infer the sender’s real intent from these synthetic anchors.

**B / analysis.** Freeze coding, then join on `item_id` using the matching `operator_key.csv`, never row order. For repeated readers, keep anonymous reader IDs as well. Report M / (M + P + X + U) by condition, with N counts by reason. Give raw counts per case. Check if B improves over A, C adds anything over B, or intervention distorts a control. Compare reversed settings for each matched message. If results are mixed, report that rather than adopting universal rewriting.

**D / F.** Separate synthetic misreads from actual breakdowns and costs. Collect real examples and time or clarification rounds only with permission. Real user outcomes, team approval and named peer review remain unverified until documented.
