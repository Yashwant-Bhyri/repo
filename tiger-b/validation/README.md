# Does the reader get the point? | 接收者读懂本意了吗？

**Group 7 · TIGER · B / RQ1 · proposed field protocol, not results**  
**先记录本意，再独立询问读者；两次记录锁定后才揭示条件。**  
Record the sender’s intent before translation. Ask a reader who has not seen it. Reveal the condition only after scoring.

Our primary question concerns Chinese-language fan or creator messages translated into English. Does supplying **background the sender could actually provide** improve first-read understanding enough to justify the extra work for both parties? A smoother sentence alone is not a win.

## Choose the right run

For a real session, [regenerate private packets with a new seed](../experiment/README.md) outside the repository. Public forms are for rehearsal only. Standardize the setting: “Imagine this just arrived in your livestream.” Ask about specific wording only after the first response is locked.

| Run | How to run it | What it can tell us |
|---|---|---|
| **Fast rehearsal** | Use [P01](../experiment/pilot_packets/recipient_01.csv) and [P02](../experiment/pilot_packets/recipient_02.csv). Randomly assign two different eligible readers, one packet each. Show one row at a time. Use [the reader card](reader-card.md) per row. If time is short, use the same preselected case subset in both packets, selected privately via the key. | Can readers answer without coaching? Do the paired historical drafts provoke different readings? T = text only. I = informed, potentially already containing the answer. A single reader per variant cannot establish an effect. |
| **Controlled test on constructed cases** | Once the fresh translations are available, use the six R01–R06 packets. Randomly assign one new eligible reader per packet without replacement in each block of six. Use the same display and instructions. Do not mix in P01/P02. | Tests sensitivity to context against the constructed [key](../experiment/scoring_key.csv). Six readers make one allocation block, not a power calculation. No real sender is represented. |
| **Sender-confirmed field test** | C recruits consenting adult Chinese-message senders and English readers active in similar spaces. Use separate H-series IDs. Obtain a [sender card](sender-card.md) before translation. B generates matched outputs in independent sessions. Within each case randomly assign distinct readers to A and B in equal numbers. Add a separate C reader group only if authorized. | Tests agreement with a real sender’s stated intent. Only linked actual interactions can establish real consequences or repair. A staged interpretation is not an incident report. |

No eligible participants? Rehearse the paperwork with empty cards. Do not count team members who have seen the key, model judgments or invented dialogues as independent readers.

## Run order | 操作顺序

1. **Agree on the rules.** Before collection, A and C confirm the study can proceed under the course’s requirements. Explain purpose, optional participation, potentially insulting examples, how data will be used, any external model processing, who has access, withdrawal route and deletion date. Get consent first. Anyone may stop or skip. No names, handles, private screenshots or unapproved uploads. Use neutral participant codes. Keep completed records and any contact key separately, off GitHub. Never send respondents the repository, slides or keys. 
2. **Freeze the reference.** For field cases, C asks the sender alone what they meant, checks the paraphrase back and records critical constraints before any output. Mark deliberate ambiguity or missing confirmation. Use only separately approved, de-identified facts for B. A second reviewer checks that those facts do not directly state the intended answer. If they do, revise before running or classify the item as an explicit cue. Do not rewrite the reference to fit a translation.
3. **Isolate the change.** A = ordinary text-only translation. B = same source plus relationship or event facts. C = same background plus an explicit intent cue, a diagnostic of what happens when the answer is available. Keep the tool, model version, target language, instruction, settings and number of attempts fixed except for the planned input. Log defaults that cannot be observed. Use a fresh session per prompt and retain failures. Never select the best output after seeing reader answers. Here A/B/C describe conditions, not team roles.
4. **Protect the blind.** The operator privately links each item to its case and condition. Check that no reader sees the same source twice, including any reversal. Randomize packet assignment before responses, keeping a private record. Do not reuse readers across runs. Readers see only the English message and a neutral item code. Remove labels, not substantive wording. If the output itself leaks a prompt or condition, log it. Do not show the source, relationship, reference, alternate translation, or other readers’ answers.
5. **Lock first readings.** C presents messages separately. Ask only “What do you think the sender was trying to communicate?” Record the first response before asking about confidence, clarification or action. Clarify a procedure, never the meaning. Record a skipped response differently from “I can’t tell.” D records real consequences separately from hypothetical next steps. Debrief after all responses are locked.
6. **Score, then reveal.** Use two independent coders and [the operator sheet](operator.md). Use a new opaque code for each response. Supply only the frozen reference and the open-ended interpretation, in random order. Withhold outputs, conditions, participant identities, confidence, consequences and each other’s scores. Preserve both scores. Resolve disagreements before joining to the operator key. A bilingual reviewer separately checks the English rendering against the source and essential constraints.

