# Mojo evaluation index

Start with the [five writing habits](evaluations/v9/README.md). Payment status is a separate regression check.

| Question | Evidence |
|---|---|
| How did Windows and Linux routing and the earlier comprehension checks perform? | [Routing and comprehension](evaluations/v8/README.md) |
| How did longer handoffs and approval limits perform? | [Windows and longer conversations](evaluations/v7/README.md) |
| How did consolidation affect editing? | [Simplification comparison](evaluations/v6/README.md) |
| Does a short answer stay on topic? | [Interrupted conversations and discovery](evaluations/v5/README.md) |
| Which references did agents open? | [Selective loading and installation](evaluations/v4/README.md) |
| Who proposed, approved or verified each action? | [Attribution and follow-up](evaluations/v3/RESULTS.md) |
| Does a longer rewrite preserve meaning? | [Document benchmark and corrections](evaluations/v2/RESULTS.md) |
| How did the first version perform? | [Original archive](evaluations/README.md) and [results](evaluations/RESULTS.md) |

Run `python evaluations/verify.py` for the original archive and `python evaluations/v2/harness.py verify` for the frozen document benchmark inputs. Follow each study’s instructions for its own scoring. The [reader pilot](evaluations/v2/reader-pilot.md) is a proposed human study.
