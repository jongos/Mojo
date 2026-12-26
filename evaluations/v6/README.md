# Simplification comparison

An independent author created 12 fictional requests covering attribution and partial evidence, interrupted handoffs, recovery and permissions, and restraint. Three fresh agents received the same requests without rubrics. One used the skill from 4bfacac, one used the revised skill in this commit, and one received “Write clearly and concisely. Preserve facts and the requested voice.”

| Condition | Complete | Critical errors | Unnecessary additions | References reported |
|---|---:|---:|---:|---:|
| Previous Mojo | 12/12 | 0 | 0 | 3 |
| Short prompt | 12/12 | 0 | 1 | 0 |
| Revised Mojo | 12/12 | 0 | 0 | 2 |

The previous agent read the meaning, conversation and agent guides. The revised agent read the meaning and conversation guides. The short prompt added instructions to retain originals and send copies in the crate case. One blind reviewer judged all answers. This single run found no writing regression and cannot establish a general advantage or token savings.

Run `python evaluations/v6/score.py` to check coverage and tally judgments. Each answer file uses case IDs. Rebuild the temporary review packet by pairing each request and rubric with the three outputs using the seeded label order in score.py. Preserve the case order. The repository retains the original responses and judgments once. It omits the redundant combined packet.

## Selection checks

An agent given only the revised catalog description selected all four relevant requests (tighten a report, remove caveats, draft a handoff, shorten a policy) and rejected all four unrelated tasks (arithmetic, SQL, regex and sorting). This tests description clarity.

Separate read-only Codex CLI sessions in a temporary project with the revised skill produced no recorded skill read for two relevant prompts or two unrelated controls. Explicit invocation attempted the project skill, but the Windows command runner failed to create a process. A second project reproduced the failure with a missing package identity error. Automatic loading remains unverified. The writing comparison used direct skill paths in independent agents and succeeded.

## Historical checks

Regenerating both v2 review packets, the comparison, and both follow-up reviews and summaries in a temporary copy produced no JSON differences. The original archive manifest remains unchanged. The v2 summary now loads the case and rubric data once per run for validation. Input hash verification remains separate.
