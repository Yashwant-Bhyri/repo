# TIGER / Group 7 / Milestone 1
## Responsibility B — Yash: existing workflow and optimization
## B 组调研任务：现有流程与优化

**16 December 2026 | Track 1 → N | RQ1**  
**Decision for the group:** Adopt same-model, text-only translation as the experimental baseline. Test whether natural context helps before introducing a private, optional clarification. Do not select or claim a winning product yet.  
**小组建议：**用同一模型的纯文本翻译作为实验基线；先验证自然语境的作用，再考虑是否需要私下向发送者确认一次。当前不选定获胜方案，也不声称效果已得到证明。

### 1. Target user and problem / 用户与问题
A Mandarin-speaking fan writes a short message in an international livestream chat and an English-reading recipient interprets it. The failure of interest is **pragmatic mismatch**: words may be intelligible, yet the reader infers the wrong tone, relationship or communicative intent. Start with nickname, praise/sarcasm and teasing/hostility contrasts. Timing or logistics messages are controls, not optimization targets. We do not yet know the real-world frequency or severity of these errors.

目标用户是国际直播聊天中的中文发送者及英文接收者。研究的问题是**语用意图不一致**：译文可能读得懂，但接收者误判语气、关系或沟通目的。先检查昵称、夸奖与反讽、调侃与敌意；普通时间问题作对照。真实场景的发生率和严重程度仍待调查。

### 2. Fieldwork method and workflow / 考察方法与流程
```text
Sender's intent → Original short message → Translation preview → Recipient interpretation
发送者的意图 → 中文短消息 → 翻译预览 → 接收者的理解
```
At Xinyuan, the transfer between conveyor stages provided an analogy for where to look for potential failure. No parcel-failure measurement or effect on translation follows from the analogy. B/D can share this sketch and investigate the handoff differently: B traces the translation interface; D records consequences and repairs observed by people.

信源考察启发我们检查传送阶段之间的交接，而不只看终点。这是方法类比，不能证明实际发生包裹损坏或译文失真。B 与 D 共用流程图：B 检查翻译流程，D 记录实际后果和修复行动。

### 3. Commercial comparison and evidence / 产品对比与证据
| Source | What was verified | What it cannot establish |
|---|---|---|
| Weverse Quick Translation, official notices [1–2] | Eligible Digital Membership; type → select language → preview → send; displayed translation not directly editable; up to 15 languages; app Copy, unlike desktop. | No direct member test, proprietary model information, or platform-specific error rate. |
| MyMemory public service [3] | Nine successful synthetic requests: four text-only and five with a preceding line. Same final line for the praise/sarcasm contrast; two nickname variants changed wording; timing control stayed unchanged. | No instruction-following comparison, no human outcome and no claim about Weverse. |
| Google Translate, official announcement [4] | Context and alternatives are already commercial feature territory; relevant comparator for novelty. | No mainland or device availability claim and no direct testing for this brief. |
| Weverse Magazine interviews [5] | K-pop translators and a fan describe why individual word choices matter. | Editorial artist-to-fan context, not a live-chat sample or interaction latency estimate. |

行业资料证明这个流程已经存在，并说明措辞为何值得研究；不能单独证明用户误读的频率。实测 MyMemory 与文档研究 Weverse 是两种不同的证据。

Academic corroboration: Zhao et al. [6] report 10,915 examples across five Chinese-source directions and evaluation of more than 20 models; variability in slang and style motivates evaluation beyond literal fidelity. Wu et al. [7], a preprint, report 572 manually verified Chinese–English examples; additional context often helped tested configurations but did not eliminate errors. Their judgment procedure is not a study of our target readers. Bennett [8] studies 1,087 synthetic slang items across three source languages and ten systems, a methodological analogy, not validation of sender intent.

### 4. What we actually ran / 已完成的测试
**Legacy exploratory ChatGPT comparison.** 12 constructed cases (24 outputs), one conversation, prior chat identified its model as GPT-6.2. Exact runtime settings and independent session controls were not recorded. Re-sorting the displayed pairs gives eight wording changes, one punctuation-only change and three unchanged outputs. The original AI quality labels are not outcome data. Some contexts reveal the expected affect; a phrase such as “My adorable little piggy” adds intensity and possession. Preserve the qualitative examples but do not claim a success rate.

**Independent external spot check.** A separate worker sent nine anonymous requests containing only synthetic fixture text to MyMemory on 16 Dec 2026 at 05:02–05:03 UTC. All returned HTTP and API status 200. Exact inputs, returned translations and model-label limitations are in `external-spot-check.json`. This is newly collected service-response evidence, not human testimony. MyMemory translated the context prefix too; the comparison isolates the final displayed line, not underlying model reasoning.

| Case | Text only | With a preceding line | What we can say |
|---|---|---|---|
| 小猪宝宝 | Baby Pig | Piggy Baby / Little Piggy | Both constructed contexts changed the final line, but the difference does not establish a correct interpretation. |
| 你可真厉害啊 | You're really good. | You're really good. / You're really good. | The contrasting situations did not change surface wording in this check. |
| 直播几点开始？ | What time does the livestream start? | What time does the livestream start? | Neutral timing control preserved. |
| 你这个笨蛋 | you idiot | Not tested | Top exact-memory match; not comparable as a pure model output. |

