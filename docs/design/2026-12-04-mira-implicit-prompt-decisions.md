# Decisions on the implicit prompt

*Log of the rulings that shape the implicit prompt
(`2026-12-04-mira-implicit-prompt.md`, draft in `2026-12-04-mira-implicit-prompt-draft.md`).
Every decision gets one entry and one commit. The commit also applies the ruling to the draft, so
`git log` on this file is the history of what was decided, when, and why.*

Each entry records five things:
- the question;
- the ruling, given by Zach Mainen unless it says otherwise;
- its status (settled, provisional or open);
- the reasoning;
- what it changes in the draft.

A provisional ruling is adopted for now and is to be revisited. An open entry records a question
that has been raised but not answered.

---

## D0 — Decisions are recorded here, one commit each (2026-12-04)

- **Ruling:** Every decision about the implicit prompt is recorded explicitly in this log, as its
  own commit.
- **Status:** settled.
- **Reasoning:** The prompt is being reconstructed from a record of reasoning. It should leave its
  own record in the same form, so that a later reader can see why each instruction says what it
  says.
- **Draft:** no change.
