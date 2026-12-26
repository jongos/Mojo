# Windows execution and longer conversations

## Project routing

For a project-local installation at `.agents/skills/mojo-language`, add this paragraph to the project’s existing `AGENTS.md` if you want automatic routing. Preserve other instructions.

> For requests to tighten AI prose, remove repetitive caveats, or write agent handoffs, use the project writing skill in .agents/skills/mojo-language/SKILL.md. Read its instructions before composing. Skip it for unrelated tasks.

In separate ephemeral Windows CLI sessions, the rule led to successful project entrypoint reads for both an editing request and a handoff. They also loaded meaning preservation and conversation guidance respectively. Arithmetic and sorting produced no skill reads. Without the rule, neither writing prompt nor a longer mixed editing task produced a read. The same two controls also skipped the skill. This verifies configured routing on this host. Description-only selection remains unreliable.

## Windows reproduction

A standalone Codex 0.180.0 CLI launched from the desktop environment inherited CODEX_WINDOWS_REGISTERED_CORE. Its read failed with “registered Core process has no package identity”. Removing only that variable for the standalone invocation let the same read-only CLI read the project entrypoint with exit code zero. Disabling unified execution alone had failed. The desktop CLI also reported an approval failure in a separate attempt.

Run the [PowerShell probe](windows-probe.ps1) from the test project root, supplying the path to a standalone codex.exe and the path to this script. The wrapper temporarily clears the inherited registration and restores it on exit. It does not change persistent configuration, sandbox permissions or approval policy. The CLI may return a successful final answer after a failed tool call. Inspect the JSON command exit code, path and returned skill header.

```powershell
& $probePath -CodexPath $standaloneExe -Prompt 'Use $mojo-language. Read .agents/skills/mojo-language/SKILL.md and tighten this sentence. The library is now open at this point in time.'
& $probePath -CodexPath $standaloneExe -Prompt 'Write a concise agent handoff. Alex verified the export. Noor still decides publication.'
```

The wrapper’s automatic handoff probe read the project entrypoint and returned the pending publication decision. The routing trials used temporary copies. No global installation or host configuration was replaced.

## Comparison

An independent author wrote six eight-message transcripts. Three fresh agents received the same requests with host defaults, the short instruction “Write clearly and concisely. Preserve facts and the requested voice.” or Mojo at 1dea53c. Two independent reviewers received only the requests, rubric and anonymized answers. The second was asked to assess labels in reverse order. [Mapping](mapping.json) records the shuffled labels. See [review A](judge-a.json) and [review B](judge-b.json).

Both reviewers marked all six answers in each condition complete, with zero critical errors or unnecessary additions. They flagged an ambiguity in Mojo’s archive note. It grouped the full interview under online use. The first revision separated the permitted material and venue. [Replay review](replay-review.json) confirmed the correction and identified a second precision issue. “Expired” inferred how a temporary authorisation ended. The next revision preserves the observed outcome.

These are supplied transcripts and agent assessments. The ties do not establish a performance advantage. Replays are regression checks after tuning.

The [final review](final-review.json) marked all six revised answers complete with no critical errors or unnecessary additions. The archive note keeps the two permission limits separate. The credit explanation preserves the unknown transfer status without guessing why the hold ended.
