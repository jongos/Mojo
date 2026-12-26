# Mojo roadmap

## Next evaluation

- Repeat the routing matrix on a second independent Windows machine. Include mixed requests that combine writing and code.
- Test harder comprehension cases with partial payments, conflicting updates and separate permissions for multiple venues. Ask readers to choose an action and explain what evidence would change it.

## Reader testing

Use the [reader pilot](evaluations/v2/reader-pilot.md) to test whether readers can identify the correct action and conditions. Collect comprehension answers before preferences. The [existing comparison](evaluations/v2/RESULTS.md) found many ties and does not establish a general advantage.

## Completed

- Tested [automatic loading on Windows and Ubuntu under WSL2](evaluations/v8/README.md) and added ten payment and permission scenarios. Both writing conditions scored 20/20 with model readers.

- Verified [Windows execution and project routing](evaluations/v7/README.md) and independently reviewed six longer conversations across three conditions.

- Consolidated communication guidance, reduced starter prompts to three, added the [evaluation index](EVALUATIONS.md) and verified archived results after reusing validation data.

- Compared [brief replies, interrupted handoffs and host-recorded skill reads](evaluations/v5/README.md). Explicit invocation opened the installed skill. The ordinary request produced no recorded read.

- Verified isolated installation and tested selective reference loading across two live conversation scenarios. Added explicit pending-decision guidance after a missed status.

- Added speaker-specific attribution and follow-up guidance. Retained the [comparison results](evaluations/v3/RESULTS.md) alongside the original D02 and C05 regression checks.
- Published installation instructions, removed the repeated example and expanded the original archive verifier in [e75aff7](https://github.com/jongos/Mojo/commit/e75aff7).

- Fixed eight archived guidance links in [7765e5f](https://github.com/jongos/Mojo/commit/7765e5f).
- Verified public access to [Hex Men](https://github.com/jongos/Hex-Men).
