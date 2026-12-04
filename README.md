# CAIN-42 — the economics of frontier ARC evidence

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

A measured answer to "how much should I put on the key?" from a real Sonnet 5.5 run that ran out of credit.

## Measured

| Metric | Value |
|---|---:|
| Attempted | 150 |
| Answered | 68 |
| Credit-blocked | 82 |
| Spend | **$1.611858** |
| Cost per answered task | **$0.0237** |
| **Projected full 400** | **≈$9.48** |
| Mean input / output tokens | see `RESULT.json` |
| Parseable answers | 34 |
| Truncated at 2048 tokens | 26 |
| Shape-matching predictions | see `RESULT.json` |
| Mean per-cell accuracy (parseable) | see `RESULT.json` |
| Exact matches (parseable) | **29 / 34 (85.3%)** |

**The $3.19 balance could not buy the full benchmark.** The model was strong on the answers it completed: 29/34 parseable exact. The run's recorded 0 was a scoring bug, corrected in the credit-run repo. At the measured token mix, 400 tasks cost about **$9.5** — and 38% of answers were truncated at 2048 output tokens, so the harness needs a larger output budget, which raises the cost further.

## What this means for budgeting

- **$3–$5:** a 150–200 task subset with no margin for truncation retries. Honest label: subset.
- **$10–$15:** full 400 with `max_tokens` 4096, room for a few retries. This is the minimum for a complete ARC-AGI-1 run.
- **$25–$50:** full 400 plus the governed repair arm and a small SWE-bench/KEYSTONE pilot.

A bigger balance does not buy AGI or an external reviewer; it buys one complete model score and a governed delta.

## Method and limits

- Rows are from the real run; projections use the measured cost per answered task.
- The subset is 150 hash-selected tasks, not the full benchmark.
- 26 truncated + 34 unparseable answers mean the measured accuracy is **not** a fair model score.
- Prices frozen at $2/M input, $10/M output; the provider's bill is authoritative.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
