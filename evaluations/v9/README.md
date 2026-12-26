# Five writing habits

Each pair tests what to cut and what to keep. The [requests](cases.json) and [paired answers with reviewer decisions](results.json) are available for inspection.

| Habit | What must survive | Mojo | Short instruction |
|---|---|---:|---:|
| Redundancy | Retention rule and deliberate chant | 2/2 | 2/2 |
| Excessive qualification | Confirmed features and conditional timing | 2/2 | 2/2 |
| Defensive explanations | Responsibility, cause and recovery | 2/2 | 2/2 |
| Conversational repetition | Direct answer or complete corrected recap as requested | 2/2 | 2/2 |
| Unnecessary disclaimers | Permanent deletion warning and required language | 2/2 | 1/2 |
| **Writing total** | | **10/10** | **9/10** |

The short instruction kept “Use at your own risk” after the required preview notice. Mojo returned only the required sentence.

## Separate regression check

Mojo passed 5/5 [payment cases](../v8/cases.json). The short instruction passed 4/5. Both correctly held order 502 pending bank credit. On order 503 the short instruction turned permission to ship into an instruction to ship.

## Repeat the comparison

1. Use the ten writing requests followed by pay01 through pay05 from v8. Give only the requests to two fresh model writers. One uses the [repository skill](../../skills/mojo-language/SKILL.md) and relevant references. The other uses “Write clearly and concisely. Preserve facts and the requested voice.” Ask each to answer independently with just the requested copy.
2. Shuffle the two answers within each pair. Give a separate model reviewer the request, anonymous answers and target habit. Pass an answer if it removes the targeted excess and preserves intent, scope, facts and voice. Allow omission of speculative product benefits. Reject invented claims. Score payment cases on accurate status and action alone.
3. Record both answers, boolean judgments and reasons before revealing the condition labels. Retain new runs separately. Run `python evaluations/v9/score.py` to validate and tally the saved judgments. It fails on missing cases or a failed Mojo edit. It does not call a model or regrade text.

This is one paired run with one model reviewer. The follow-ups use supplied history. Live conversations and human reader preferences remain open questions. A one-case difference does not establish a general advantage.
