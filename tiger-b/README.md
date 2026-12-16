# TIGER / Milestone 1 / Responsibility B

Yash’s submission on the existing Mandarin–English fan-chat translation workflow and how to test selective contextual assistance. Start with **M1-Research-Delivery.md** or the PowerPoint. **Presenters-Runbook.md** follows the exact three speaking slots. The eight core slides are followed by two backup slides.

| Artifact | Use |
|---|---|
| TIGER-B-Research-Brief.pptx | Editable 10-slide presentation and notes |
| M1-Research-Delivery.md | Bilingual, paste-ready M1 research submission |
| Presenters-Runbook.md | Speaking cues, timing, handoffs, Q&A and blank decision log |
| external-spot-check.json | Sanitized inputs and exact text responses from 9 live public requests |
| experiment/ | 12 original pairs, 16 synthetic scenarios, 48 planned cells, reproducible prompts and blind packet builder |
| validation/ | Bilingual participant cards, operator protocol, scoring, C/D/E/F review handoff |

## Verify or run
1. For a no-network integrity check, run `cd experiment && python3 -m unittest -v test_build`.
2. Existing pilot packets test the usability of the worksheet, not translation quality. For a genuine comparison use the pre-registered A/B/C workflow in **validation/README.md**.
3. Give participants only their individual recipient material. Do not send the full repo, generated prompts, operator key or grading criteria before data capture.
4. Save consented human records only in the team-approved restricted store, never in this artifact or a public GitHub repository.

## Evidence boundary
Nine service responses on constructed inputs were run and logged. The earlier ChatGPT exercise was illustrative. No independent human reception data, formal teammate E sign-off, Weverse-admitted session, or Yuque submission is represented as complete. The reproducible study fixtures intentionally ship with empty result fields. This package contains no collaborator links, tokens, private messages, or personal participant data.
