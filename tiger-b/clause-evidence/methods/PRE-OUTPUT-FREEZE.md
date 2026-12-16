# TIGER clause trial: pre-output freeze receipt

**Admitted plan only.** No continuation scores, generated English, reader observations or network/paid model execution are part of this receipt. Two nonauthor bilingual reviewers independently screened the complete 12 synthetic cases and approved the final exact pin. Their reviews concern the fixture meaning, not model accuracy or human translation evidence.

| Artifact / input | SHA-256 |
|---|---|
| Cases: `CLAUSE-CASES.jsonl` | `bbc23e5c6351d4ed5e48302bded9212958eafda69d4fdced3639c48ad13fddbc` |
| Plan: `FULL-CONTINUATION-PROTOCOL.md` | `bcddbe13c7dd49a4b691b26756598797f15b1c8bf6c41bb6849048094a5da5c8` |
| Hand-marked protected phrases: `PROTECTED-SPANS.json` | `a149642eebeb3896a672294292efdbb2c96e8f18ede655edee9118ededbe41b3` |
| Composed token rows and protected coordinates: `QWEN15-PREFLIGHT-ROWS.jsonl` | `75b32f4a7519fae54127c3485401b87ee3bbf0484fe8848e5e820b2fdf291f4a` |
| Mechanical report: `QWEN15-TOKENIZER-PREFLIGHT.json` | `8dcdfbf99c22558a8823740c6650a098c060eb7bc5f868dd88521b0645ae32d6` |
| Preflight code: `tokenizer_preflight.py` | `296c3595eea7f19570fbb8d5e739e60b191332c067e9e2bcdf7d4c8dea3cec14` |
| Local Qwen2.5 1.5B Q4_K_M weights | `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e` |
| Local vocabulary-only tokenizer binary | `b250c7af88c58c2f8b225139d5661dbdc431dd0ffd7f427e755e8bdc0b60aeca` |

The initial authored fixture pin (`7b990a65934b2f226c1f879fbf9710e08641a2c2ebf0840b8247902254343324`) was held without inference after independent bilingual review: same-day deadline omitted, currentness confused with validity at the action time, field staff confused with a coordinator, room total made to sound like a portable per-room entitlement, written approval omitted, and the staff recipient broadened in the hold. Two intermediate pins (`6ba930f7f307fba4a28e2a1d6c715644d997acdff3492ef83272cbb08d081a91`, `3328fe2761294df76796683f35d511ce382dd6a3dd4de174d16077284d6c9c7a`) were corrected before inference: make the exact question and expiry visible and don't turn “on the partner channel” into “the partner channel does it.” The final `bbc23e5c…` revision was accepted separately by each reviewer. C02 now supplies the implied fifth/seventh consequence, C10 intentionally remains exploratory tone, and both hold references are intact.

152 prompt/full-sequence and 40 isolated-token-piece operations used vocabulary-only loading. All composed candidate inputs were exactly equal to prompt IDs followed by candidate IDs. The protected text offsets map through the exact token pieces and are 0-index continuation coordinates, excluded from prompt messages. There are 32 prompt-context rows: 30 reversal views and two generation-only holds. All four development and four of five factual test reversals meet the predeclared mechanical length/contrast gates. C05 first pair differs by three tokens, beyond the two-token filter, so retain it only in the unmatched likelihood sensitivity (and keep its two actual free-decoding cases in the full factual denominator). C10 is separately diagnostic and also fails the length filter in one pair; no denominator is changed after scoring.

The engine owner still independently verifies the live native template and token IDs, model capability and full-sequence likelihood calculation on unrelated smoke data before scoring. Scalability, paid-provider performance, improved translations, and whether a patch works remain untested here.