## What counts as a correct reading? | 评分标准

The unit is **one first reading of one message**. Judge the intended act, stance and essential target, not word overlap or how fluent the English sounds.

| Code | Decision rule | Constructed calibration example, not a response |
|---|---|---|
| **M · match** | Identifies the essential act and stance without a conflicting claim. Synonyms count. | For B04, “They’re criticizing the mistake by saying the opposite.” |
| **P · partial** | Gets part of the act but misses an essential distinction. | “They’re commenting on the person’s skill.” |
| **X · conflict** | Reverses the stance or asserts an incompatible intent. | “They’re sincerely praising the person.” |
| **U · unsure** | Cannot tell, or lists incompatible readings without choosing. | “It could be praise or criticism. I can’t choose.” |
| **N · unscorable** | No unique frozen reference, no answer, unusable exposure, protocol breach or unresolved coding. Record the reason. | The reader was shown both versions. |

**M alone counts as correct. P, X and U stay in the denominator.** A low-confidence correct reading is still M. Mark critical changes separately: invented facts, erased hostility, escalated abuse or invented intimacy. A correct guess does not excuse a harmful rendering. Before fieldwork, calibrate on examples outside the scored set.

## Measures and decisions | 指标与取舍

- **Primary comparison:** B versus A, never C versus A as evidence for ordinary background. For each condition show M / (M + P + X + U), N by reason, unique cases and unique readers. Repeat on cases with scorable readings in both conditions. For each such case calculate its B match share minus its A share, then average the differences giving each case equal weight. Report percentage points and the number of cases improved, tied and worse. If no comparable cases, report “not estimable.” Keep T/I, constructed A/B/C and real H-series results separate.
- **Missingness:** also show matches divided by all assigned, nonwithdrawn readings, including skips and failed deliveries. Report withdrawals only as permitted. If the direction of the comparison changes, pause. Repeated readings from the same reader or source are not independent replications. Describe small runs as exploratory.
- **Burden:** before exposure, F interviews each role separately: “How many extra seconds would still be worth it for a message like this?” / “为了这类消息，你最多愿意多花几秒？” Record zero, unknown and refusal distinctly. For a timed workflow, compare each person’s task with a comparable default task using a different matched message, balancing task order. Sender: start of entry to ready-to-send. Reader: first display to first interpretation. Exclude research instructions, scoring and survey entry. Report median extra seconds, range and count within each person’s predeclared limit by role. Report unknown or unmatched times. A prewritten context does not measure sender effort. Count one actual clarification question plus reply as one round, with unanswered questions separate.
- **Diagnostic checks:** isolate B07/B08 (plain praise and a factual question), B11 (deliberate hostility) and the four same-source reversals. Keep reversal results separate from the 12 core cases. A shared text-only rendering is not a second model run. If only C improves, investigate explicit confirmation; do not credit background alone. If B gets every ambiguous case “right” by making everything friendly, B11 and the reversals should expose it.
- **Proposed decision before seeing results:** advance to a larger replication only if the matched difference is positive, more cases improve than worsen, the all-assigned comparison is also positive, and there is no new critical reversal or deterioration on a designated control. For a field recommendation also require measured costs and a known limit for each role, with every measured participant inside their own limit in the pilot. If a cost exceeds its limit, simplify and retest. Missing cost evidence leaves feasibility open. No single block establishes effectiveness. These are conservative team decision rules, not user-derived cutoffs or statistical significance.

## Team handoff | 小组交接

| Owner | Hand over | Reviewer’s challenge |
|---|---|---|
| **B · Yash, workflow** | Source, translation pair, condition, settings, failures and case ID. Propose a same-tool text-only baseline. | **E:** could a word choice or ambiguous source explain the difference instead? |
| **C · stakeholders** | Private sender confirmation, reader’s locked first reading, eligibility and role-specific preferences. | **A:** does this sample represent the intended messaging situation? |
| **D · impact** | Case-linked interpretation, actual consequence and repair, with evidence level. | **C:** whose account is missing? One side alone means *possible misunderstanding*. |
| **E · cause** | Side-by-side evidence for lexical error, missing context, ambiguity or unresolved cause. Include a counterexample. | **D:** does the observed harm support this explanation? |
| **F · value** | Rank candidate situations using observed counts, severity, both parties’ costs and actual rounds. | **B:** would the same situation still rank first if the sender had to supply every fact? |
| **A · scope** | Consolidate competing proposals, limitations and the next test. | **F:** what evidence would change the selected priority? |

The group chooses the focus after review. The nickname is an illustration, not a predetermined winner. Use the decision record at the end of [the operator sheet](operator.md).
