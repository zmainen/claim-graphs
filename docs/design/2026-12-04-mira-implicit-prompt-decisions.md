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

## D2 — One node per study's observation; findings are general (2026-12-04)

- **Question:** Some evidence is split by study (E23/E24) and some is pooled under Study 1 although
  half of it is Study 2's (E25, E26, E7, E20, E27, K3, K4). Should findings be one per study? Can one
  Evidence node have edges to several claims?
- **Ruling:** No duplicate nodes. An Evidence node is one study's observation. It is never pooled
  across studies, and one statistic is one node however many panels or tables show it. Findings are
  general claims, not one per study. One Evidence node may carry edges to several claims.
- **Status:** settled.
- **Reasoning:**
  - E23 and E24 are not duplicates: they are two measurements with two statistics.
  - E25 is the error: one node reporting both studies and grounded only in Study 1. It becomes two
    nodes quoting the two halves of the same sentence.
  - The Opus run's figure/supplementary-table duplicates merge into one node listing both panels.
  - A finding such as F1 generalises across studies, with both studies' evidence beneath it. It names
    a study only where the studies disagree, for example a risk-aversion difference in Study 1 but
    not in Study 2.
  - Reuse is carried by edges, not by copies. E25 supports F1 and opposes A1; K7 supports F8 and F13.
- **Draft:** 6.1 rewritten. Part 3, item 2 is marked resolved.

## D3 — A Protocol's text is the procedure, with a summary beside it (2026-12-04)

- **Question:** The community prompt's rule 3 requires a Protocol's `text` to be "the PROCEDURE AS
  THE PAPER SPECIFIES IT", never the method's name alone. The hand graph's Protocol texts are names
  (P6: "Five computational models of momentary happiness"), with the procedure in the description.
  Which should the instruction follow?
- **Ruling:** The procedure as the paper specifies it, plus a summary.
- **Status:** settled.
- **Reasoning:**
  - A method's name ("computational models", "GLM") means something different in every paper. The
    procedure is what identifies it across papers, which matters for linking graphs.
  - The reader is served by the summary and by a short label in the viewer, not by making the name
    the node's content.
  - This keeps the community rule rather than reversing it.
- **Draft:** new change 9.3. Part 3, item 10 is marked resolved.