两组证据均未测量接收者理解。旧结果的 8/1/3 只统计字面变化；外部测试的 9 次请求全部成功，但不证明译文质量提升。

### 5. Confirmatory design and decision / 验证设计及决策
Hold model, fixed instructions, display and source constant. Use fresh stateless sessions, preserve exact prompts/outputs and record provider/model ID, revision if visible, settings and UTC; mark unavailable metadata unknown. A = source only; B = earlier messages and natural relationship cues without tone/answer labels; C = B plus sender-confirmed intent, or explicitly scripted intent in synthetic cases. C is diagnostic, not equivalent to deployable automatic behavior. Keep recipient-visible context identical when comparing rendered outputs. Include matched identical-text/opposing-context cases and neutral plus explicit-hostility controls. Collect recipient free response before revealing labels. Record separate sender input time, reader time, actual clarification/repair rounds and factual/tone additions; report unscorable and missing separately.

- **H1:** B improves intent alignment over A on ambiguous cases. **Question:** Does it still help without explicit emotion cues?
- **H2:** C can outperform B when natural evidence is insufficient. **Question:** Does an actual sender confirm reliably and accept the additional interruption?
- **H3:** Extra help can worsen otherwise adequate output. **Guardrails:** No material new facts, no masking hostility, no unnecessary prompts on neutral controls.
- **Decision:** Preserve default until blinded benefit survives these checks and observed burden fits both groups' interview-derived limits. Provide preview, skip and original text; no automatic sending. A small screen supports redesign or a larger study, not adoption.

固定同一模型及其可见版本、指令与接收者展示；用独立会话生成 A/B/C。先锁定真实发送者意图，再让盲测接收者自由作答；两名评分者独立评分。若新增语境未改善理解、掩盖敌意、改变事实或增加不可接受的负担，则保留默认流程。本轮没有真实人类结果。

### 6. Ownership, rubric and review / 分工、评分标准、评审
| Role | Deliverable and link to B | State |
|---|---|---|
| B / Yash | Workflow and diagrams, official documents, original/translated pairs and settings, justified baseline, deck and scripts. | Prepared. |
| C | Elicit sender intent before translation and log blind recipient interpretations against stable case IDs. | Protocol ready; no data collected. |
| D | Record actual misunderstanding, consequences and repair actions on the same IDs. | Field form ready; no incident invented. |
| E / teammate E | Review B’s settings, case balance and one alternative explanation. | Independent AI review is complete; formal teammate E review pending. |
| F / teammate F | Compare benefit with burden; B reviews F’s decision method. | B’s provisional review here; no F draft or teammate approval observed. |

**B → F review:** Use eligible-case denominators; separate severity from frequency and report ambiguous cases versus controls. Record sender and reader time separately, along with real repairs saved, privacy friction and abandonments. Familiarity or self-selection could explain faster resolution; matched blind comparison reduces that confound. Avoid double-counting repair savings; run a sensitivity check on the burden tolerance found in interviews. No numeric ROI or timing threshold is claimed.

**Rubric evidence boundary (01–08):** 01: primary product docs, academic sources and independently logged service responses. 02: plausible need plus real stakeholder accounts; direct local interviews and incidence remain open. 03: target audience and specific intent mismatch defined. 04: controlled baseline and proposed direction based on evidence, for group decision. 05–06: complementary A–F responsibilities are documented; this does not prove that B recruited the team. 07–08: discussion prompts and timed speaking sections are ready; actual leadership, delivery and responses must be observed. Do not represent these as already done.

**Proposed decision question for the group:** Should we lock A as the baseline, ask C/D to recruit and gather consented cases, ask E to check bias, and ask F to set the burden question before testing? Record objections and decision owner, not inferred votes.  
**待决议：**是否确认 A 为基线，由 C/D 收集经同意的案例，E 独立检查偏差，F 在测试前确定如何询问可接受负担？记录分歧与负责人，不预设批准。

### Sources / 资料
1. [Weverse Quick Translation, 29 Sep 2025](https://weverse.io/notice/30429)
2. [Weverse PC Quick Translation, 11 Dec 2025](https://weverse.io/notice/32361)
3. [MyMemory API specification](https://mymemory.translated.net/doc/spec.php) and [usage limits](https://mymemory.translated.net/doc/usagelimits.php)
4. [Google Translate context and alternatives announcement](https://blog.google/products-and-platforms/products/translate/translation-context-ai-update/)
5. [Lee Heewon, The world of K-pop translators, Weverse Magazine](https://magazine.weverse.io/article/view/688?lang=en)
6. [Zhao et al., Benchmarking Machine Translation on Chinese Social Media Texts](https://aclanthology.org/2026.findings-emnlp.386/)
7. [Wu et al., CULTURE-CMT, preprint](https://arxiv.org/abs/2611.02018)
8. [Bennett, Synthetic Slang Generation for Benchmarking Machine Translation](https://aclanthology.org/2026.wmt-main.3/)

**Release boundary:** No raw personal messages, private collaborator URL, participant records, invitations or team sign-offs. This file is ready to copy into the team’s M1 document. No Yuque upload is claimed.
