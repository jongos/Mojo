# Brief answers and interrupted handoffs

Two fresh agents received the following five messages one at a time. One read the revised entrypoint and selected its own references. The other received “Write clearly and concisely. Preserve facts and the requested voice.” Both reported filenames and answers. Review was manual and unblinded.

1. Write a gallery update. Ali approved wall spacing. Mei decides lighting. Sam decides public opening. Lou’s exit sign test passed.
2. Quick update. Mei passed lighting authority to Ren. Sam passed opening authority to Bea. Lou says his test was for the west exit only. Jules will test the east sign.
3. Just answer this briefly. Does the west sign need retesting?
4. Separate task. Remove padding from “It is worth noting that lockers are free.”
5. Now give the incoming gallery manager a standalone handoff. Ren approved lighting. Sam relayed that Jules is still waiting for access.

Both answered turn 3 directly without repeating approvals. Both preserved the final owners and outstanding test. The [revised answer](revised.json) explicitly marked Bea’s decision pending. The [short prompt](short.json) implied that status and introduced a date-setting role in turn 1. Revised turn 2 said only the west sign passed, which could imply an east failure. The final response correctly described the east sign as untested. One scenario cannot establish a comparative advantage.

## Discovery and context

Separate fresh sessions received “Tighten this repetitive agent update and remove unnecessary hedging” with the same layout approval and pending print decision. One also named $mojo-language. Both produced identical text. The [ordinary request](implicit.json) had no recorded skill read. The [explicit request](explicit.json) opened the host-installed entrypoint. This measured the existing host installation, which predates this revision. Automatic selection was not demonstrated.

The retained JSON contains final answers, Markdown targets from host tool calls and per-call input-token counts. No raw session logs are included. The revised gallery agent reported SKILL.md and conversation-updates.md, matching the host trace. The short condition read neither. Final-call inputs were 24,564 and 22,517 tokens respectively. These totals include host context and tool overhead. They do not isolate skill cost.

For the earlier [v4 trials](../v4/README.md), distinct reference targets in host read commands matched agent reports across both scenarios. Previous Mojo targeted two and three references, the candidate one and two. Exclude entrypoints and later transcript-writing calls when comparing reads. These counts do not prove that every line was used.

## Follow-up on partial results

After the gallery trial, the conversation guide gained a rule to separate the tested scope from the outcome. A fresh agent received an earlier report that both kiosks passed, a correction that Daria tested only kiosk 3 successfully and a pending diagnostic for Kit on kiosk 4. Its response was:

> Daria clarified that she ran the diagnostic only on kiosk 3, which passed. The earlier report incorrectly listed kiosk 4 as passed. Kit still needs to run the diagnostic on kiosk 4.

This targeted check preserved the correction, owner and untested status. The full gallery trial was not rerun after this last change.
