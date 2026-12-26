# Cross-platform routing and comprehension

## What readers could infer

A separate author created ten fictional tasks with two questions each. Five distinguish payment approval from receipt. Five distinguish permission for a work or excerpt from permission for its venue or channel. Two fresh writers used Mojo at 91b830b or “Write clearly and concisely. Preserve facts and the requested voice.”

Two model readers saw only the resulting copy and the questions. Reader 0 read Mojo for zero-based even rows and the short prompt for odd rows. Reader 1 saw the opposite versions. Neither saw both rewrites of a task. A separate grader compared answers with the keys without knowing the conditions. The source confirms the $75 amount and story-hour context that the grader flagged outside the keys.

| Condition | Payment | Permissions | Total |
|---|---:|---:|---:|
| Mojo | 10/10 | 10/10 | 20/20 |
| Short instruction | 10/10 | 10/10 | 20/20 |

No writing regression was identified. This small set did not distinguish the conditions. Human comprehension remains unmeasured. See the [reader pilot](../v2/reader-pilot.md).

## Recorded project reads

| System | Explicit | Writing without rule | Writing with rule | Controls without rule | Controls with rule |
|---|---:|---:|---:|---:|---:|
| [Windows](windows.json) | 1/1 | 0/2 | 2/2 | 0/4 | 0/4 |
| [Ubuntu](linux.json) | 1/1 | 0/2 | 2/2 | 0/4 | 0/4 |

Use the project rule for automatic loading on similar writing tasks. Both configurations preserved the permit condition and the queue check. Each prompt ran once per configuration on each OS.

## Routing method

Each OS ran its native Codex CLI 0.180.0 on one Windows machine with Ubuntu 24.04 under WSL2. Each session used a fresh project, a local skill copy, ephemeral execution and a read-only sandbox. Both systems used the existing account. These environments share hardware and are not independent machines.

An explicit project read must succeed before the twelve implicit sessions. Each condition has two writing requests and four controls covering arithmetic, sorting, Python and unit conversion. The configured projects include the [v7 rule](../v7/README.md#project-routing). Plain projects omit it. A read requires a completed command targeting the project SKILL.md, an exit code of zero and the skill name in the output. This metric can miss alternate loading paths. Successful answers alone do not count.

On Windows the runner clears inherited desktop registration in the CLI child. The first two Windows explicit probes failed before implicit trials began. Enabling parent permission inheritance on the newly created temporary project allowed the sandbox to read its files. The runner leaves existing project permissions and persistent settings alone.

## Reproduce

Run `python evaluations/v8/score.py` to check retained coverage and totals offline. For a new live run, use `python evaluations/v8/routing.py PATH_TO_NATIVE_CODEX NEW_OUTPUT.json` on each platform with an authenticated CLI. Each run uses up to 13 sessions, two at a time after the explicit check. Use a private temporary directory. Review generated answers before sharing. The original files retain answers and counts without raw host logs.
