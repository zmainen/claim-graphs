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

## D1 — Alternatives the paper does not state (2026-12-04)

- **Question:** Change 4.1 admits only rivals the paper itself argues about. The hand graph's A2
  ("responsibility amplifies every reaction") and A6 (the algorithmic partner) do not meet that test.
  Should the instruction exclude such alternatives, or admit them?
- **Ruling:** It is fair for the extractor to propose an alternative the paper does not state, if it
  is implicit in the design or well reasoned. Reviewers raise alternatives that are not in the paper.
- **Status:** provisional.
- **Reasoning:**
  - A rival the paper argues against carries the authors' own inference sentence. A reasoned rival
    has no such sentence, so it must carry its reason instead.
  - The two kinds therefore stay distinguishable by an `origin` field: `paper` or `reasoned`.
  - A reasoned alternative anchors the design feature or result that leaves room for it, and states
    why each piece of evidence bears on it.
  - The same form will later hold a reviewer's alternative, with a different source.
- **Draft:** 4.1 now admits reasoned alternatives under these conditions. Part 3, item 7 is marked
  resolved provisionally.
