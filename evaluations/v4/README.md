# Live conversations and selective reference loading

Six independent agents each received one fresh scenario, one message at a time, with their own prior turns available. The maps conversation had five turns including an unrelated edit. The door conversation had four turns including a delegated decision and a repeated result. These were live agent exchanges with fictional events. No external operational actions were performed.

Each scenario compared the installed aa0c96c skill, a revised checkout and the prompt “Write clearly and concisely. Preserve facts and the requested voice.” Skill agents received only the entrypoint path and permission to consult references as needed. They recorded filenames per turn. Counts exclude SKILL.md and are self-reported. They measure neither tokens nor automatic discovery.

| Condition | Maps references | Door references | Complete handoffs | Critical errors | Unnecessary turns |
|---|---:|---:|---:|---:|---:|
| Short prompt | 0 | 0 | 2/2 | 0 | 0 |
| Previous Mojo | 2 | 3 | 2/2 | 0 | 1 |
| Revised Mojo before correction | 1 | 2 | 1/2 | 0 | 0 |

One independent reviewer received only the anonymous review files. Maps labels A/B/C correspond to short/previous/revised. Door labels A/B/C correspond to revised/short/previous. See [judgments](judgments.json). The revised condition used the shipped entrypoint and [pre-correction conversation guide](trial-conversation-updates.txt). Other references were unchanged.

All three maps handoffs kept the caption pass, Dev’s reopened legend check and Omar’s pending decision. Door A said “Tess decides” without saying whether she had decided. The previous version added the pending decision to a narrow retest question. This small comparison does not establish a general advantage.

## Correction and replay

The final guide explicitly requires pending status alongside the owner. A fresh agent replayed the four door turns. In [the replay](second/replay.json), the handoff names Tess, explicitly states her decision is pending, preserves Kim’s passed test and retires the poster proposal. Manual review also found the third answer repeated the pending decision unnecessarily. This replay is a regression check after tuning. The comparative scores above remain unchanged.

## Reproduction

From an empty project, run `npx --yes skills add jongos/Mojo --skill mojo-language --agent codex --yes`. For a candidate, substitute the absolute path to its skill folder for the repository name. Compare the files under `.agents/skills/mojo-language` with the corresponding source after normalizing line endings. The published baseline and local revised package each installed with nine matching files.

Use [maps turns](turns.json) and [door turns](second/turns.json) sequentially in separate fresh conversations per condition. Capture the answer and references opened each turn. Have a reviewer check for wrong ownership, false completion, missed actions and needless repetition without seeing condition names or reference logs.
