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

## D4 — A relation for results that limit a claim (2026-12-04)

- **Question:** E39 ("the signature match did not correlate with individual behavioural guilt
  effects") is drawn as supporting F15 (the activation patterns resembled the published guilt
  signature). It neither supports nor contradicts F15. What it limits is the inference from F15 to
  H2. Do we need an edge type, something like "limiting", and how would the extraction describe it?
- **Ruling:** none yet. Zach raised the question; the analysis below is Claude's.
- **Status:** open.
- **Reasoning so far:**
  - **The relation is real.** Some results narrow where a claim holds, or how far it can be
    inferred, without contradicting it. In the Gädeke paper these are E39, and the left-IFG result
    that "did not survive correction".
  - **We have had this relation before.** The old claim-graphs vocabulary had `qualifies`. The
    MIRA-native proposal of 2026-10-07 dropped it because it was used once in the Gädeke graph; that
    proposal judged a large vocabulary impossible for a model to learn or a person to audit. It may
    have been rare because nothing instructed the extractor to look for it.
  - **Three ways to represent it:**
    - **(a) A new relation.** A custom `limits` or `qualifies`, proposed to MIRA as Alternative is.
      Exact, but it is one more relation models must learn, and MIRA readers will not parse it.
    - **(b) MIRA only.** The limiting result becomes a finding of its own, which `opposes` the claim
      it limits when the authors draw that inference, and otherwise addresses the Question as an open
      limitation. Valid MIRA, but "opposes" overstates a limit.
    - **(c) An attribute on the edge.** An `opposes` edge carrying `kind: limits`, the same pattern as
      subtypes on nodes. A MIRA reader sees "counts against"; a reader that parses the attribute sees
      the limit. Claude's recommendation.
  - **What any instruction would have to say:** "A result that neither confirms nor contradicts a
    claim, but narrows where it holds or how far it can be inferred, is a limiting result. Emit it as
    its own finding; connect it to the claim it limits only where the paper draws that inference."
- **Draft:** Part 3, item 6 points here. There is no instruction until this is ruled on.

## D5 — Summaries carry their status and read alone (2026-12-04)

- **Question:** Hypothesis summaries use "should" (H1: "…should hurt more…"), alternative summaries
  use "Perhaps" (A1–A6), and second-study evidence summaries read "The same held in the scanner
  study". None of these has a recorded instruction. Which become rules?
- **Ruling:** Keep the register: hypotheses read as predictions and alternatives as possibilities.
  Never use "the same". Every claim of any type must be readable without relying on implicit context.
- **Status:** settled.
- **Reasoning:**
  - A summary may be read alone, without its type label, so it has to carry the node's status itself.
    Without "should", H1's summary states a result; without "perhaps", A1's states a rival as fact.
  - The instruction names the job, not the word, so the alternatives do not all begin "Perhaps".
  - Referring to another node ("the same", "this effect", "also") leaves a reader who lands on the
    node with nothing. E24's summary becomes "In the scanner study, a bad outcome for the partner also
    lowered happiness more after the participant's own choice."
- **Draft:** new changes 10.4 and 10.5. Part 3, item 12 is marked resolved.
