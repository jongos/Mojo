# Changelog

## Writing habits

Refocused Mojo’s final edit and [evaluation](evaluations/v9/README.md) on redundancy, excessive qualification, defensive explanations, conversational repetition and unnecessary disclaimers. Payment accuracy now has its own regression score.

## Cross-platform loading and comprehension

Added a [native CLI comparison and model-reader tests](evaluations/v8/README.md). Fixed Windows sandbox access to disposable test projects. The skill instructions are unchanged.

## Windows routing and longer conversations

Added a scoped Windows CLI probe and an optional project routing rule. Mojo preserves separate limits on material and venue and avoids inferring how a status ended. See the [evaluation](evaluations/v7/README.md).

## Simpler guidance and evaluation workflow

One guide now covers progress, handoffs, failures and permissions. The previous URL still works. The README offers three starter prompts and a [study index](EVALUATIONS.md). The v2 tools share assessment validation and reuse parsed inputs. See the [fresh comparison](evaluations/v6/README.md).

## Brief follow-ups

Keep unrelated approvals out of narrow answers while retaining pending decisions in handoffs. See [live conversation and discovery checks](evaluations/v5/README.md).

## Selective conversation guidance

Mojo loads the conversation guide first for handoffs, keeps completed checks closed unless new evidence invalidates them, and states pending decisions explicitly. See the [live comparison and replay](evaluations/v4/README.md).

## Attribution and follow-up checks

Mojo keeps proposals with the people who made them and carries outstanding checks into handoffs. The [comparison](evaluations/v3/RESULTS.md) covers 16 fresh cases and two earlier failures. Archived v2 verification now compares against live instructions only when requested with `--check-live`.

## 2026-10-24 - Document Editing and Conversation Repetition Control

- **Changed:** Added document-level editing, scope-sensitive revision, conversation repetition control and a stopping rule for effective text. Strengthened preservation of chronology, time granularity and attribution.
- **Added:** A 60-case, four-condition benchmark; anonymous primary and reversed-order reviews; two retained follow-up runs with 12 additional chronology cases; and second-pass editing checks.
- **Why:** Reduce repeated ideas across sections and updates without losing meaning, useful context or the author's voice.
- **Validation:** Retained 400 generated responses, including failures and revisions. Final 72-case review found no critical failures and two noncritical issues; 71/72 comprehension checks passed. All eight final second-pass edits remained unchanged and passed independent review. Four harness tests, frozen-input checks, skill structure and changed-document links passed. The original comparison does not establish superiority; see [the full results](evaluations/v2/RESULTS.md).

## 2026-10-24 - Meaning-Preserving Conditions and Bounds

- **Changed:** Added guidance for necessary versus sufficient conditions, logical operators, bounds, conflicting sources and multilingual editing.
- **Added:** Twelve retained edge-case responses and reviews.
- **Why:** Concise edits can change eligibility or claim strength through a single connective.
- **Validation:** Twelve responses reviewed; one initial response failed the necessary/sufficient distinction and one needed a clearer OR. Both revised outputs passed informed review; no independent efficacy claim.


## 2026-10-24 — Mojo Marketing Copy Review

**Changed:** Tightened product introductions and removed repeated qualifications and explanations. Preserved setup requirements, commands, material claims and each project’s voice.

**Added:** None.

**Why:** Help readers understand the product and choose their next action with less reading.

**Validation:** Local links and command preservation checked. Mojo has no standalone landing page; its README and Hex Men listing were reviewed. Canonical skill instructions and runtime behavior are unchanged.
